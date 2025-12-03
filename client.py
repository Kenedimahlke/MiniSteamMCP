import asyncio
import sys
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

def mock_llm_decide(user_query):
    user_query = user_query.lower()
    if "resumo" in user_query or "relatório" in user_query or "market" in user_query:
        return "gerar_relatorio_marketplace", {}
    elif "preço" in user_query or "barato" in user_query or "custo" in user_query:
        
        import re
        match = re.search(r'\d+(\.\d+)?', user_query)
        price = float(match.group()) if match else 60.0
        return "buscar_jogo_por_preco", {"preco_maximo": price}
    
    else:
        genres = ['action', 'rpg', 'indie', 'adventure', 'strategy']
        found_genre = None
        for g in genres:
            if g in user_query.lower():
                found_genre = g
                break
        
        if found_genre:
             return "buscar_jogo_por_genero", {"genero": found_genre}
        
        if "terror" in user_query.lower() or "gênero" in user_query or "tipo" in user_query:
             words = user_query.split()
             if "terror" in user_query.lower():
                 return "buscar_jogo_por_genero", {"genero": "terror"}
             return "buscar_jogo_por_genero", {"genero": "unknown"}

    return None, None

async def run_client():
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["server.py"],
        env=None
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print(f"Connected to MiniSteam MCP Server. Available tools: {[t.name for t in tools.tools]}")

            queries = [
                "Quero um resumo do desempenho do mês",
                "Mostre jogos de RPG",
                "Quero jogos baratos abaixo de 20 reais",
                "Tem jogos de terror? (Teste de Guardrail)"
            ]

            for query in queries:
                print(f"\n--- User: {query} ---")
                
                tool_name, args = mock_llm_decide(query)
                
                if tool_name:
                    print(f"Agent: Decided to use tool '{tool_name}' with args {args}")
                    
                    try:
                        result = await session.call_tool(tool_name, arguments=args)
                        
                        output_text = result.content[0].text
                        print(f"Agent: Tool Output:\n{output_text}")
                        
                    except Exception as e:
                        print(f"Agent: Error calling tool: {e}")
                else:
                    print("Agent: Could not determine which tool to use.")

if __name__ == "__main__":
    asyncio.run(run_client())
