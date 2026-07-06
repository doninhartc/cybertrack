# CyberTrack — Trilha de Estudos em Cyber Security

Site local para acompanhar sua progressão de estudos em segurança cibernética,
de forma **linear** (módulo a módulo), com o progresso salvo em um banco **SQLite**.

## Como rodar

1. Tenha o Python 3.9+ instalado.
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Rode o servidor:
   ```bash
   python app.py
   ```
4. Abra no navegador: **http://127.0.0.1:5000**

Na primeira execução, o arquivo `cyberseg.db` é criado automaticamente na pasta
do projeto, já populado com a trilha completa (11 módulos, do básico ao avançado,
baseada nos fundamentos de TI, redes, ferramentas de segurança, resposta a
incidentes, ataques comuns, criptografia, cloud e programação).

## Funcionalidades

- **Trilha linear**: módulos organizados em ordem de progressão, exibidos como
  uma linha do tempo vertical.
- **Progresso salvo em SQLite**: cada conteúdo marcado como concluído é gravado
  no banco `cyberseg.db` — feche e abra o site quando quiser, nada se perde.
- **Barra de progresso geral** no topo e **barra por módulo**.
- **Botão "+ Adicionar conteúdo"** em cada módulo, para incluir tópicos extras
  que você queira estudar.
- **Botão "+ Adicionar novo módulo"**, caso queira criar uma etapa própria na trilha.
- Conteúdos adicionados manualmente podem ser removidos (✕); os conteúdos da
  trilha original não podem ser apagados, apenas marcados/desmarcados.

## Estrutura do projeto

```
cyberseg_tracker/
├── app.py              # servidor Flask + rotas da API + inicialização do SQLite
├── seed_data.py        # conteúdo inicial da trilha (editável)
├── requirements.txt
├── cyberseg.db          # criado automaticamente na 1ª execução
├── templates/
│   └── index.html
└── static/
    ├── css/style.css
    └── js/app.js
```

## Personalizando a trilha inicial

Se quiser mudar os módulos/tópicos iniciais **antes** da primeira execução,
edite `seed_data.py`. Depois que o `cyberseg.db` já existir, a forma de adicionar
conteúdo é pela interface (os botões "+").

Se quiser resetar tudo e recomeçar do zero, basta apagar o arquivo `cyberseg.db`
e rodar `python app.py` novamente — ele recria o banco com a trilha original.
