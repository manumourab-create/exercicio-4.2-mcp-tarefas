import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> dict:
    servidor = Path(__file__).with_name("servidor_mcp.py")
    parametros = StdioServerParameters(command=sys.executable, args=[str(servidor)])
    async with stdio_client(parametros) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()
            ferramentas = await sessao.list_tools()
            nomes = [ferramenta.name for ferramenta in ferramentas.tools]

            criacao = await sessao.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            if criacao.isError:
                raise RuntimeError(criacao.content[0].text)
            tarefa = json.loads(criacao.content[0].text)

            consulta = await sessao.call_tool("listar_tarefas", {})
            if consulta.isError:
                raise RuntimeError(consulta.content[0].text)
            # O SDK usa o campo result para respostas estruturadas em lista.
            tarefas = consulta.structuredContent["result"]
            if tarefa not in tarefas:
                raise RuntimeError("A tarefa recém-criada não apareceu na consulta.")

            return {
                "tools": nomes,
                "criar_resultado": tarefa,
                "listar_resultado": tarefas,
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main()), ensure_ascii=False))
