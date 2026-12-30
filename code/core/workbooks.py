"""Build E-PROM workbooks (templates, example and data typed on the screen).

The files follow the layout documented in ``data_loader``, so whatever is built
here goes through the same validation and reading as an uploaded workbook.
"""

from __future__ import annotations
from io import BytesIO

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from .labels import LINGUISTIC_TERMS_BY_VALUE

TERMS = {
    "en": {v: t.capitalize() for v, t in LINGUISTIC_TERMS_BY_VALUE.items()},
    "pt": {
        1: "Igual importância", 2: "Fracamente mais importante",
        3: "Moderadamente mais importante", 4: "Moderadamente a fortemente mais importante",
        5: "Fortemente mais importante", 6: "Fortemente a muito fortemente mais importante",
        7: "Muito fortemente mais importante",
        8: "Muito fortemente a extremamente mais importante",
        9: "Extremamente mais importante",
    },
}
LEVELS = {
    "en": {"High": "High", "Medium": "Medium", "Low": "Low"},
    "pt": {"High": "Alta", "Medium": "Média", "Low": "Baixa"},
}
_LABELS = {
    "en": {
        "description": "Description", "criteria": "Criteria",
        "comparison": "Comparison with reference", "precision": "Attribute precision",
        "confidence": "Weight confidence", "guide": "Guide",
        "title": "FAHP-Express — reference, precision and confidence",
        "field": "Field", "guidance": "Guidance",
    },
    "pt": {
        "description": "Descrição", "criteria": "Critérios",
        "comparison": "Comparação com referência", "precision": "Precisão do atributo",
        "confidence": "Confiança do peso", "guide": "Guia",
        "title": "FAHP-Express — referência, precisão e confiança",
        "field": "Campo", "guidance": "Orientação",
    },
}
_EVAL_GUIDE = {
    "en": [
        ("Sheets", "One sheet per decision maker (sheet name = decision-maker name). Sheets named Guide, _Lists or Instructions are ignored."),
        ("ID", "Alternative identifier. Every decision maker must use the same IDs."),
        ("Description", "Alternative description (shown in the charts)."),
        ("Criteria", "From column C onward. Use the same criterion names in every sheet; the order may differ."),
        ("Ordinal criteria", "Integers inside a 1-5, 1-7 or 1-9 scale (a 1-10 scale is not supported)."),
        ("Continuous criteria", "Any real number in the original unit, e.g. cost in R$."),
        ("Blank cells", "Not allowed: every alternative needs a value for every criterion."),
    ],
    "pt": [
        ("Abas", "Uma aba por decisor (nome da aba = nome do decisor). Abas chamadas Guia, _Lists ou Instruções são ignoradas."),
        ("ID", "Identificador da alternativa. Todos os decisores devem usar os mesmos IDs."),
        ("Descrição", "Descrição da alternativa (aparece nos gráficos)."),
        ("Critérios", "A partir da coluna C. Use os mesmos nomes de critério em todas as abas; a ordem pode mudar."),
        ("Critérios ordinais", "Inteiros em uma escala de 1 a 5, 1 a 7 ou 1 a 9 (a escala de 1 a 10 não é aceita)."),
        ("Critérios contínuos", "Qualquer número real na unidade original, por exemplo custo em R$."),
        ("Células vazias", "Não são aceitas: toda alternativa precisa de um valor em cada critério."),
    ],
}
_FAHP_GUIDE = {
    "en": [
        ("Sheets", "One sheet per decision maker, with the same sheet names as the evaluation workbook."),
        ("Criteria", "Same names as in the evaluation workbook. The FIRST criterion is that decision maker's reference."),
        ("Comparison with reference", "How many times more important the reference is than each criterion: 1 Equal importance ... 9 Extremely more important. Numbers 1-9 are also accepted."),
        ("Reference", "Choose the criterion you consider most important, so every other value is at least 1."),
        ("Attribute precision", "How sure you are of your EVALUATIONS on the criterion: High, Medium or Low. Sets the fuzzy width of the values. Blank = High."),
        ("Weight confidence", "Optional. How sure you are of the IMPORTANCE of the criterion: High, Medium or Low. Sets the fuzzy width of the weight. Blank = Medium."),
    ],
    "pt": [
        ("Abas", "Uma aba por decisor, com os mesmos nomes de aba da planilha de avaliações."),
        ("Critérios", "Os mesmos nomes da planilha de avaliações. O PRIMEIRO critério é a referência daquele decisor."),
        ("Comparação com referência", "Quantas vezes a referência é mais importante que cada critério: 1 Igual importância ... 9 Extremamente mais importante. Números de 1 a 9 também são aceitos."),
        ("Referência", "Escolha o critério que você considera mais importante, para que os demais valores sejam pelo menos 1."),
        ("Precisão do atributo", "Quanta certeza você tem das suas AVALIAÇÕES no critério: Alta, Média ou Baixa. Define a largura fuzzy dos valores. Em branco = Alta."),
        ("Confiança do peso", "Opcional. Quanta certeza você tem da IMPORTÂNCIA do critério: Alta, Média ou Baixa. Define a largura fuzzy do peso. Em branco = Média."),
    ],
}

_HEAD = PatternFill("solid", fgColor="305496")
_SIDE = PatternFill("solid", fgColor="DCE6F1")


def _head(cells):
    for c in cells:
        c.fill = _HEAD
        c.font = Font(bold=True, color="FFFFFF")
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")


def _guide_sheet(wb, lang, rows):
    L = _LABELS[lang]
    ws = wb.create_sheet(L["guide"])
    ws.append([L["field"], L["guidance"]])
    _head(ws[1])
    for row in rows:
        ws.append(list(row))
        ws.cell(ws.max_row, 1).font = Font(bold=True)
        ws.cell(ws.max_row, 2).alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 95


def _bytes(wb):
    out = BytesIO()
    wb.save(out)
    return out.getvalue()


def build_evaluation_workbook(ids, descriptions, criteria, evaluations, lang="en"):
    """evaluations: {DM: rows [alternative][criterion]}; None leaves a blank cell."""
    L = _LABELS[lang]
    wb = Workbook()
    wb.remove(wb.active)
    for name, rows in evaluations.items():
        ws = wb.create_sheet(str(name)[:31])
        ws.append(["ID", L["description"], *criteria])
        _head(ws[1])
        for i, alt in enumerate(ids):
            ws.append([alt, descriptions[i], *rows[i]])
        ws.freeze_panes = "C2"
        ws.row_dimensions[1].height = 32
        ws.column_dimensions["A"].width = 8
        ws.column_dimensions["B"].width = 38
        for c in range(3, len(criteria) + 3):
            ws.column_dimensions[get_column_letter(c)].width = 16
    _guide_sheet(wb, lang, _EVAL_GUIDE[lang])
    return _bytes(wb)


def build_fahp_workbook(judgments, lang="en"):
    """judgments: {DM: {"criteria", "values" (1-9), "precision", "confidence"}}.

    ``criteria`` lists the reference first. ``precision`` / ``confidence`` use the
    canonical labels High / Medium / Low.
    """
    L, terms, levels = _LABELS[lang], TERMS[lang], LEVELS[lang]
    wb = Workbook()
    wb.remove(wb.active)
    for name, j in judgments.items():
        ws = wb.create_sheet(str(name)[:31])
        n = len(j["criteria"])
        ws["A1"] = L["title"]
        ws["A1"].font = Font(bold=True, size=13)
        rows = [
            [L["criteria"], *j["criteria"]],
            [L["comparison"], *[
                terms[int(v)] if float(v).is_integer() and int(v) in terms else v
                for v in j["values"]
            ]],
            [L["precision"], *[levels.get(x, x) for x in j["precision"]]],
            [L["confidence"], *[levels.get(x, x) for x in j["confidence"]]],
        ]
        for r, row in enumerate(rows, start=3):
            for c, value in enumerate(row, start=1):
                cell = ws.cell(r, c, value)
                cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center" if c > 1 else None)
            ws.cell(r, 1).fill = _SIDE
            ws.cell(r, 1).font = Font(bold=True)
        _head(ws[3][: n + 1])
        ws.row_dimensions[4].height = 48
        ws.column_dimensions["A"].width = 30
        last = get_column_letter(n + 1)
        for c in range(2, n + 2):
            ws.column_dimensions[get_column_letter(c)].width = 20
        for rng, ref in (
            (f"B4:{last}4", "=_Lists!$A$2:$A$10"),
            (f"B5:{last}6", "=_Lists!$B$2:$B$4"),
        ):
            dv = DataValidation(type="list", formula1=ref, allow_blank=True)
            dv.add(rng)
            ws.add_data_validation(dv)
        ws.freeze_panes = "B4"
    _guide_sheet(wb, lang, _FAHP_GUIDE[lang])
    ls = wb.create_sheet("_Lists")
    ls.append(["scale", "level"])
    for v in range(1, 10):
        ls.append([terms[v], list(levels.values())[v - 1] if v <= 3 else None])
    ls.sheet_state = "hidden"
    return _bytes(wb)
