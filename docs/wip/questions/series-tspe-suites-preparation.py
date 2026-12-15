"""Ajoute au fichier du chapitre 1 de Tle spé ses 5 séries de Préparation (outil n° 121).

Composition validée par David le 2026-12-12 ; ids lus en prod (modèles de 1re spé publiés).
Relance sans effet : les séries déjà présentes (même titre) ne sont pas ajoutées deux fois.
"""

import json
import pathlib

FICHIER = pathlib.Path(__file__).resolve().parents[3] / "scripts/series/chapitres/T_SPE-suites.json"

M = {
    "a6932b68-3701-49e3-8e92-838051e48110": "Cours : notations uₙ₊₁, uₙ + 1, (uₙ)",
    "158ecaa4-7fa7-4313-a6be-bf60fc538ab6": "Exprimer le terme suivant",
    "7703e625-8a3e-48bd-b4d3-245201766457": "Calculer un terme",
    "1239554b-d442-4be6-8867-d9dc38311999": "Calculer un terme",
    "9e029e35-4f9a-4f0d-99a3-9c64839a749f": "Méthode : calculer un terme éloigné d'une suite",
    "2b9ee139-76cc-41c5-a696-bce1d08aa07e": "Cours : définition d'une suite croissante, décroissante",
    "9371f836-a871-4e6a-9c6e-aecb38696229": "Méthode : étudier le sens de variation (étapes)",
    "1bbfa5f2-1c32-4a81-92cf-b9e7c5996977": "Calculer la différence de deux termes consécutifs",
    "ecba8a9e-bedb-478d-a324-a4f3fbdb3967": "Sens de variation à partir du signe de u(n+1) − u(n)",
    "cdb5a1cf-f8df-4ab1-9305-4d1b5b790711": "Sens de variation par le quotient u(n+1)/u(n)",
    "97ef3367-7ad6-4955-8e6e-979722e34c89": "Sens de variation d'une suite par la fonction associée",
    "20ecab00-054c-4b8a-a68e-55755edafc03": "Cours : définition d'une suite géométrique",
    "cea65372-59a4-48b7-adeb-ffd56d6cf8d1": "Reconnaître une suite géométrique à partir de sa relation de récurrence",
    "5394f049-d2f5-4b46-a7e9-6e0c964c77f6": "Cours : formule du terme général d'une suite géométrique",
    "e67b1cbd-3a00-4379-bb4c-5a39ddff360f": "Terme général d'une suite géométrique",
    "2938b16b-952e-4700-95eb-628bf1260c64": "Sens de variation d'une suite géométrique, quelle que soit sa raison",
    "53facec2-c6a6-4d77-8880-74ca4d3d43df": "Cours : formule de 1 + q + ⋯ + qⁿ",
    "b72fae4a-f8c1-4758-a4d7-9a7523cda877": "Somme de termes consécutifs d'une suite géométrique",
    "ba77e306-c810-4150-98a8-c9649423c4cc": "Cours : tend vers +∞, converge vers ℓ",
    "958f5f05-e87d-443c-a976-da2072563c34": "Cours : vrai ou faux sur la limite d'une suite",
    "849aabbc-4576-4644-a5c6-5b840b4dbbb9": "Conjecturer la limite d'une suite",
    "494426b8-f625-45d4-bac6-972a78a3e758": "Conjecturer la limite d'une suite d'après des valeurs",
    "146a7c79-ad5c-443c-85a1-c8d0014c2ad8": "Comportement d'une suite sur l'escalier",
    "0b686e01-725c-448d-9e10-b295cf9b4128": "Seuil d'une suite géométrique avec un tableau de valeurs",
    "19961e67-88c4-43bf-a76b-6a2af61dedf3": "Valeur renvoyée par une fonction Python de seuil",
    "44196bc2-c1f7-4c66-8727-fb31d3a61dc4": "Écrire un algorithme de seuil en Python",
}

SERIES = [
    ("Notations et calcul de termes", ["a6932b68", "158ecaa4", "7703e625", "1239554b", "9e029e35"]),
    ("Sens de variation", ["2b9ee139", "9371f836", "1bbfa5f2", "ecba8a9e", "cdb5a1cf", "97ef3367"]),
    ("Suites géométriques", ["20ecab00", "cea65372", "5394f049", "e67b1cbd", "2938b16b", "53facec2", "b72fae4a"]),
    ("Notion de limite", ["ba77e306", "958f5f05", "849aabbc", "494426b8", "146a7c79"]),
    ("Seuil", ["0b686e01", "19961e67", "44196bc2"]),
]


def id_complet(court: str) -> str:
    (trouve,) = [i for i in M if i.startswith(court)]
    return trouve


def main() -> None:
    chapitre = json.loads(FICHIER.read_text(encoding="utf-8"))
    chapitre["niveauxPreparation"] = ["1_SPE"]
    titres = {s["title"] for s in chapitre["series"]}
    for nom, courts in SERIES:
        titre = f"Term Spé · Préparation · {nom}"
        if titre in titres:
            continue
        items = [
            {"modele": M[id_complet(c)], "templateId": id_complet(c), "quantity": 1, "delay": 0}
            for c in courts
        ]
        chapitre["series"].append({"title": titre, "section": "Préparation", "items": items})
    # niveauxPreparation juste après niveauxAcceptes
    ordre = ["modeleDeChapitre", "grade", "niveauxAcceptes", "niveauxPreparation", "base", "series"]
    chapitre = {k: chapitre[k] for k in ordre if k in chapitre}
    FICHIER.write_text(json.dumps(chapitre, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
