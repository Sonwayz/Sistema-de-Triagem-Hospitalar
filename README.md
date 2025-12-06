# Sistema-de-Triagem-Hospitalar
Autor: Wadson Torres Athayde Pereira

🏥 Sobre o Projeto

Sistema backend desenvolvido em Python + FastAPI simulando a triagem de pacientes em um hospital, permitindo cadastro, fila de prioridade, finalização de atendimento e histórico.
Ideal para fins acadêmicos e demonstração de domínio em APIs REST, CRUD e lógica de filas com prioridade.

📌 Funcionalidades
👤 Usuários

Cadastro de usuários

Login (simulado)

Associação do profissional às triagens realizadas

🧍 Pacientes

Cadastro de pacientes

Consulta por CPF

Atualização

Exclusão

🩺 Triagens

Criação de triagem com prioridade

Listagem apenas das triagens ativas

Próximo da fila considerando prioridade + ordem de chegada

Finalização da triagem com registro automático de horário

Histórico completo

Histórico por paciente

Último atendimento finalizado

🚀 Como rodar o projeto
1️⃣ Clonar o repositório
git clone https://github.com/Sonwayz/Sistema-de-Triagem-Hospitalar
cd Sistema-de-Triagem-Hospitalar

2️⃣ Criar ambiente virtual
python -m venv venv

Ativar (Windows)
venv\Scripts\activate

Ativar (Linux/Mac)
source venv/bin/activate

3️⃣ Instalar dependências
pip install -r requirements.txt

4️⃣ Executar o servidor FastAPI
uvicorn app.main:app --reload

5️⃣ Acessar a documentação automática

Swagger UI:
👉 http://127.0.0.1:8000/docs

ReDoc:
👉 http://127.0.0.1:8000/redoc

🧪 Principais Endpoints
👤 Usuários
Método	Endpoint	Função
POST	/users/	Criar usuário
GET	/users/	Listar usuários
GET	/users/{id}	Buscar por ID
DELETE	/users/{id}	Excluir

🧍 Pacientes
Método	Endpoint	Função
POST	/patients/	Criar paciente
GET	/patients/	Listar
GET	/patients/{id}	Buscar por ID
GET	/patients/cpf/{cpf}	Buscar por CPF
PUT	/patients/{id}	Atualizar
DELETE	/patients/{id}	Excluir

🩺 Triagens
Método	Endpoint	Função
POST	/triages/	Criar triagem
GET	/triages/	Listar ativas
GET	/triages/next	Próximo paciente
GET	/triages/by_priority	Fila ordenada
POST	/triages/{id}/finish	Finalizar atendimento
GET	/triages/log	Histórico
GET	/triages/log/patient/{id}	Histórico por paciente
GET	/triages/log/last	Último atendimento

🧱 Estrutura do projeto
Sistema-de-Triagem-Hospitalar/
│
├── app/
│   ├── main.py            # Inicialização FastAPI
│   ├── database.py        # Conexão com SQLite
│   ├── models.py          # Tabelas ORM
│   ├── schemas.py         # Schemas Pydantic
│   ├── crud.py            # Funções de CRUD
│   └── routers/
│       ├── users.py       
│       ├── patients.py    
│       └── triages.py     
│
├── sghss.db               # Banco de dados SQLite
├── requirements.txt        # Dependências
└── README.md               # Documentação

🛠️ Requisitos

Python 3.10+

FastAPI

Uvicorn

SQLAlchemy

Bcrypt

Banco: SQLite (criado automaticamente na primeira execução)

📄 Licença

Este projeto é destinado para fins educacionais.
Você pode usar, modificar e estudar o código livremente.

Contato

Wadson Torres Athayde Pereira
(41) 99867-2281
wadsontorres@gmail.com
