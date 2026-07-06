# -*- coding: utf-8 -*-
"""
CyberTrack — trilha linear de estudos em Cyber Security com progresso salvo em SQLite.

Como rodar:
    pip install -r requirements.txt
    python app.py

Depois abra http://127.0.0.1:5000 no navegador.
O arquivo cyberseg.db (SQLite) é criado automaticamente na primeira execução,
na mesma pasta do projeto, e guarda todo o seu progresso.
"""

import sqlite3
from pathlib import Path

from flask import Flask, g, jsonify, render_template, request

from seed_data import MODULES

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "cyberseg.db"

app = Flask(__name__)


# --------------------------------------------------------------------------
# Banco de dados
# --------------------------------------------------------------------------

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    is_new = not DB_PATH.exists()
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS modules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_index INTEGER NOT NULL,
            name TEXT NOT NULL,
            description TEXT DEFAULT '',
            is_custom INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS topics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            module_id INTEGER NOT NULL,
            order_index INTEGER NOT NULL,
            name TEXT NOT NULL,
            description TEXT DEFAULT '',
            completed INTEGER NOT NULL DEFAULT 0,
            is_custom INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (module_id) REFERENCES modules(id) ON DELETE CASCADE
        );
        """
    )
    conn.commit()

    if is_new:
        for m_idx, module in enumerate(MODULES):
            cur = conn.execute(
                "INSERT INTO modules (order_index, name, description, is_custom) VALUES (?, ?, ?, 0)",
                (m_idx, module["name"], module["description"]),
            )
            module_id = cur.lastrowid
            for t_idx, (name, description) in enumerate(module["topics"]):
                conn.execute(
                    "INSERT INTO topics (module_id, order_index, name, description, completed, is_custom) "
                    "VALUES (?, ?, ?, ?, 0, 0)",
                    (module_id, t_idx, name, description),
                )
        conn.commit()

    conn.close()


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------

def serialize_state():
    db = get_db()
    modules = db.execute(
        "SELECT id, name, description FROM modules ORDER BY order_index ASC"
    ).fetchall()

    result = []
    total_topics = 0
    total_done = 0

    for m in modules:
        topics = db.execute(
            "SELECT id, name, description, completed, is_custom "
            "FROM topics WHERE module_id = ? ORDER BY order_index ASC",
            (m["id"],),
        ).fetchall()
        topic_list = [dict(t) for t in topics]
        done = sum(1 for t in topic_list if t["completed"])
        total = len(topic_list)
        total_topics += total
        total_done += done

        result.append(
            {
                "id": m["id"],
                "name": m["name"],
                "description": m["description"],
                "topics": topic_list,
                "done": done,
                "total": total,
                "percent": round((done / total) * 100) if total else 0,
                "unlocked": True,  # trilha linear "sugerida", mas nada é bloqueado de fato
            }
        )

    overall_percent = round((total_done / total_topics) * 100) if total_topics else 0

    return {
        "modules": result,
        "overall": {
            "done": total_done,
            "total": total_topics,
            "percent": overall_percent,
        },
    }


# --------------------------------------------------------------------------
# Rotas de página
# --------------------------------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html")


# --------------------------------------------------------------------------
# API
# --------------------------------------------------------------------------

@app.route("/api/state")
def api_state():
    return jsonify(serialize_state())


@app.route("/api/topics/<int:topic_id>/toggle", methods=["POST"])
def toggle_topic(topic_id):
    db = get_db()
    row = db.execute("SELECT completed FROM topics WHERE id = ?", (topic_id,)).fetchone()
    if row is None:
        return jsonify({"error": "Conteúdo não encontrado."}), 404
    new_value = 0 if row["completed"] else 1
    db.execute("UPDATE topics SET completed = ? WHERE id = ?", (new_value, topic_id))
    db.commit()
    return jsonify(serialize_state())


@app.route("/api/modules/<int:module_id>/topics", methods=["POST"])
def add_topic(module_id):
    data = request.get_json(force=True, silent=True) or {}
    name = (data.get("name") or "").strip()
    description = (data.get("description") or "").strip()

    if not name:
        return jsonify({"error": "Informe um nome para o conteúdo."}), 400

    db = get_db()
    module = db.execute("SELECT id FROM modules WHERE id = ?", (module_id,)).fetchone()
    if module is None:
        return jsonify({"error": "Módulo não encontrado."}), 404

    max_order = db.execute(
        "SELECT COALESCE(MAX(order_index), -1) AS m FROM topics WHERE module_id = ?",
        (module_id,),
    ).fetchone()["m"]

    db.execute(
        "INSERT INTO topics (module_id, order_index, name, description, completed, is_custom) "
        "VALUES (?, ?, ?, ?, 0, 1)",
        (module_id, max_order + 1, name, description),
    )
    db.commit()
    return jsonify(serialize_state())


@app.route("/api/modules", methods=["POST"])
def add_module():
    data = request.get_json(force=True, silent=True) or {}
    name = (data.get("name") or "").strip()
    description = (data.get("description") or "").strip()

    if not name:
        return jsonify({"error": "Informe um nome para o módulo."}), 400

    db = get_db()
    max_order = db.execute(
        "SELECT COALESCE(MAX(order_index), -1) AS m FROM modules"
    ).fetchone()["m"]

    db.execute(
        "INSERT INTO modules (order_index, name, description, is_custom) VALUES (?, ?, ?, 1)",
        (max_order + 1, name, description),
    )
    db.commit()
    return jsonify(serialize_state())


@app.route("/api/topics/<int:topic_id>", methods=["DELETE"])
def delete_topic(topic_id):
    db = get_db()
    row = db.execute("SELECT is_custom FROM topics WHERE id = ?", (topic_id,)).fetchone()
    if row is None:
        return jsonify({"error": "Conteúdo não encontrado."}), 404
    if not row["is_custom"]:
        return jsonify({"error": "Apenas conteúdos adicionados manualmente podem ser removidos."}), 400
    db.execute("DELETE FROM topics WHERE id = ?", (topic_id,))
    db.commit()
    return jsonify(serialize_state())


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
else:
    # Garante que o banco existe também quando rodado via WSGI/gunicorn.
    init_db()
