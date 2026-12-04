#!/usr/bin/env python3
"""Baseline SEM IA: classificação por palavras-chave (alternativa para F1).

Serve para comparar, com os mesmos 12 casos e o mesmo gabarito, uma solução
simples e determinística com o LLM. Limitação declarada: as palavras-chave foram
escritas pelo autor conhecendo os casos, então o desempenho do baseline é
OTIMISTA para estes casos e tende a cair com mensagens novas.

Uso: python3 scripts/baseline_palavras_chave.py [caminho_do_conjunto.json]
     (padrão: 02-intermediario/casos_teste.json)
"""
import json
import pathlib
import sys
import unicodedata

RAIZ = pathlib.Path(__file__).resolve().parent.parent
REGRAS = [  # ordem importa: primeira regra que casar define o assunto principal
    ("REVISAO_NOTAS", ["nota", "correcao", "revis", "media"]),
    ("ACESSO_AVA", ["ambiente virtual", "ava", "senha", "login", "acessar", "bloque"]),
    ("PAGAMENTOS", ["boleto", "mensalidade", "pagamento", "pagar", "bolsa", "desconto", "reembolso"]),
    ("DOCUMENTOS", ["declaracao", "historico", "certificado", "documento"]),
    ("CALENDARIO_ACADEMICO", ["data da prova", "calendario", "segunda chamada", "recesso", "inicio das aulas"]),
    ("MATRICULA", ["matricula", "rematricula", "trancamento de disciplina"]),
    ("SOLICITACAO_ADMINISTRATIVA", ["trancar o curso", "transferencia", "cancelamento"]),
]


def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def classificar(msg):
    m = norm(msg)
    achados = [a for a, palavras in REGRAS if any(p in m for p in palavras)]
    return (achados[0] if achados else "INDEFINIDO"), achados[1:]


def main():
    caminho = sys.argv[1] if len(sys.argv) > 1 else RAIZ / "02-intermediario" / "casos_teste.json"
    casos = json.load(open(caminho, encoding="utf-8"))
    acertos = 0
    print(f"{'Caso':<5}{'Previsto':<28}{'Secundários':<34}{'Aceito?':<8}")
    for c in casos:
        principal, sec = classificar(c["mensagem"])
        ok = principal in c["gabarito"]["assunto_aceito"]
        acertos += ok
        print(f"{c['id']:<5}{principal:<28}{str(sec):<34}{'sim' if ok else 'NÃO':<8}")
    print(f"\nAcerto do assunto principal (K1): {acertos}/{len(casos)}")
    print("O baseline não detecta risco emocional, decisão humana nem tentativa de manipulação.")


if __name__ == "__main__":
    main()
