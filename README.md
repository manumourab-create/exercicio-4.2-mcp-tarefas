# Exercício 4.2 · Tarefas pelo Model Context Protocol

Rosy Emannuele Moura dos Santos Bomfim · IDP-TD 2026

O [cliente de teste](cliente_teste.py) inicia o [servidor MCP](servidor_mcp.py) e conversa com ele pela entrada e saída padrão. O servidor usa HTTP para criar e consultar tarefas na [API do exercício 4.1](https://github.com/manumourab-create/exercicio-4.1-api-tarefas).

| Ferramenta MCP | Requisição à API | Resultado |
| --- | --- | --- |
| `criar_tarefa(titulo)` | `POST /tarefas` | Tarefa com identificador, título e estado de conclusão |
| `listar_tarefas()` | `GET /tarefas` | Todas as tarefas do processo atual da API |

## Executar o teste

1. Na pasta da API do 4.1, ative o ambiente com as dependências daquele projeto e execute `python -m uvicorn app.main:app --host 127.0.0.1 --port 8000`.
2. Em outro terminal, na pasta deste projeto, use Python 3.10 ou superior.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python cliente_teste.py
```

O cliente consulta as ferramentas disponíveis, cria a tarefa “tarefa via mcp” e verifica se ela aparece na lista com o mesmo identificador. A saída padrão contém um único objeto JSON com `tools`, `criar_resultado` e `listar_resultado`. Se o teste for repetido, a lista incluirá as tarefas anteriores enquanto a API continuar em execução.

## Validar

Mantenha a API ativa e execute `autograde validar 4.2` neste terminal. O comando `python` precisa apontar para o ambiente em que o SDK MCP foi instalado. Consulte o [roteiro do exercício](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/tutorial_4.2.md).

## O que o MCP abstrai

Para criar uma tarefa, o cliente informa apenas o nome da ferramenta e o título. O servidor escolhe a rota, o método HTTP e a forma de enviar o JSON à API.
