from mcp.server.fastmcp import FastMCP
import json
import datetime
import os
from data_structures import hash_table, bst, all_games

mcp = FastMCP("MiniSteamAgent")

VALID_GENRES = {'action', 'rpg', 'indie', 'adventure', 'strategy'}
LOG_FILE = "logs.json"

def log_operation(tool_name, input_data, output_data, status="success"):
    """Logs the operation to a JSON file."""
    log_entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "tool": tool_name,
        "input": input_data,
        "output": output_data,
        "status": status
    }
    
    logs = []
    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, 'r') as f:
                logs = json.load(f)
        except json.JSONDecodeError:
            pass
            
    logs.append(log_entry)
    
    with open(LOG_FILE, 'w') as f:
        json.dump(logs, f, indent=2)

@mcp.tool()
def buscar_jogo_por_genero(genero: str) -> str:
    """
    Busca jogos por gênero na Hash Table.
    Input: genero (str) - Deve ser um dos: action, rpg, indie, adventure, strategy.
    Output: JSON com a lista de jogos.
    """
    # Input Guardrail
    genero_lower = genero.lower()
    if genero_lower not in VALID_GENRES:
        error_msg = f"Erro: Gênero '{genero}' inválido. Permitidos: {', '.join(VALID_GENRES)}"
        log_operation("BuscarJogoPorGeneroTool", {"genero": genero}, error_msg, "error")
        return json.dumps({"error": error_msg})

    games = hash_table.search(genero_lower)
    
    # Output Guardrail
    result = {
        "jogos": [g.to_dict() for g in games]
    }
    
    # Log
    log_operation("BuscarJogoPorGeneroTool", {"genero": genero}, result)
    
    return json.dumps(result, indent=2)

@mcp.tool()
def buscar_jogo_por_preco(preco_maximo: float) -> str:
    """
    Busca jogos com preço até o valor máximo usando BST.
    Input: preco_maximo (float).
    Output: JSON com a lista de jogos.
    """
    # Logic
    games = bst.search_by_max_price(preco_maximo)
    
    # Output Guardrail
    result = {
        "jogos": [g.to_dict() for g in games]
    }
    
    # Log
    log_operation("BuscarJogoPorPrecoTool", {"preco_maximo": preco_maximo}, result)
    
    return json.dumps(result, indent=2)

@mcp.tool()
def gerar_relatorio_marketplace() -> str:
    """
    Gera um relatório geral do marketplace (mais barato, mais caro, total de vendas).
    Output: JSON com o resumo.
    """
    if not all_games:
        return json.dumps({"jogos": [], "resumo": "Sem dados"})

    cheapest = min(all_games, key=lambda g: g.price)
    most_expensive = max(all_games, key=lambda g: g.price)
    best_seller = max(all_games, key=lambda g: g.sales)
    
    report = {
        "resumo": {
            "jogo_mais_barato": cheapest.to_dict(),
            "jogo_mais_caro": most_expensive.to_dict(),
            "jogo_mais_vendido": best_seller.to_dict(),
            "total_jogos_cadastrados": len(all_games)
        },
        "jogos": [g.to_dict() for g in all_games] 
    }
    
    log_operation("GerarRelatorioMarketplaceTool", {}, report)
    
    return json.dumps(report, indent=2)

if __name__ == "__main__":
    mcp.run()
