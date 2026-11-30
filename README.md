# ⚡ FastAPI Async Tasks API

API RESTful desenvolvida em **Python** com **FastAPI** para gerenciamento e processamento assíncrono de tarefas em segundo plano (`BackgroundTasks`), com persistência relacional e rastreamento completo do ciclo de vida das requisições.

---

## 🎯 Problema Resolvido

Em aplicações backend reais, operações pesadas (como geração de relatórios, processamento de grandes lotes de dados ou chamadas a serviços externos) não devem bloquear a thread principal da requisição HTTP, evitando lentidão e erros de *timeout*. 

Esta API resolve esse cenário recebendo a solicitação, registrando-a no banco de dados com um identificador único (`UUID`), retornando imediatamente o status inicial (`201 Created`) e executando o processamento pesado de forma assíncrona em segundo plano.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.10+**
* **FastAPI** — Framework web moderno e de alta performance
* **BackgroundTasks** — Execução nativa de tarefas assíncronas pós-resposta
* **SQLAlchemy** — ORM para modelagem e manipulação de dados relacionais
* **SQLite** — Banco de dados relacional para persistência de estado
* **Pydantic** — Validação de dados e serialização de contratos (schemas)
* **Uvicorn** — Servidor ASGI

---

## 📂 Estrutura do Projeto

```text
fastapi-async-tasks/
├── database.py         # Configuração da conexão, engine e sessões independentes do banco
├── models.py           # Modelo ORM da tabela de tarefas (UUID, status, payload, timestamps)
├── schemas.py          # Schemas Pydantic de entrada e saída
├── main.py             # Endpoints da API e lógica de execução em background
├── requirements.txt    # Dependências do projeto
└── README.md           # Documentação técnica

🔄 Ciclo de Vida da Tarefa (Status)PENDING: Tarefa recebida pela API, registrada no banco e aguardando início do processamento.PROCESSING: Tarefa em execução ativa pelo worker em segundo plano.COMPLETED: Processamento finalizado com sucesso e resultado disponível para consulta.🚀 Como Executar LocalmenteClone o repositório:Bashgit clone https://github.com/dlorodrigues/fastapi-async-tasks.git
cd fastapi-async-tasks
Crie e ative o ambiente virtual:Bashpython -m venv venv
# Windows (Git Bash):
source venv/Scripts/activate
# Linux/Mac:
source venv/bin/activate
Instale as dependências:Bashpip install -r requirements.txt
Inicie o servidor:Bashuvicorn main:app --reload
Acesse a documentação interativa (Swagger UI):Abra no navegador: http://127.0.0.1:8000/docs📌 Endpoints PrincipaisMétodoRotaDescriçãoPOST/tasks/Cria uma nova tarefa, salva no banco e dispara o processamento em background.GET/tasks/{task_id}Consulta os detalhes, payload de entrada, status atual e resultado de uma tarefa via UUID.👨‍💻 AutorDouglas LuizDesenvolvedor Backend | Python • FastAPI • SQL • APIs REST