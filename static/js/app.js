(function () {
  "use strict";

  const rail = document.getElementById("rail");
  const tplModule = document.getElementById("tpl-module");
  const tplTopic = document.getElementById("tpl-topic");

  const overallBarFill = document.getElementById("overall-bar-fill");
  const overallPct = document.getElementById("overall-pct");
  const overallCount = document.getElementById("overall-count");

  const btnAddModule = document.getElementById("btn-add-module");

  const modalBackdrop = document.getElementById("modal-backdrop");
  const modalTitle = document.getElementById("modal-title");
  const modalName = document.getElementById("modal-name");
  const modalDesc = document.getElementById("modal-desc");
  const modalError = document.getElementById("modal-error");
  const modalCancel = document.getElementById("modal-cancel");
  const modalConfirm = document.getElementById("modal-confirm");

  let modalMode = null; // "topic" | "module"
  let modalModuleId = null;

  async function fetchState() {
    const res = await fetch("/api/state");
    return res.json();
  }

  function openModal(mode, moduleId) {
    modalMode = mode;
    modalModuleId = moduleId || null;
    modalTitle.textContent = mode === "module" ? "Adicionar novo módulo" : "Adicionar conteúdo";
    modalName.value = "";
    modalDesc.value = "";
    modalError.textContent = "";
    modalBackdrop.classList.add("is-open");
    setTimeout(() => modalName.focus(), 50);
  }

  function closeModal() {
    modalBackdrop.classList.remove("is-open");
    modalMode = null;
    modalModuleId = null;
  }

  modalCancel.addEventListener("click", closeModal);
  modalBackdrop.addEventListener("click", (e) => {
    if (e.target === modalBackdrop) closeModal();
  });

  modalConfirm.addEventListener("click", async () => {
    const name = modalName.value.trim();
    const description = modalDesc.value.trim();
    if (!name) {
      modalError.textContent = "Digite um nome antes de continuar.";
      return;
    }

    modalConfirm.disabled = true;
    try {
      let res;
      if (modalMode === "module") {
        res = await fetch("/api/modules", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ name, description }),
        });
      } else {
        res = await fetch(`/api/modules/${modalModuleId}/topics`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ name, description }),
        });
      }
      const data = await res.json();
      if (!res.ok) {
        modalError.textContent = data.error || "Não foi possível salvar. Tente novamente.";
        return;
      }
      render(data);
      closeModal();
    } catch (err) {
      modalError.textContent = "Erro de conexão. Verifique se o servidor está rodando.";
    } finally {
      modalConfirm.disabled = false;
    }
  });

  btnAddModule.addEventListener("click", () => openModal("module"));

  async function toggleTopic(topicId) {
    const res = await fetch(`/api/topics/${topicId}/toggle`, { method: "POST" });
    const data = await res.json();
    if (res.ok) render(data);
  }

  async function deleteTopic(topicId) {
    const res = await fetch(`/api/topics/${topicId}`, { method: "DELETE" });
    const data = await res.json();
    if (res.ok) render(data);
  }

  function buildTopicNode(topic) {
    const node = tplTopic.content.firstElementChild.cloneNode(true);
    node.classList.toggle("is-done", !!topic.completed);
    node.querySelector(".topic__name").textContent = topic.name;
    const descEl = node.querySelector(".topic__desc");
    if (topic.description) {
      descEl.textContent = topic.description;
    } else {
      descEl.remove();
    }

    node.querySelector(".topic__check").addEventListener("click", () => toggleTopic(topic.id));

    const delBtn = node.querySelector(".topic__delete");
    if (topic.is_custom) {
      delBtn.addEventListener("click", () => deleteTopic(topic.id));
    } else {
      delBtn.remove();
    }

    return node;
  }

  function buildModuleNode(mod, index) {
    const node = tplModule.content.firstElementChild.cloneNode(true);

    const isComplete = mod.total > 0 && mod.done === mod.total;
    const isActive = mod.done > 0 && !isComplete;
    node.classList.toggle("is-complete", isComplete);
    node.classList.toggle("is-active", isActive);

    node.querySelector(".module__index").textContent = String(index + 1).padStart(2, "0");
    node.querySelector(".module__name").textContent = mod.name;
    node.querySelector(".module__desc").textContent = mod.description || "";

    const badge = node.querySelector(".module__badge");
    badge.textContent = isComplete ? "concluído" : isActive ? "em andamento" : "pendente";

    node.querySelector(".module__progress-fill").style.width = mod.percent + "%";
    node.querySelector(".module__progress-label").textContent = `${mod.done}/${mod.total} · ${mod.percent}%`;

    const list = node.querySelector(".topics");
    mod.topics.forEach((topic) => list.appendChild(buildTopicNode(topic)));

    node.querySelector(".add-topic-btn").addEventListener("click", () => openModal("topic", mod.id));

    return node;
  }

  function render(state) {
    rail.innerHTML = "";
    state.modules.forEach((mod, idx) => rail.appendChild(buildModuleNode(mod, idx)));

    overallBarFill.style.width = state.overall.percent + "%";
    overallPct.textContent = state.overall.percent + "%";
    overallCount.textContent = `${state.overall.done} / ${state.overall.total} conteúdos`;
  }

  fetchState().then(render).catch(() => {
    rail.innerHTML = '<p style="color:#F87171;font-family:var(--mono);">Não foi possível carregar os dados. Verifique se o servidor Flask está rodando.</p>';
  });
})();
