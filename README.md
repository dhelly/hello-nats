# Hello NATS - Exemplos em Python

Este projeto contém exemplos práticos dos modelos de comunicação fundamentais do **NATS** utilizando Python. Criado para auxiliar nos estudos sobre mensageria e sistemas distribuídos.

## 🚀 Modelos Implementados

### 1. Publish/Subscribe (Pub/Sub)
Comunicação um-para-muitos desassociada.
- `subscriber.py`: Escuta mensagens em um tópico.
- `publisher.py`: Envia mensagens para um tópico.

### 2. Request/Reply (Req/Rep)
Comunicação síncrona de pergunta e resposta.
- `responder.py`: Recebe uma requisição e envia uma resposta imediata.
- `requester.py`: Envia uma requisição e aguarda o retorno.

---

## 🛠️ Pré-requisitos

1. **Servidor NATS**: Deve estar rodando em `localhost:4222`.
   - Via Docker: `docker run -p 4222:4222 -ti nats:latest`
2. **UV**: Este projeto utiliza o `uv` para gerenciamento de ambiente.

## 🏃 Como Rodar

### Pub/Sub
1. No primeiro terminal: `uv run subscriber.py`
2. No segundo terminal: `uv run publisher.py "Olá do NATS!"`

### Request/Reply
1. No primeiro terminal: `uv run responder.py`
2. No segundo terminal: `uv run requester.py`

---

## 💡 Conceitos para a Prova

- **Subjects**: Nomes dos tópicos (ex: `updates`).
- **Wildcards**:
  - `*`: Corresponde a um único token (ex: `news.*`).
  - `>`: Corresponde a um ou mais tokens (recursivo) (ex: `news.>`).
- **Ephemerality**: No Core NATS (sem JetStream), se não houver subscriber ativo no momento do publish, a mensagem é perdida (fire and forget).
