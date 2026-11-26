"""Gera evidence/resultados.xlsx a partir dos relatórios JUnit do Cypress.

Roda até sem relatório: nesse caso cria a planilha com os passos marcados como
"Não executado". Cada execução do Cypress sobrescreve o status dos passos.
"""

from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path
import xml.etree.ElementTree as ET

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / "evidence" / "reports"
SCREENSHOTS = ROOT / "evidence" / "screenshots"
OUTPUT = ROOT / "evidence" / "resultados.xlsx"

# Etapas do desafio organizadas na planilha. Os IDs casam com os títulos dos testes.
PASSOS = {
    "CT-01": (
        "Preparar ambiente",
        "Subir o laboratório e validar login com credenciais corretas",
        "analista / senha123",
    ),
    "CT-02": (
        "Testar comportamento normal",
        "Confirmar que uma senha incorreta é negada",
        "analista / senha-errada",
    ),
    "CT-03": (
        "Analisar e revalidar a falha",
        "Injeção permitida no modo vulnerável e negada no modo corrigido",
        "insumo de laboratório (ver spec Cypress)",
    ),
    "CT-04": (
        "Conferir o ambiente",
        "Validar o modo do servidor pelo endpoint de saúde",
        "GET /health",
    ),
}

COLUNAS = [
    "ID",
    "Etapa do desafio",
    "O que foi verificado",
    "Insumo / comando",
    "Modo",
    "Status",
    "Sucesso",
    "Evidência",
    "Detalhe",
]


def tag_simples(tag: str) -> str:
    """Remove namespace XML, se houver."""
    return tag.rsplit("}", 1)[-1]


def localizar_evidencia(identificador: str, modo: str) -> str:
    # Primeiro procura o print do modo executado; depois qualquer um do passo.
    for padrao in (f"{identificador}-*-{modo}*.png", f"{identificador}-*.png"):
        for arquivo in sorted(SCREENSHOTS.rglob(padrao)):
            return arquivo.relative_to(ROOT).as_posix()
    return "—"


def ler_resultados() -> list[dict[str, str]]:
    resultados: list[dict[str, str]] = []
    for arquivo in sorted(REPORTS.glob("junit-*.xml")):
        modo = arquivo.stem.removeprefix("junit-")
        arvore = ET.parse(arquivo)
        for caso in (e for e in arvore.iter() if tag_simples(e.tag) == "testcase"):
            nome = caso.attrib.get("name", "")
            encontrado = re.search(r"CT-\d+", nome)
            if not encontrado:
                continue
            identificador = encontrado.group(0)
            falhas = [
                e
                for e in caso
                if tag_simples(e.tag) in {"failure", "error"}
            ]
            mensagem = falhas[0].attrib.get("message", "") if falhas else ""
            resultados.append(
                {
                    "id": identificador,
                    "modo": modo,
                    "status": "Falha" if falhas else "Sucesso",
                    "sucesso": "Não" if falhas else "Sim",
                    "detalhe": mensagem or "—",
                }
            )
    return resultados


def estilizar(planilha) -> None:
    cabecalho = planilha[1]
    preenchimento = PatternFill("solid", fgColor="1F4E78")
    for celula in cabecalho:
        celula.font = Font(bold=True, color="FFFFFF")
        celula.fill = preenchimento
        celula.alignment = Alignment(vertical="center", wrap_text=True)
    planilha.freeze_panes = "A2"
    planilha.auto_filter.ref = planilha.dimensions

    larguras = [9, 26, 46, 34, 15, 16, 10, 52, 40]
    for indice, largura in enumerate(larguras, start=1):
        planilha.column_dimensions[get_column_letter(indice)].width = largura

    cores = {
        "Sim": PatternFill("solid", fgColor="C6EFCE"),
        "Não": PatternFill("solid", fgColor="FFC7CE"),
        "—": PatternFill("solid", fgColor="FFEB9C"),
    }
    for linha in planilha.iter_rows(min_row=2, min_col=7, max_col=7):
        celula = linha[0]
        if celula.value in cores:
            celula.fill = cores[celula.value]
    for linha in planilha.iter_rows(min_row=2):
        for celula in linha:
            celula.alignment = Alignment(vertical="top", wrap_text=True)


def main() -> None:
    REPORTS.mkdir(parents=True, exist_ok=True)
    SCREENSHOTS.mkdir(parents=True, exist_ok=True)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    resultados = ler_resultados()
    livro = Workbook()
    planilha = livro.active
    planilha.title = "Passos e testes"
    planilha.append(COLUNAS)

    for identificador, (etapa, verificacao, insumo) in PASSOS.items():
        executados = [r for r in resultados if r["id"] == identificador]
        if not executados:
            executados = [
                {
                    "modo": "—",
                    "status": "Não executado",
                    "sucesso": "—",
                    "detalhe": "Rode npm run test:lab",
                }
            ]
        for resultado in executados:
            planilha.append(
                [
                    identificador,
                    etapa,
                    verificacao,
                    insumo,
                    resultado["modo"],
                    resultado["status"],
                    resultado["sucesso"],
                    localizar_evidencia(identificador, resultado["modo"]),
                    resultado["detalhe"],
                ]
            )

    estilizar(planilha)

    modos = sorted({r["modo"] for r in resultados}) or ["—"]
    resumo = livro.create_sheet("Resumo")
    resumo.append(["Item", "Valor"])
    resumo.append(["Gerado em", datetime.now().strftime("%d/%m/%Y %H:%M")])
    resumo.append(["Modos executados", ", ".join(modos)])
    resumo.append(["Testes registrados", len(resultados)])
    resumo.append(["Sucessos", sum(1 for r in resultados if r["sucesso"] == "Sim")])
    resumo.append(["Falhas", sum(1 for r in resultados if r["sucesso"] == "Não")])
    resumo.append(["Evidências", "evidence/screenshots/ e evidence/videos/"])
    resumo.append(["Aviso", "Laboratório local: não usar fora de ambiente próprio"])
    for celula in resumo[1]:
        celula.font = Font(bold=True, color="FFFFFF")
        celula.fill = PatternFill("solid", fgColor="1F4E78")
    resumo.column_dimensions["A"].width = 24
    resumo.column_dimensions["B"].width = 58
    for linha in resumo.iter_rows(min_row=2):
        for celula in linha:
            celula.alignment = Alignment(vertical="top", wrap_text=True)

    try:
        livro.save(OUTPUT)
        destino = OUTPUT
    except PermissionError:
        # Arquivo aberto no Excel: não sobrescreve, entrega um arquivo alternativo.
        destino = OUTPUT.with_name("resultados-novo.xlsx")
        livro.save(destino)
        print(f"AVISO: {OUTPUT.name} parece estar aberta. Feche-a e renomeie {destino.name}.")

    print(f"Planilha gerada: {destino.relative_to(ROOT).as_posix()}")
    print(f"Testes registrados: {len(resultados)} | Modos: {', '.join(modos)}")


if __name__ == "__main__":
    main()
