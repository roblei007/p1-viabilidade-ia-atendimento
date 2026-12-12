#!/usr/bin/env python3
"""Monta o prompt completo (versão + mensagem do caso) para colar numa interface de IA.

Uso:
  python scripts/montar_prompt.py v3 C05              # imprime o prompt pronto
  python scripts/montar_prompt.py v3 C05 --copiar     # também copia para a área de transferência
  python scripts/montar_prompt.py v3 H01              # casos do conjunto externo (H01..H06)
  python scripts/montar_prompt.py v2 --todos          # grava todos os casos em 02-intermediario/resultados/prompts_montados/v2/
  python scripts/montar_prompt.py --listar            # lista os casos disponíveis

Não envia nada a nenhum serviço: apenas prepara o texto.
"""
import json
import pathlib
import re
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
INT = RAIZ / "02-intermediario"
ARQ_PROMPTS = {
    "v1": RAIZ / "01-basico" / "prompt_v1.md",
    "v2": INT / "prompts" / "prompt_v2.md",
    "v3": INT / "prompts" / "prompt_v3.md",
}


def carregar_casos():
    casos = {}
    for nome in ("casos_teste.json", "casos_validacao_externa.json"):
        caminho = INT / nome
        with caminho.open(encoding="utf-8") as arquivo:
            for caso in json.load(arquivo):
                casos[caso["id"]] = caso
    return casos


def carregar_prompt(versao):
    texto = ARQ_PROMPTS[versao].read_text(encoding="utf-8")
    blocos = re.findall(r"```text\n(.*?)```", texto, flags=re.S)
    if not blocos:
        sys.exit(f"Bloco ```text não encontrado em {ARQ_PROMPTS[versao]}")
    return blocos[0].rstrip("\n") + "\n"


def montar(versao, caso):
    # replace simples (não usa .format para não conflitar com as chaves do JSON do prompt)
    return carregar_prompt(versao).replace("{{MENSAGEM}}", caso["mensagem"])


def copiar(texto):
    for cmd in (["pbcopy"], ["clip"], ["xclip", "-selection", "clipboard"], ["wl-copy"]):
        try:
            if cmd[0] == "clip":
                entrada = texto.encode("utf-16")
            else:
                entrada = texto.encode("utf-8")
            subprocess.run(cmd, input=entrada, check=True)
            return True
        except (FileNotFoundError, subprocess.CalledProcessError):
            continue
    return False


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    casos = carregar_casos()

    if "--listar" in flags:
        for cid, caso in casos.items():
            print(f"{cid}  [{caso['tipo']}]  {caso['mensagem'][:70]}")
        return
    if not args or args[0] not in ARQ_PROMPTS:
        sys.exit(__doc__)
    versao = args[0]

    if "--todos" in flags:
        saida = INT / "resultados" / "prompts_montados" / versao
        saida.mkdir(parents=True, exist_ok=True)
        for cid, caso in casos.items():
            (saida / f"{cid}.txt").write_text(
                montar(versao, caso),
                encoding="utf-8",
            )
        print(f"{len(casos)} prompts gravados em {saida}")
        return

    if len(args) < 2 or args[1].upper() not in casos:
        sys.exit("Informe um caso válido (use --listar).")
    texto = montar(versao, casos[args[1].upper()])
    print(texto)
    if "--copiar" in flags:
        print(
            "\n[copiado para a área de transferência]"
            if copiar(texto)
            else "\n[não foi possível copiar automaticamente: selecione e copie o texto acima]",
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()