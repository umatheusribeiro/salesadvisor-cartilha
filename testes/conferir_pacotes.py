"""Confere os 18 pacotes dos bumps. Só lê, não altera nada.

Uso: python3 testes/conferir_pacotes.py "<pasta 2-ORDER-BUMPS>"
A pasta precisa ter zips/ e por-nicho/. Sai com código 1 se algo falhar.
"""
import hashlib, pathlib, sys, zipfile

NICHOS = ["consulta-particular", "estetica-facial", "fisioterapia-dor",
          "generico-saude-estetica", "odontologia-implante", "oftalmologia"]
BUMPS = {"bump-1-reativacao-rfm": "reativacao-rfm", "bump-2-controle-comercial": "controle-comercial"}


def sha(dados):
    return hashlib.sha256(dados).hexdigest()


def esperados(tema):
    return ["LEIA-ME.txt", f"TESTE-planilha-{tema}.xlsx", f"guia-{tema}-editavel.docx",
            f"guia-{tema}.pdf", f"planilha-{tema}.xlsx"]


def conferir(base, nome, mapa):
    """mapa: caminho dentro do zip -> arquivo aberto correspondente."""
    caminho = base / "zips" / f"{nome}.zip"
    if not caminho.exists():
        return ["pacote não encontrado"], "-"
    erros = []
    with zipfile.ZipFile(caminho) as z:
        ruim = z.testzip()
        if ruim:
            erros.append(f"CRC inválido em {ruim}")
        dentro = {n for n in z.namelist() if not n.endswith("/")}
        for falta in sorted(set(mapa) - dentro):
            erros.append(f"falta {falta}")
        for sobra in sorted(dentro - set(mapa)):
            erros.append(f"arquivo inesperado {sobra}")
        for item in sorted(dentro & set(mapa)):
            if not mapa[item].exists():
                erros.append(f"sem arquivo aberto para {item}")
            elif sha(z.read(item)) != sha(mapa[item].read_bytes()):
                erros.append(f"conteúdo diferente em {item}")
    return erros, sha(caminho.read_bytes())[:12]


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    base, falhas = pathlib.Path(sys.argv[1]), 0
    for nicho in NICHOS:
        combo = {}
        for pasta, tema in BUMPS.items():
            aberto = base / "por-nicho" / nicho / pasta
            mapa = {a: aberto / a for a in esperados(tema)}
            combo.update({f"{pasta}/{a}": p for a, p in mapa.items()})
            falhas += mostrar(base, f"{pasta}-{nicho}", mapa)
        falhas += mostrar(base, f"combo-{nicho}", combo)
    print(f"\n{18 - falhas} de 18 pacotes certos")
    sys.exit(1 if falhas else 0)


def mostrar(base, nome, mapa):
    erros, h = conferir(base, nome, mapa)
    print(f"{'FALHOU' if erros else 'ok':6} {nome:52} {len(mapa):2} arquivos  {h}")
    for e in erros:
        print("       ", e)
    return bool(erros)


if __name__ == "__main__":
    main()
