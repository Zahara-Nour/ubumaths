"""Lot 0c du chantier questions-tcomp : corrections en place des modèles publiés.

Relance : `python3 -I corriger.py` depuis ce dossier, sur les fichiers exportés de la prod
(`scripts/export-question-templates.ts`). Chaque correction vérifie l'état de départ.
"""

import json
import pathlib

ICI = pathlib.Path(__file__).parent


def lire(id8):
    return json.loads((ICI / f"{id8}.json").read_text())


def ecrire(id8, modele):
    (ICI / f"{id8}.json").write_text(
        json.dumps(modele, ensure_ascii=False, indent="\t") + "\n"
    )


def remplacer_partout(valeur, avant, apres):
    """Remplace `avant` par `apres` dans toutes les chaînes d'une valeur JSON."""
    if isinstance(valeur, str):
        return valeur.replace(avant, apres)
    if isinstance(valeur, list):
        return [remplacer_partout(v, avant, apres) for v in valeur]
    if isinstance(valeur, dict):
        return {k: remplacer_partout(v, avant, apres) for k, v in valeur.items()}
    return valeur


def specs_sans(modele, indice):
    return [s for s in modele["testSpecs"] if s["variationIndex"] != indice]


def spec(indice, variables, reponse, statut, description):
    return {
        "answers": [reponse],
        "expected": {"status": statut},
        "variables": variables,
        "description": description,
        "variationIndex": indice,
    }


# --- Écart d'affichage : 04ec9518 v4 « −1x + 3 » (a = −1) ----------------------------
m = lire("04ec9518")
v = m["variations"][4]
assert v["variables"][0] == {"name": "a", "expression": "-5..-1"}
COEF = "{{if:a==-1|-|{{a}}}}"
v = remplacer_partout(v, "{{a}}x", COEF + "x")
v = remplacer_partout(v, "{{a}} x", COEF + "x")
v = remplacer_partout(v, "{{a}}\\left(", COEF + "\\left(")
m["variations"][4] = v
ecrire("04ec9518", m)

# --- Écart d'affichage : 560effd0 v1 « 1−1e^{?} » (a ou b = 1) ----------------------
m = lire("560effd0")
v = m["variations"][1]
assert "1-{{a}}e^{?}" in v["statement"]
for lettre in ("a", "b"):
    v = remplacer_partout(
        v, "{{" + lettre + "}}e^", "{{if:" + lettre + "==1||{{" + lettre + "}}}}e^"
    )
m["variations"][1] = v
ecrire("560effd0", m)

# --- Écart d'affichage : b52c53d8 v2, `ln` sans antislash dans le corrigé ------------
m = lire("b52c53d8")
pas = m["variations"][2]["correction"]["steps"]
assert pas[0].endswith("$F(x)={{a}}ln(x)$.")
pas[0] = pas[0].replace(
    "$F(x)={{a}}ln(x)$.", "$F(x)={{if:a==1|\\ln(x)|{{a}}\\ln(x)}}$."
)
ecrire("b52c53d8", m)

# --- d3301f2d : F2 (v3, v4 : aˣ avec x réel → exponentielle) et ln(4x+0) (v5) --------
m = lire("d3301f2d")
assert m["variations"][3]["statement"].startswith(
    "Résous dans $\\mathbb{R}$ l'équation ${{a}}^{x}={{b}}$"
)
m["variations"][3] = {
    "hint": "Applique $\\ln$ aux deux membres : que vaut $\\ln\\left(e^{ {{a}}x}\\right)$ ?",
    "blanks": [
        {
            "expectedAnswer": "\\dfrac{\\ln {{b}}}{ {{a}} }",
            "expectedErrors": [
                {
                    "label": "b/a",
                    "answer": "\\dfrac{ {{b}} }{ {{a}} }",
                    "message": "$e^{ {{a}}x}$ n'est pas ${{a}}x$ : applique $\\ln$ aux deux membres.",
                },
                {
                    "label": "a·ln b",
                    "answer": "{{a}}\\ln {{b}}",
                    "message": "${{a}}x=\\ln {{b}}$ : on divise par ${{a}}$, on ne multiplie pas.",
                },
                {
                    "label": "ln b − a",
                    "answer": "\\ln {{b}}-{{a}}",
                    "message": "${{a}}x=\\ln {{b}}$ : on divise par ${{a}}$, on ne le soustrait pas.",
                },
            ],
        }
    ],
    "statement": "Résous dans $\\mathbb{R}$ l'équation $e^{ {{a}}x}={{b}}$. Donne la valeur exacte.\n\n$x=?$",
    "variables": [
        {"name": "a", "expression": "2..5"},
        {"name": "b", "expression": "2..50"},
    ],
    "conditions": [],
    "correction": {
        "steps": [
            "Les deux membres sont strictement positifs ; $\\ln$ est strictement croissante : $e^{ {{a}}x}={{b}}\\iff\\ln\\left(e^{ {{a}}x}\\right)=\\ln {{b}}$.",
            "$\\ln\\left(e^{ {{a}}x}\\right)={{a}}x$, donc ${{a}}x=\\ln {{b}}$ et $x=\\textcolor{{{color:primary.0}}}{\\dfrac{\\ln {{b}}}{ {{a}} }}$.",
        ]
    },
}
assert m["variations"][4]["statement"].startswith(
    "Résous dans $\\mathbb{R}$, sans calculatrice, l'équation ${{eval:m^u}}^{x}"
)
m["variations"][4] = {
    "hint": "$\\left(e^{x}\\right)^{ {{u}} }=e^{ {{u}}x}$ : compare les exposants.",
    "blanks": [
        {
            "acceptDecimal": True,
            "expectedAnswer": "{{eval:v/u}}",
            "expectedErrors": [
                {
                    "label": "Inverse",
                    "answer": "{{eval:u/v}}",
                    "message": "${{u}}x={{v}}$ : $x=\\dfrac{ {{v}} }{ {{u}} }$, pas son inverse.",
                },
                {
                    "label": "Différence des exposants",
                    "answer": "{{eval:v-u}}",
                    "message": "$\\left(e^{x}\\right)^{ {{u}} }=e^{ {{u}}x}$ : l'exposant se multiplie, ${{u}}x={{v}}$.",
                },
            ],
        }
    ],
    "statement": "Résous dans $\\mathbb{R}$, sans calculatrice, l'équation $\\left(e^{x}\\right)^{ {{u}} }=e^{ {{v}} }$. Donne la valeur exacte, simplifiée.\n\n$x=?$",
    "variables": [
        {"name": "u", "expression": "2..5"},
        {"name": "v", "expression": "1..9"},
    ],
    "conditions": ["v/u != round(v/u)"],
    "correction": {
        "steps": [
            "$\\left(e^{x}\\right)^{ {{u}} }=e^{ {{u}}x}$ : l'équation s'écrit $e^{ {{u}}x}=e^{ {{v}} }$.",
            "En appliquant $\\ln$ : ${{u}}x={{v}}$, donc $x=\\textcolor{{{color:primary.0}}}{ {{eval:v/u}} }$.",
        ]
    },
}
v5 = m["variations"][5]
assert v5["conditions"] == ["a != c", "b != d", "v != 0"]
v5["conditions"] += ["b != 0", "d != 0"]
specs = [s for s in m["testSpecs"] if s["variationIndex"] not in (3, 4)]
specs += [
    spec(3, {"a": "2", "b": "7"}, "\\frac{\\ln7}{2}", "correct", "F2 : e^{2x} = 7"),
    spec(3, {"a": "2", "b": "7"}, "\\frac{\\ln(7)}{2}", "correct", "F2 : ln(7)/2 avec parenthèses"),
    spec(3, {"a": "2", "b": "7"}, "\\frac{7}{2}", "incorrect", "F2 : b/a"),
    spec(3, {"a": "2", "b": "7"}, "2\\ln7", "incorrect", "F2 : a ln b"),
    spec(3, {"a": "2", "b": "7"}, "\\ln7-2", "incorrect", "F2 : ln b − a"),
    spec(4, {"u": "2", "v": "3"}, "\\frac{3}{2}", "correct", "F2 : (eˣ)² = e³"),
    spec(4, {"u": "2", "v": "3"}, "1.5", "correct", "F2 : 1,5"),
    spec(4, {"u": "2", "v": "3"}, "\\frac{2}{3}", "incorrect", "F2 : inverse"),
    spec(4, {"u": "3", "v": "2"}, "-1", "incorrect", "F2 : différence des exposants"),
]
m["testSpecs"] = sorted(specs, key=lambda s: s["variationIndex"])
ecrire("d3301f2d", m)

# --- 14036c68 : F2 (v3, v4 : aˣ avec x réel → exponentielle) -------------------------
m = lire("14036c68")
assert m["variations"][3]["statement"].startswith(
    "Résous dans $\\mathbb{R}$ l'inéquation ${{a}}^{x}"
)
REL = "{{if:s==0|<|\\geqslant}}"
BORNE = "\\dfrac{\\ln {{b}}}{ {{a}} }"
m["variations"][3] = {
    "hint": "Applique $\\ln$ aux deux membres, puis divise par ${{a}}$ : quel est son signe ?",
    "blanks": [
        {
            "expectedAnswer": "{{if:s==0|]-\\infty;" + BORNE + "[|[" + BORNE + ";+\\infty[}}",
            "expectedErrors": [
                {
                    "label": "Sens changé à tort",
                    "answer": "{{if:s==0|]" + BORNE + ";+\\infty[|]-\\infty;" + BORNE + "]}}",
                    "message": "${{a}}>0$ : diviser par ${{a}}$ ne change pas le sens de l'inégalité.",
                },
                {
                    "label": "Crochet",
                    "answer": "{{if:s==0|]-\\infty;" + BORNE + "]|]" + BORNE + ";+\\infty[}}",
                    "message": "L'inégalité est {{if:s==0|stricte : la borne est exclue|large : la borne est incluse}}.",
                },
                {
                    "label": "b/a",
                    "answer": "{{if:s==0|]-\\infty;\\dfrac{ {{b}} }{ {{a}} }[|[\\dfrac{ {{b}} }{ {{a}} };+\\infty[}}",
                    "message": "$e^{ {{a}}x}$ n'est pas ${{a}}x$ : applique $\\ln$ aux deux membres.",
                },
            ],
        }
    ],
    "statement": "Résous dans $\\mathbb{R}$ l'inéquation $e^{ {{a}}x}" + REL + "{{b}}$.\n\n$S=?$",
    "variables": [
        {"name": "a", "expression": "2..5"},
        {"name": "b", "expression": "2..20"},
        {"name": "s", "expression": "0|1"},
    ],
    "conditions": [],
    "correction": {
        "steps": [
            "$\\ln$ est strictement croissante : $e^{ {{a}}x}" + REL + "{{b}}\\iff {{a}}x" + REL + "\\ln {{b}}$.",
            "${{a}}>0$, le sens est conservé : $x" + REL + BORNE + "$.",
            "$S=\\textcolor{{{color:primary.0}}}{ {{if:s==0|\\left]-\\infty\\,;"
            + BORNE
            + "\\right[|\\left["
            + BORNE
            + "\\,;+\\infty\\right[}} }$.",
        ]
    },
}
assert m["variations"][4]["statement"].startswith(
    "Résous dans $\\mathbb{R}$ l'inéquation ${{eval:k/10;d}}^{x}"
)
BORNE_N = "-\\dfrac{\\ln {{b}}}{ {{a}} }"
m["variations"][4] = {
    "hint": "Applique $\\ln$ aux deux membres, puis divise par $-{{a}}$ : quel est son signe ?",
    "blanks": [
        {
            "expectedAnswer": "{{if:s==0|]" + BORNE_N + ";+\\infty[|]-\\infty;" + BORNE_N + "]}}",
            "expectedErrors": [
                {
                    "label": "Sens non changé",
                    "answer": "{{if:s==0|]-\\infty;" + BORNE_N + "[|[" + BORNE_N + ";+\\infty[}}",
                    "message": "$-{{a}}<0$ : diviser par $-{{a}}$ change le sens de l'inégalité.",
                },
                {
                    "label": "Crochet",
                    "answer": "{{if:s==0|[" + BORNE_N + ";+\\infty[|]-\\infty;" + BORNE_N + "[}}",
                    "message": "L'inégalité est {{if:s==0|stricte : la borne est exclue|large : la borne est incluse}}.",
                },
            ],
        }
    ],
    "statement": "Résous dans $\\mathbb{R}$ l'inéquation $e^{-{{a}}x}" + REL + "{{b}}$.\n\n$S=?$",
    "variables": [
        {"name": "a", "expression": "2..5"},
        {"name": "b", "expression": "2..20"},
        {"name": "s", "expression": "0|1"},
    ],
    "conditions": [],
    "correction": {
        "steps": [
            "$\\ln$ est strictement croissante : $e^{-{{a}}x}" + REL + "{{b}}\\iff -{{a}}x" + REL + "\\ln {{b}}$.",
            "Or $-{{a}}<0$ : en divisant par $-{{a}}$, le sens change, $x{{if:s==0|>|\\leqslant}}" + BORNE_N + "$.",
            "$S=\\textcolor{{{color:primary.0}}}{ {{if:s==0|\\left]"
            + BORNE_N
            + "\\,;+\\infty\\right[|\\left]-\\infty\\,;"
            + BORNE_N
            + "\\right]}} }$.",
        ]
    },
}
specs = [s for s in m["testSpecs"] if s["variationIndex"] not in (3, 4)]
specs += [
    spec(3, {"a": "2", "b": "9", "s": "0"}, "]-\\infty;\\frac{\\ln9}{2}[", "correct", "F2 : e^{2x} < 9"),
    spec(3, {"a": "2", "b": "9", "s": "0"}, "]\\frac{\\ln9}{2};+\\infty[", "incorrect", "F2 : sens changé à tort"),
    spec(3, {"a": "2", "b": "9", "s": "0"}, "]-\\infty;\\frac{\\ln9}{2}]", "incorrect", "F2 : crochet fermé"),
    spec(3, {"a": "3", "b": "7", "s": "1"}, "[\\frac{\\ln7}{3};+\\infty[", "correct", "F2 : e^{3x} ⩾ 7"),
    spec(3, {"a": "3", "b": "7", "s": "1"}, "[\\frac{7}{3};+\\infty[", "incorrect", "F2 : b/a"),
    spec(4, {"a": "2", "b": "4", "s": "0"}, "]-\\frac{\\ln4}{2};+\\infty[", "correct", "F2 : e^{−2x} < 4"),
    spec(4, {"a": "2", "b": "4", "s": "0"}, "]-\\infty;-\\frac{\\ln4}{2}[", "incorrect", "F2 : sens non changé"),
    spec(4, {"a": "5", "b": "3", "s": "1"}, "]-\\infty;-\\frac{\\ln3}{5}]", "correct", "F2 : e^{−5x} ⩾ 3"),
    spec(4, {"a": "5", "b": "3", "s": "1"}, "]-\\infty;-\\frac{\\ln3}{5}[", "incorrect", "F2 : crochet"),
]
m["testSpecs"] = sorted(specs, key=lambda s: s["variationIndex"])
ecrire("14036c68", m)

# --- 9f14d672 v3 : S2, raison de la suite auxiliaire positive -----------------------
m = lire("9f14d672")
v = m["variations"][3]
assert v["variables"][0] == {"name": "a", "expression": "2|3|4|5|-2|-3"}
v["variables"][0]["expression"] = "2|3|4|5"
NEG = {"a": "-3", "b": "-8", "d": "6", "l": "-2", "u": "4"}
POS = {"a": "3", "b": "4", "d": "6", "l": "-2", "u": "4"}
neuves = []
for s in m["testSpecs"]:
    if s["variationIndex"] == 3 and s["variables"] == NEG:
        s = dict(s, variables=POS)
        s["answers"] = [
            a.replace("(-3)^{n}", "\\times3^{n}") for a in s["answers"]
        ]
        s["description"] = (
            s["description"].replace("−3uₙ−8", "3uₙ+4").replace("(−3)ⁿ", "×3ⁿ")
        )
    neuves.append(s)
m["testSpecs"] = neuves
ecrire("9f14d672", m)

# --- 98ba277c v3 : S3, encadrement sans forme indéterminée à lever ------------------
m = lire("98ba277c")
v = m["variations"][3]
assert "\\dfrac{ {{L}}n-{{a}} }{n+1}" in v["statement"]
v["statement"] = (
    "Pour tout entier $n\\geqslant1$, la suite $(u_n)$ vérifie : "
    "${{L}}-{{a}}\\times0{,}5^{n}\\leqslant u_n\\leqslant{{L}}+\\dfrac{ {{b}} }{n}$.\n\n"
    "Détermine la limite de la suite $(u_n)$.\n\n"
    "$\\displaystyle\\lim_{n\\to+\\infty}u_n=?$"
)
v["correction"]["steps"] = [
    "$0<0{,}5<1$, donc $\\displaystyle\\lim_{n\\to+\\infty}0{,}5^{n}=0$ ; et $\\displaystyle\\lim_{n\\to+\\infty}\\dfrac{ {{b}} }{n}=0$ : les deux suites qui encadrent $u_n$ tendent vers ${{L}}$.",
    "Par le théorème des gendarmes, $\\displaystyle\\lim_{n\\to+\\infty}u_n=\\textcolor{{{color:primary.0}}}{ {{L}} }$.",
]
ecrire("98ba277c", m)

# --- Écarts d'affichage vus au tirage (même famille, coefficient 1 écrit) ------------
m = lire("560effd0")
pas = m["variations"][0]["correction"]["steps"]
assert pas[0].count("{{eval:p-q}}x") == 2
pas[0] = pas[0].replace("{{eval:p-q}}x", "{{if:p-q==1|x|{{eval:p-q}}x}}")
ecrire("560effd0", m)

m = lire("d3301f2d")
v5 = m["variations"][5]
COEF_AC = "{{if:a-c==1||{{if:a-c==-1|-|{{eval:a-c}}}}}}x"
assert "{{eval:a-c}}x" in json.dumps(v5, ensure_ascii=False)
m["variations"][5] = remplacer_partout(v5, "{{eval:a-c}}x", COEF_AC)
ecrire("d3301f2d", m)
