# Fine-Tuning AI

API para criação de modelos de IA personalizados.

[![Python](https://img.shields.io/badge/python-3.11-blue)](https://www.python.org/)
[![Build](https://github.com/SEU_USUARIO/fine-tuning-ai/actions/workflows/python-app.yml/badge.svg)](https://github.com/SEU_USUARIO/fine-tuning-ai/actions)

## 🚀 Stack
- Backend: FastAPI
- Banco de Dados: PostgreSQL + FAISS/Pinecone
- Armazenamento: S3 ou local
- Autenticação: JWT / OAuth2
- Infra: Docker / Docker Compose

## 🏗 Estrutura do Projeto
fine-tuning-ai/
├─ api/
│  ├─ main.py
│  ├─ auth.py
│  └─ routes/
│      ├─ ingest.py
│      ├─ query.py
│      └─ analytics.py
├─ embeddings/
│  └─ embed.py
├─ ingest/
│  ├─ extract.py
│  └─ normalize.py
├─ db/
│  └─ migrations/
├─ infra/
│  ├─ docker-compose.yml
│  └─ Dockerfile
├─ tests/
│  ├─ test_ingest.py
│  └─ test_query.py
├─ requirements.txt
└─ README.md
