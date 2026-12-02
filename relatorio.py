"""Gera a página site/index.html usando as funções de calculos.py."""
import os
from datetime import datetime, timezone
from pathlib import Path

from calculos import calcular_consumo_agua, calcular_imc

PESO_KG = 70
ALTURA_M = 1.75

commit = os.environ.get("GITHUB_SHA", "execucao-local")
commit_curto = commit[:7]
imc = calcular_imc(PESO_KG, ALTURA_M)
agua = calcular_consumo_agua(PESO_KG)
gerado_em = datetime.now(timezone.utc).strftime("%d/%m/%Y %H:%M UTC")

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Relatório IMC e Consumo de Água</title>
  <style>
    body {{ font-family: Arial, sans-serif; max-width: 640px; margin: 40px auto; padding: 0 16px; }}
    table {{ border-collapse: collapse; width: 100%; }}
    td, th {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
    code {{ background: #eee; padding: 2px 6px; border-radius: 4px; }}
  </style>
</head>
<body>
  <h1>Relatório IMC e Consumo de Água</h1>
  <p>Dados fixos: peso <strong>{PESO_KG} kg</strong> e altura <strong>{ALTURA_M} m</strong>.</p>
  <table>
    <tr><th>Cálculo</th><th>Resultado</th></tr>
    <tr><td>IMC</td><td>{imc}</td></tr>
    <tr><td>Consumo diário de água</td><td>{agua} L</td></tr>
  </table>
  <h2>Versão publicada</h2>
  <p>Commit: <code>{commit_curto}</code> (completo: <code>{commit}</code>)</p>
  <p>Gerado em: {gerado_em}</p>
</body>
</html>
"""

pasta = Path("site")
pasta.mkdir(exist_ok=True)
(pasta / "index.html").write_text(html, encoding="utf-8")
print(f"Página gerada em site/index.html (commit {commit_curto})")