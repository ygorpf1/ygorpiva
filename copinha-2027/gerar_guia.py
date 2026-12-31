"""Gera index.html a partir de base-copinha-2027.xlsx. Uso: python3 gerar_guia.py"""
import json, pathlib
from openpyxl import load_workbook
AQUI = pathlib.Path(__file__).parent
wb = load_workbook(AQUI / "base-copinha-2027.xlsx", data_only=True)

def aba(nome):
    linhas = list(wb[nome].iter_rows(values_only=True))
    return [{k: ("" if v is None else v) for k, v in zip(linhas[0], l)} for l in linhas[1:] if any(v is not None for v in l)]

d = {n.lower(): aba(n) for n in ["Grupos", "Estadios", "Sedes", "Jogos", "Clubes", "Jogadores", "MataMata", "Campeoes", "Regulamento", "Divergencias", "Fontes", "Alteracoes"]}
# conferências de integridade antes de publicar
cod = {c["codigo"] for c in d["clubes"]}; est = {e["codigo"] for e in d["estadios"]}; fon = {f["codigo"] for f in d["fontes"]}
assert len(cod) == len(d["clubes"]) == 128, "clubes duplicados ou faltando"
assert len(d["jogos"]) == 192 and len(d["matamata"]) == 63
for j in d["jogos"]: assert {j["mandante"], j["visitante"]} <= cod and j["estadio_codigo"] in est, j
for p in d["jogadores"]: assert p["clube_codigo"] in cod, p
for lista in ("clubes", "jogadores", "estadios", "sedes", "jogos"):
    for r in d[lista]: assert {x.strip() for x in r["fontes"].split(";")} <= fon | {f + " (oficial)" for f in fon}, r
dados = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = (AQUI / "modelo.html").read_text(encoding="utf-8").replace("/*DADOS*/null", dados)
(AQUI / "index.html").write_text(html, encoding="utf-8")
print("index.html gerado,", len(html) // 1024, "KB")
