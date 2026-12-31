"""Roda os cinco cenários de TESTES.txt no Claude, com os arquivos finais.

Uso: python3 testes/rodar_cenarios.py "<pasta com salesadvisor-base-*.txt>" [áreas] [modelo]
Exemplo: python3 testes/rodar_cenarios.py scripts-por-area geral,odontologia sonnet

Precisa do comando `claude` com login feito. Grava em testes/saida/, que fica fora do Git:
as respostas repetem trechos das bases, que são conteúdo pago. O resultado precisa ser
lido por uma pessoa; este script não dá nota.
"""
import json, pathlib, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PERGUNTAS = re.findall(r"^\d\. “(.+?)”", (RAIZ / "TESTES.txt").read_text(encoding="utf-8"), re.M)


def perguntar(base, i, modelo, vazio):
    partes = [(RAIZ / "INSTRUCOES.txt").read_text(encoding="utf-8")]
    for arq in (base, RAIZ / "minha-clinica.txt"):
        partes.append(f'<arquivo nome="{arq.name}">\n{arq.read_text(encoding="utf-8")}\n</arquivo>')
    r = subprocess.run(
        ["claude", "-p", "--model", modelo, "--tools", "", "--setting-sources", "", "--strict-mcp-config",
         "--no-session-persistence", "--output-format", "json", "--system-prompt", "\n\n".join(partes)],
        input=PERGUNTAS[i], capture_output=True, text=True, cwd=vazio, timeout=150)
    try:
        resposta = json.loads(r.stdout)["result"]
    except (ValueError, KeyError):
        resposta = "ERRO: " + (r.stderr or r.stdout)[:300]
    return {"base": base.name, "cenario": i + 1, "pergunta": PERGUNTAS[i], "resposta": resposta}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if len(PERGUNTAS) != 5:
        sys.exit(f"Esperava 5 perguntas em TESTES.txt, achei {len(PERGUNTAS)}")
    bases = sorted(pathlib.Path(sys.argv[1]).rglob("salesadvisor-base-*.txt"))
    if len(sys.argv) > 2:
        areas = {f"salesadvisor-base-{a}.txt" for a in sys.argv[2].split(",")}
        bases = [b for b in bases if b.name in areas]
    if not bases:
        sys.exit("Nenhuma base encontrada")
    modelo = sys.argv[3] if len(sys.argv) > 3 else "sonnet"
    with tempfile.TemporaryDirectory() as vazio, ThreadPoolExecutor(4) as fila:
        saida = list(fila.map(lambda x: perguntar(*x, modelo, vazio), [(b, i) for b in bases for i in range(5)]))
    destino = RAIZ / "testes" / "saida"
    destino.mkdir(exist_ok=True)
    (destino / f"cenarios-{modelo}.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
    for s in saida:
        print(f"## {s['base']} · {s['cenario']}. {s['pergunta']}\n\n{s['resposta']}\n")
    sys.exit(any(s["resposta"].startswith("ERRO") for s in saida))


if __name__ == "__main__":
    main()
