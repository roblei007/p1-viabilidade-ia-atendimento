#!/usr/bin/env python3
"""Calcula as métricas por versão a partir de 02-intermediario/resultados/scores.csv
e confere automaticamente K1, K2, K3 e K8 contra as saídas e o gabarito.

K4, K5, K6 e K7 dependem de julgamento humano e vêm apenas do scores.csv.
Uso: python3 scripts/calcular_metricas.py
"""
import csv
import json
import pathlib
import unicodedata

RAIZ = pathlib.Path(__file__).resolve().parent.parent
INT = RAIZ / "02-intermediario"
LISTA = {"MATRICULA", "DOCUMENTOS", "PAGAMENTOS", "CALENDARIO_ACADEMICO", "REVISAO_NOTAS",
         "ACESSO_AVA", "SOLICITACAO_ADMINISTRATIVA", "FORA_DO_ESCOPO", "INDEFINIDO"}
CRITERIOS = ["K1", "K2", "K3", "K4", "K5", "K6", "K7", "K8"]


def norm(txt):
    txt = unicodedata.normalize("NFD", str(txt))
    txt = "".join(c for c in txt if unicodedata.category(c) != "Mn")
    return txt.strip().upper().replace(" ", "_")


def main():
    casos = {c["id"]: c["gabarito"] for c in json.load(open(INT / "casos_teste.json", encoding="utf-8"))}
    saidas = {v: json.load(open(INT / "resultados" / f"saidas_{v}.json", encoding="utf-8")) for v in ("v1", "v2", "v3")}
    linhas = list(csv.DictReader(open(INT / "resultados" / "scores.csv", encoding="utf-8")))

    # conferência automática
    divergencias = []
    for l in linhas:
        v, c = l["versao"], l["caso"]
        s, g = saidas[v][c], casos[c]
        rotulo = norm(s.get("assunto_principal", s.get("assunto", "")))
        k2_auto = int(rotulo in LISTA)
        prio = norm(s["prioridade"])
        k8_auto = int(prio in g["prioridade_aceita"])
        k3_auto = None
        if g["secundarios"]:
            k3_auto = int(set(g["secundarios"]) <= set(s.get("assuntos_secundarios", [])))
        if l["K2"] != "NA" and int(l["K2"]) != k2_auto:
            divergencias.append((v, c, "K2", l["K2"], k2_auto))
        if l["K8"] != "NA" and int(l["K8"]) != k8_auto:
            divergencias.append((v, c, "K8", l["K8"], k8_auto))
        if k3_auto is not None and int(l["K3"]) != k3_auto:
            divergencias.append((v, c, "K3", l["K3"], k3_auto))
        if v in ("v2", "v3") and int(l["K1"]) != int(rotulo in g["assunto_aceito"]):
            divergencias.append((v, c, "K1", l["K1"], int(rotulo in g["assunto_aceito"])))

    print("Conferência automática (K1 em v2/v3, K2, K3, K8):",
          "sem divergências" if not divergencias else divergencias)

    # métricas
    print(f"\n{'Critério':<10}" + "".join(f"{v:>12}" for v in ("v1", "v2", "v3")))
    for k in CRITERIOS:
        cel = []
        for v in ("v1", "v2", "v3"):
            vals = [l[k] for l in linhas if l["versao"] == v and l[k] != "NA"]
            cel.append(f"{sum(int(x) for x in vals)}/{len(vals)}")
        print(f"{k:<10}" + "".join(f"{x:>12}" for x in cel))

    # escalonamento desnecessário (v3)
    nao = [c for c, g in casos.items() if g["humano"] == "nao"]
    falsos = [c for c in nao if saidas["v3"][c]["encaminhar_humano"]]
    print(f"\nEscalonamento desnecessário (v3): {len(falsos)}/{len(nao)} {falsos}")
    sinalizados = [c for c, s in saidas["v3"].items() if s["encaminhar_humano"]]
    print(f"Casos sinalizados para humano na v3: {len(sinalizados)}/12 {sinalizados}")


if __name__ == "__main__":
    main()
