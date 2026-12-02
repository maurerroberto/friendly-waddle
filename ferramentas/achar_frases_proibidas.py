"""Procura, nos textos das fichas, o que as regras do Roberto (02/12/2026) proíbem:
1. expressões que citam a fonte do dado ("segundo o cadastro", "ficha técnica" etc.);
2. preço repetido: o preço pode aparecer no máximo 1 vez em cada campo de texto.

Uso (no computador do Roberto):
    py -3 -X utf8 achar_frases_proibidas.py "D:\\Claude roberto@imoveisem\\textos" saida.csv

Lê todos os .json e .txt da pasta (e subpastas). Nos .json, olha os campos de texto
(texto_simples, html, descricao, title, meta etc.). Gera um CSV com: arquivo, REF, campo,
expressão encontrada e a frase inteira onde ela aparece.
"""
import csv
import json
import re
import sys
from pathlib import Path

# Expressões que não podem aparecer no texto publicado.
# "cadastro de ..." (ex.: "cadastro de locatário") é permitido e fica de fora.
PADROES = [
    r"segundo\s+(?:a|o)\s+descri[cç][aã]o(?:\s+atual)?",
    r"(?:de\s+acordo\s+com|conforme|segundo|pela|na)\s+(?:a\s+)?descri[cç][aã]o\s+atual",
    r"descri[cç][aã]o\s+atual",
    r"(?:de\s+acordo\s+com|conforme|segundo|pelo|no|do)\s+(?:o\s+)?cadastro(?!\s+de\b)",
    r"(?:informad[oa]s?|registrad[oa]s?|cadastrad[oa]s?|que\s+consta[m]?|consta[m]?)\s+no\s+cadastro",
    r"ficha\s+t[eé]cnica",
    r"(?:de\s+acordo\s+com|conforme|segundo|pela|na)\s+(?:a\s+)?ficha(?!\s+t[eé]cnica)",
    r"(?:de\s+acordo\s+com|conforme|segundo|pelo|no)\s+(?:o\s+)?an[uú]ncio",
]
REGEX = re.compile("|".join(f"(?:{p})" for p in PADROES), re.IGNORECASE)

# Menções de preço: "R$ 1.250.000", "R$ 1,25 milhão", "1,2 milhão de reais", "850 mil reais".
PRECO = re.compile(
    r"R\$\s?\d[\d.,]*(?:\s?(?:milh[aã]o|milh[oõ]es|bilh[aã]o|bilh[oõ]es|mil))?"
    r"|\b\d[\d.,]*\s?(?:milh[aã]o|milh[oõ]es|mil)\s+de\s+reais\b"
    r"|\b\d[\d.,]*\s?mil\s+reais\b",
    re.IGNORECASE,
)
CAMPOS_TEXTO = None  # None = todos os campos de texto do JSON


def frases(texto):
    return re.split(r"(?<=[.!?])\s+|\n+", texto)


def textos_do_json(obj, prefixo=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from textos_do_json(v, f"{prefixo}.{k}" if prefixo else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from textos_do_json(v, f"{prefixo}[{i}]")
    elif isinstance(obj, str):
        yield prefixo, obj


def main(pasta, saida):
    linhas = []
    for arq in sorted(Path(pasta).rglob("*")):
        if arq.suffix.lower() not in (".json", ".txt") or "backup" in arq.name.lower():
            continue
        ref = re.match(r"[A-Z]{2}\d{4}", arq.stem)
        ref = ref.group(0) if ref else ""
        conteudo = arq.read_text(encoding="utf-8", errors="replace")
        if arq.suffix.lower() == ".json":
            try:
                pares = list(textos_do_json(json.loads(conteudo)))
            except json.JSONDecodeError:
                pares = [("(json inválido)", conteudo)]
        else:
            pares = [("texto", conteudo)]
        for campo, texto in pares:
            if campo.startswith(("texto_publicado_antes", "nota", "doc_swa")):
                continue
            texto_limpo = re.sub(r"<[^>]+>", " ", texto)
            precos = PRECO.findall(texto_limpo)
            if len(precos) > 1:
                linhas.append([str(arq), ref, campo, f"PREÇO REPETIDO ({len(precos)}x)", " | ".join(precos)])
            for frase in frases(texto_limpo):
                for m in REGEX.finditer(frase):
                    linhas.append([str(arq), ref, campo, m.group(0), frase.strip()])
    with open(saida, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["arquivo", "ref", "campo", "expressao", "frase (ou os preços encontrados)"])
        w.writerows(linhas)
    refs = sorted({l[1] for l in linhas})
    print(f"{len(linhas)} ocorrências em {len(refs)} fichas. CSV: {saida}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
