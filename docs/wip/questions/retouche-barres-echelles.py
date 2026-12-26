"""Retouche CM1-135 et CM2-121 : grandes échelles (outil 36, #3469).

Ajoute deux variations À LA FIN de chaque modèle publié (les réponses des élèves gardent
l'indice de leur variation) : données au-delà de 100, boutons 10 · 20 · 25 · 50 · 100.
Données multiples du pas de l'échelle juste (20 → 2 ; 25 et 50 → 5 ; 100 → 10).
Phase 0 validée par David le 2026-11-30 (journal outil-barres-echelles).

Usage (depuis la racine du worktree) : python3 docs/wip/questions/retouche-barres-echelles.py
Idempotent : refuse un fichier qui a déjà plus de 3 variations.
"""

import json
from pathlib import Path

CM1 = Path("scripts/questions/cm1-7/08-construire-un-diagramme-en-barres.json")
CM2 = Path("scripts/questions/cm2-14b/03-construire-un-diagramme-en-barres.json")

INTRO = "L'axe a $10$ graduations : on prend la plus petite échelle où la plus grande barre rentre."
# « e » est réservée à la constante d'Euler : g, comme les variations déjà en prod
LETTRES = ["a", "b", "c", "d", "g"]

FIN = "Chaque barre monte jusqu'à son nombre {de_unite} ; une barre peut s'arrêter entre deux traits."


def de(unite):
    """« de livres », « d'entrées »"""
    return f"d'{unite}" if unite[0] in "aeéèêiouy" else f"de {unite}"


def variation(phrase, titre, axes, categories, unite, pas, lo, hi, echelle, seuil, nom_max):
    """Une variation : tableau des effectifs, `axe: à choisir`, toutes les barres à monter."""
    noms = LETTRES[: len(categories)]
    colonne = axes.split(" ; ")[0]
    tableau = "\n".join(f"| {c} | ${{{{{n}}}}}$ |" for c, n in zip(categories, noms))
    lignes = "\n".join(f"{c} = {{{{{n}}}}}" for c, n in zip(categories, noms))
    entete = f"| {colonne} | Nombre {de(unite)} |\n|---|---|"
    statement = (
        f"{phrase}\n\n{entete}\n{tableau}\n\n"
        "Choisis l'échelle de l'axe, puis construis le diagramme en barres.\n\n"
        f"```barres\ntitre: {titre}\naxes: {axes}\n{lignes}\naxe: à choisir\nplacer: toutes\n```"
    )
    variables = [{"name": f"k{n}", "expression": f"{lo // pas}..{hi // pas}"} for n in noms]
    variables += [{"name": n, "expression": f"eval:{pas}*k{n}"} for n in noms]
    variables.append({"name": nom_max, "expression": f"eval:max({', '.join(noms)})"})
    avant = {20: 10, 25: 20, 50: 25, 100: 50}[echelle]
    return {
        "statement": statement,
        "variables": variables,
        "conditions": [f"{nom_max} > {seuil}"],
        "blanks": [],
        "correction": {
            "steps": [
                INTRO,
                f"La plus grande barre : ${{{{{nom_max}}}}}$ {unite}. Avec ${avant}$ par graduation, "
                f"l'axe s'arrêterait à ${avant * 10}$ : trop court. Avec ${echelle}$, il monte jusqu'à "
                f"${echelle * 10}$ : tout rentre.",
                FIN.format(de_unite=de(unite)),
            ]
        },
    }


def spec(description, index, valeurs, pas, nom_max, reponses, statut):
    noms = LETTRES[: len(valeurs)]
    variables = {f"k{n}": str(v // pas) for n, v in zip(noms, valeurs)}
    variables |= {n: str(v) for n, v in zip(noms, valeurs)}
    variables[nom_max] = str(max(valeurs))
    return {
        "description": description,
        "variationIndex": index,
        "variables": variables,
        "answers": [str(r) for r in reponses],
        "expected": {"status": statut},
    }


def specs(index, nom, valeurs, pas, nom_max, echelle, trop_grande, trop_petite):
    """Juste ; échelle trop grande ; échelle trop petite ; une barre au trait du dessous."""
    fausse_barre = [valeurs[0] - pas] + valeurs[1:]
    return [
        spec(f"{nom} jusqu'à {max(valeurs)} : échelle {echelle}", index, valeurs, pas, nom_max,
             [echelle, *valeurs], "correct"),
        spec(f"Erreur : échelle {trop_grande} (rentre, mais moins lisible)", index, valeurs, pas,
             nom_max, [trop_grande, *valeurs], "incorrect"),
        spec(f"Erreur : échelle {trop_petite} ({max(valeurs)} ne rentre pas)", index, valeurs, pas,
             nom_max, [trop_petite, *valeurs], "incorrect"),
        spec(f"Erreur : une barre au trait du dessous ({fausse_barre[0]})", index, valeurs, pas,
             nom_max, [echelle, *fausse_barre], "incorrect"),
    ]


def ajouter(chemin, variations, tests):
    d = json.loads(chemin.read_text())
    if len(d["variations"]) != 3:
        raise SystemExit(f"{chemin} : {len(d['variations'])} variations, 3 attendues (déjà retouché ?)")
    d["variations"] += variations
    d["testSpecs"] += tests
    chemin.write_text(json.dumps(d, ensure_ascii=False, indent="\t") + "\n")
    print(f"✓ {chemin} : {len(d['variations'])} variations, {len(d['testSpecs'])} tests")


# CM1-135 : V4 échelle 20, V5 échelle 50
ajouter(
    CM1,
    [
        variation("La bibliothèque de la ville a compté ses livres prêtés.", "Livres prêtés",
                  "Mois ; Livres", ["Janvier", "Février", "Mars", "Avril"], "livres",
                  2, 110, 200, 20, 100, "m"),
        variation("Le musée a compté ses visiteurs pendant quatre jours.", "Visiteurs du musée",
                  "Jour ; Visiteurs", ["Lundi", "Mardi", "Mercredi", "Jeudi"], "visiteurs",
                  5, 120, 500, 50, 250, "m"),
    ],
    specs(3, "Livres", [186, 142, 110, 164], 2, "m", 20, 25, 10)
    + specs(4, "Visiteurs", [345, 210, 480, 155], 5, "m", 50, 100, 25),
)

# CM2-121 : V4 échelle 100, V5 échelle 25
ajouter(
    CM2,
    [
        variation("Le parc d'attractions a compté ses entrées pendant cinq jours.", "Entrées du parc",
                  "Jour ; Entrées", ["Lundi", "Mardi", "Mercredi", "Samedi", "Dimanche"], "entrées",
                  10, 200, 1000, 100, 500, "M"),
        variation("La cantine a compté les repas servis pendant quatre jours.", "Repas servis",
                  "Jour ; Repas", ["Lundi", "Mardi", "Jeudi", "Vendredi"], "repas",
                  5, 120, 250, 25, 200, "M"),
    ],
    specs(3, "Entrées", [430, 260, 510, 870, 940], 10, "M", 100, 50, 50)[:1]
    + [spec("Erreur : échelle 50 (940 ne rentre pas)", 3, [430, 260, 510, 870, 940], 10, "M",
            [50, 430, 260, 510, 870, 940], "incorrect"),
       spec("Erreur : une barre au trait du dessous (420)", 3, [430, 260, 510, 870, 940], 10, "M",
            [100, 420, 260, 510, 870, 940], "incorrect")]
    + specs(4, "Repas", [215, 180, 235, 150], 5, "M", 25, 50, 20),
)


# Descriptions : elles citaient les anciennes échelles (relu dans /dev/modeles le 2026-11-30)
DESCRIPTIONS = {
    CM1: (
        "choisir l'échelle (2, 5 ou 10 par graduation)",
        "choisir l'échelle (2, 5, 10, 20 ou 50 par graduation, données jusqu'à 500)",
    ),
    CM2: (
        "ou tableau de voix jusqu'à 100 (échelle à choisir, 10 par graduation)",
        "ou tableau d'effectifs jusqu'à 1 000 (échelle à choisir : 10, 25 ou 100 par graduation)",
    ),
}
for chemin, (avant, apres) in DESCRIPTIONS.items():
    d = json.loads(chemin.read_text())
    if avant not in d["description"]:
        raise SystemExit(f"{chemin} : description inattendue : {d['description']}")
    d["description"] = d["description"].replace(avant, apres)
    chemin.write_text(json.dumps(d, ensure_ascii=False, indent="\t") + "\n")
    print(f"✓ {chemin} : {d['description']}")
