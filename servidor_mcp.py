import httpx
from mcp.server.fastmcp import FastMCP

API = "http://localhost:8000"
mcp = FastMCP("tarefas-mcp", log_level="WARNING")


@mcp.tool()
def criar_tarefa(titulo: str) -> dict:
    """Cria uma tarefa pendente e devolve os dados gravados pela API."""
    resposta = httpx.post(f"{API}/tarefas", json={"titulo": titulo}, timeout=10)
    resposta.raise_for_status()
    return resposta.json()


@mcp.tool()
def listar_tarefas() -> list[dict]:
    """Consulta todas as tarefas da API, inclusive as já concluídas."""
    resposta = httpx.get(f"{API}/tarefas", timeout=10)
    resposta.raise_for_status()
    return resposta.json()


if __name__ == "__main__":
    mcp.run(transport="stdio")
