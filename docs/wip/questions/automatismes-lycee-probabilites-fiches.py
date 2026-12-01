"""Fiches de la phase 0 du chantier automatismes-lycee-probabilites.

Une seule source pour les deux sorties : la copie Markdown des fiches (docs/wip) et la page à cocher
(HTML publié en artefact, verdicts enregistrés dans sa base `verdicts`).

Usage : python3 docs/wip/questions/automatismes-lycee-probabilites-fiches.py [<gabarit.html> <page.html>]
(le gabarit est la page de la phase 0 des statistiques, où `__FICHES__` remplace la liste des fiches et
`__ENTETE__` les paragraphes d'introduction)
"""

import json
import sys
from pathlib import Path

GROUPES = {"PUB": "Variations de modèles publiés", "OUTIL": "À essayer d'abord", "RIEN": "Idées laissées"}

FICHES = [
    {
        "g": "PUB",
        "id": "P1",
        "titre": "Une probabilité est entre 0 et 1 : quatre façons de le vérifier",
        "reco": "4 variations de 78dcb478",
        "eux": "P01-1 : QCM « lequel peut être une probabilité ? » (un seul valide parmi quatre : 1,2 ; 3/2 ; 120 % ; −0,3…). P01-2 : six nombres (décimaux, fractions, %), « combien peuvent être une probabilité ? ». P01-3 : « donne une fraction de dénominateur d (3 à 9) qui peut être la probabilité d'un évènement ni certain ni impossible ». P01-4 : « pour quels réels a le nombre (a + b)/d est-il une probabilité ? ».",
        "nous": "78dcb478 (6-186, 2-497) : v0 fait le sens « ne peut pas », v1 à v3 les cas 0, 1 et la droite graduée. Le sens « peut », le comptage, la réponse ouverte et le paramètre manquent. P01-3 se juge par nos règles (règle « ensemble » ]0 ; 1[ + dénominateur imposé, `rulesSuffice` : toute fraction juste acceptée). P01-4 : réponse intervalle [−b ; d − b], comme les intervalles de abd1eeb7. Erreurs prévues : 120 % pris pour valide ; 0 et 1 exclus ; d/d donné (évènement certain) ; intervalle ]−b ; d − b[ (bornes exclues) ; [0 ; 1] recopié.",
        "modele": "78dcb478 Une probabilité est comprise entre 0 et 1 (4 var.)",
        "point": "2-497 (inchangé)",
        "vars": [
            "QCM « lequel peut être une probabilité ? » : un seul nombre valide parmi quatre",
            "Six nombres (décimaux, fractions, %) : combien peuvent être une probabilité ?",
            "Une fraction de dénominateur d (3 à 9) qui peut être la probabilité d'un évènement ni certain ni impossible (toute fraction juste acceptée)",
            "(a + b)/d est une probabilité : pour quelles valeurs de a ? (intervalle)",
        ],
        "reponse": "v1 : case choix ; v2 : case nombre ; v3 : case fraction jugée par règles ; v4 : case intervalle",
    },
    {
        "g": "PUB",
        "id": "P2",
        "titre": "Évènement contraire : « au moins un » et « aucun »",
        "reco": "1 variation de 247fddd1",
        "eux": "P02-2 : épreuves répétées (dé, pièce, archer, pièces défectueuses, météo), n = 3 ou 4 ; on donne P(au moins un succès), on cherche P(aucun), ou l'inverse. QCM.",
        "nous": "247fddd1 (2-498, 4-079) : v0 à v5 (pluie, jeu, dé, jetons, roulette, match), jamais « au moins un / aucun ». Le contraire suffit, sans calculer de puissance (l'indépendance est de 1re). Erreurs prévues : la probabilité donnée recopiée ; 1 − p d'une seule épreuve ; « aucun » pris pour « exactement un ».",
        "modele": "247fddd1 Évènement contraire (6 var.)",
        "point": "2-498 (inchangé)",
        "vars": ["Quatre tirs (ou lancers) : P(au moins une réussite) donnée, P(aucune réussite) cherchée, ou l'inverse (sens tiré)"],
        "reponse": "Case nombre (décimal)",
    },
    {
        "g": "PUB",
        "id": "P3",
        "titre": "Dé à quatre faces : la probabilité effacée, fractions et décimaux mêlés",
        "reco": "1 variation de 1b8ae7a8",
        "eux": "P03-1 : dé truqué à 4 faces, tableau de trois probabilités (décimaux et fractions mêlés), la quatrième par 1 − somme.",
        "nous": "1b8ae7a8 (2-499) : v0 à v2 sur un dé à six faces, en décimaux seulement. Erreurs prévues : 1 − (dernière valeur) seulement ; somme des trois donnée ; fraction et décimal additionnés terme à terme (numérateurs avec dixièmes).",
        "modele": "1b8ae7a8 Loi d'un dé truqué (3 var.)",
        "point": "2-499 (inchangé)",
        "vars": ["Dé à 4 faces : deux probabilités en fractions (quarts, cinquièmes, dixièmes), une en décimal ; la quatrième en fraction ou en décimal"],
        "reponse": "Case nombre (fraction ou décimal, toute écriture égale acceptée)",
    },
    {
        "g": "PUB",
        "id": "P4",
        "titre": "Urnes numérotées : comparer deux urnes ; réunion et intersection",
        "reco": "2 variations de 52796a6c",
        "eux": "P03-3 : urnes E et F de boules numérotées : « tel évènement (≥ 15, impair, multiple de 3, premier) est plus probable dans E que dans F » : quelle affirmation est vraie ? P04-3 : N cartes (13 à 20) numérotées de 1 à N : P(pair ou ≥ s), P(multiple de 3 et < s).",
        "nous": "52796a6c (2-500, de 2de) : v0 une urne, nombre premier ou chiffre ; v1 un effectif retrouvé. L'agent proposait abd1eeb7 pour la réunion : il est de 4e et ne calcule aucune probabilité ; le modèle de 2de vaut mieux. Erreurs prévues : effectifs comparés au lieu des probabilités (urnes de tailles différentes) ; « ou » compté deux fois (P(A) + P(B)) ; « et » pris pour « ou ».",
        "modele": "52796a6c Urne numérotée : dénombrer, retrouver un effectif (2 var.)",
        "point": "2-500 (inchangé)",
        "vars": [
            "Deux urnes de tailles différentes (numéros listés) : dans laquelle tel évènement est-il le plus probable ? (E, F, autant)",
            "N cartes numérotées de 1 à N : probabilité de « A ou B », ou de « A et B » (tiré), A = pair ou multiple de 3, B = seuil",
        ],
        "reponse": "v1 : case choix ; v2 : case fraction (toute écriture égale acceptée)",
    },
    {
        "g": "PUB",
        "id": "P5",
        "titre": "Deux dés à quatre faces : probabilité d'une somme",
        "reco": "1 variation de b28ed4fa",
        "eux": "P04-1 : deux dés à 4 faces, 16 issues : probabilité que la somme vaille s (2 à 8).",
        "nous": "b28ed4fa (4-049, renvoyé aux six listes, § 3 S2) : v2 deux dés à six faces, v7 un d4 et un d6 ; deux d4 manquent. Le modèle reste de 4e (un seul niveau par modèle) ; le lycée l'atteint par le renvoi. Erreurs prévues : 1/7 (sommes possibles comptées comme issues) ; 1/16 pour toute somme ; dénominateur 8.",
        "modele": "b28ed4fa Deux épreuves (8 var.)",
        "point": "4-049 (inchangé ; renvoyé aux six listes)",
        "vars": ["Deux dés à 4 faces : probabilité que la somme vaille s (tableau des 16 issues à dresser soi-même)"],
        "reponse": "Case fraction (toute écriture égale acceptée)",
    },
    {
        "g": "PUB",
        "id": "P6",
        "titre": "Deux urnes numérotées, l'urne choisie au hasard",
        "reco": "1 variation de 5ba712bc (1re spé)",
        "eux": "P03-2 : urnes A et B de 4 à 7 boules numérotées ; on choisit une urne au hasard puis une boule : probabilité d'un numéro pair, impair, multiple de 3 ou premier.",
        "nous": "5ba712bc (1SPE-340, renvoyé à 1_SPE, T_SPE, T_COMP, § 3 S1) : v0 à v2 donnent l'arbre ou des pourcentages ; ici l'élève compte les boules de chaque urne lui-même. Probabilités totales : 1re spé seulement (2.md l. 663). Erreurs prévues : toutes les boules mises ensemble (une seule urne) ; moyenne oubliée (somme des deux probabilités) ; 1 compté parmi les premiers.",
        "modele": "5ba712bc Formule des probabilités totales (3 var.)",
        "point": "1SPE-340 (inchangé)",
        "vars": ["Deux urnes de numéros listés, urne choisie à pile ou face : probabilité d'un numéro pair (impair, multiple de 3, premier : tiré)"],
        "reponse": "Case fraction (toute écriture égale acceptée)",
    },
    {
        "g": "PUB",
        "id": "P7",
        "titre": "Probabilités totales à l'envers ; quelle égalité est juste ?",
        "reco": "2 variations de 0bcf9fae (1re spé)",
        "eux": "P5 : arbre dont la branche Ā → C est inconnue (x), P(C) donnée : trouver x. P04-4 : P(E) en %, P_E(F) et P_Ē(F) donnés (l'un parfois par son contraire) : quelle égalité est vraie parmi P(E ∩ F), P(E ∩ F̄), P_E(F), P_Ē(F), P(F) ?",
        "nous": "0bcf9fae (1SPE-340) : v1 retrouve les premières pondérations (P(A)), jamais une branche du 2e niveau ; aucune variation ne fait choisir l'égalité juste. Erreurs prévues : x = P(C) − P(A ∩ C) sans diviser par P(Ā) ; P_E(F) pris pour P(E ∩ F) ; complément oublié.",
        "modele": "0bcf9fae Retrouver P(A) par la formule des probabilités totales (3 var.)",
        "point": "1SPE-340 (inchangé)",
        "vars": [
            "Arbre, P(A) et les branches de A données, P(C) donnée : la pondération x de Ā vers C",
            "Énoncé en pourcentages : quelle égalité est juste (quatre égalités, une seule vraie, tirée parmi P(E ∩ F), P(E ∩ F̄), P_Ē(F), P(F))",
        ],
        "reponse": "v1 : case nombre (décimal) ; v2 : case choix",
    },
    {
        "g": "PUB",
        "id": "P8",
        "titre": "Arbre à branches cachées : retrouver par le contraire",
        "reco": "1 variation de d7507e78 et 1 de 1cfc575d",
        "eux": "P05-2 : arbre dont P(A) et les branches de A sont cachées, P(Ā) et P(A ∩ C) données : P_A(C̄). P05-12 : P(A ∩ C) quand P(A) et P_A(C) ne sont donnés que par leurs contraires.",
        "nous": "d7507e78 (2-397) v1 retrouve P_A(B) depuis P(A ∩ B), P(A) affichée. 1cfc575d (2-399) v0 à v2 : arbre complet. Ici P(A) = 1 − P(Ā) d'abord, puis le contraire. Erreurs prévues : P(A ∩ C) / P(Ā) ; P_A(C) donné au lieu de P_A(C̄) ; P(Ā) × P_Ā(C̄) (mauvais chemin).",
        "modele": "d7507e78 Probabilité conditionnelle sur un arbre (2 var.) ; 1cfc575d Probabilité d'un chemin dans un arbre pondéré (3 var.)",
        "point": "2-397 et 2-399 (inchangés)",
        "vars": [
            "d7507e78 : arbre, branches de A effacées, P(Ā) et P(A ∩ C) données : P_A(C̄)",
            "1cfc575d : arbre où seules les branches Ā et A → C̄ sont écrites : P(A ∩ C)",
        ],
        "reponse": "Case nombre (décimal ou fraction, toute écriture égale acceptée)",
    },
    {
        "g": "PUB",
        "id": "P9",
        "titre": "Tableau croisé à trois lignes : marginale, intersection, conditionnelle",
        "reco": "1 variation de 4016b05c et 1 de 406224a9",
        "eux": "P05-5 : effectifs 3 tranches d'âge × sport oui / non, totaux : P(A_i), P(S ∩ A_i), P_{A_i}(S), P_{A_i}(S̄). P05-6 : même tableau, une fraction donnée (7/17) : de quelle probabilité s'agit-il ? (QCM de notations).",
        "nous": "4016b05c (2-396) : tableau 2 × 2, deux conditionnelles. 406224a9 (2-395) : « quelle probabilité ? » depuis un pourcentage dans une phrase, jamais depuis un tableau. Le bloc tableau-croise sait trois lignes et les totaux. Erreurs prévues : effectif total au dénominateur d'une conditionnelle ; ligne et colonne échangées (P_S(A) pour P_A(S)) ; P(S ∩ A) pris pour P_A(S).",
        "modele": "4016b05c Tableau croisé : probabilités conditionnelles sachant A (2 var.) ; 406224a9 Méthode : un pourcentage, quelle probabilité ? (4 var.)",
        "point": "2-396 et 2-395 (inchangés)",
        "vars": [
            "4016b05c : tableau 3 × 2 avec totaux, une probabilité tirée parmi P(A_i), P(S ∩ A_i), P_{A_i}(S), P_{A_i}(S̄)",
            "406224a9 : même tableau, une fraction donnée : P_{A_i}(S), P_S(A_i), P(S ∩ A_i) ou P(A_i) ? (QCM)",
        ],
        "reponse": "v1 : case fraction ; v2 : case choix",
    },
    {
        "g": "PUB",
        "id": "P10",
        "titre": "Compléter un tableau croisé de probabilités",
        "reco": "1 variation de 89e928a4",
        "eux": "P05-8 : tableau A / Ā × B / B̄ en probabilités (multiples de 0,05), totaux ; 3 cases et 1 total donnés, 5 cases à remplir.",
        "nous": "89e928a4 (2-386) : v0 et v1 en effectifs. Ici le total général vaut 1. Le bloc tableau-croise masque des cases ; deux ou trois cases demandées (pas cinq : une case de plus n'apprend rien). Erreurs prévues : total général pris à 100 ; ligne complétée par la colonne ; 1 − valeur au lieu du total de ligne − valeur.",
        "modele": "89e928a4 Compléter un tableau croisé par les effectifs (2 var.)",
        "point": "2-386 (inchangé)",
        "vars": ["Tableau de probabilités (multiples de 0,05), total 1 : trois cases cachées à retrouver"],
        "reponse": "Trois cases nombre",
    },
    {
        "g": "OUTIL",
        "id": "O1",
        "titre": "Diagramme de Venn de quatre effectifs",
        "reco": "1 variation de 289a085b, si le bloc figure le dessine",
        "eux": "P06-3 : deux ensembles A et B qui se coupent, quatre effectifs (A seul, A et B, B seul, ni l'un ni l'autre) : P(A ∩ B), P_A(B) ou P_B(A).",
        "nous": "Aucun bloc Venn (src/lib/ubumark/types). Le calcul est couvert (289a085b v1, 4016b05c). J'essaie le bloc figure (deux cercles, un rectangle, quatre nombres) en base locale ; s'il ne tient pas, la fiche part en outil manquant (outils-manquants.md) et sort du lot. Erreurs prévues : « A seul » pris pour l'effectif de A ; total sans « ni l'un ni l'autre » ; P(A ∩ B) donné pour P_A(B).",
        "modele": "289a085b Probabilité conditionnelle et intersection (5 var.)",
        "point": "2-390 (inchangé ; ajouté aux listes de 1re spé, techno et Tle)",
        "vars": ["Diagramme de Venn de quatre effectifs : P(A ∩ B), P_A(B) ou P_B(A) (tiré)"],
        "reponse": "Case fraction (toute écriture égale acceptée)",
    },
    {
        "g": "RIEN",
        "id": "R",
        "titre": "Déjà couvert",
        "reco": "Rien",
        "eux": "P02-1 (247fddd1 v1), P03-4 (101cd4bd v4, e73b947f v0), P04-2 (e73b947f v0, 5d0dc0e5 v1), P05-1 (5ba712bc v0 à v2), P05-3 (69a05f98 v0 à v3), P05-4 (1cfc575d v0 à v2), P05-7 (6ddd7dfc v0, v1), P06-1 (406224a9 v0 à v2, 31096bae v0, v1), P06-2 (289a085b v0 à v3).",
        "nous": "Rien à ajouter : les cas tirés chez eux sont dans nos variations, sous une forme égale ou meilleure.",
        "modele": "—",
        "point": "—",
        "vars": [],
        "reponse": "—",
    },
]

ENTETE_HTML = """<p class="lead">Phase 0 du chantier <code>automatismes-lycee-probabilites</code>. Structure tranchée : <b>1SPE-340</b> (probabilités totales) ajouté aux listes de 1re spé, Tle spé et Tle complémentaires ; <b>4-049</b> (deux épreuves) aux six listes ; <b>2-390, 2-383</b> (P_A(B), tableau croisé) aux listes de 1re spé, 1re techno, Tle spé et Tle complémentaires. Aucun point ⚙, aucun modèle neuf, rien hors programme.</p>
    <p class="lead">Si tout est oui : <b>18 variations</b> ajoutées à 13 modèles publiés (dont celle du diagramme de Venn, si le bloc figure le dessine). Chaque variation a ses tests, ses trois erreurs prévues et un coup de pouce.</p>
    <p class="lead">Pour chaque fiche : <b>Oui</b> (je l'écris comme décrit), <b>Non</b> (on laisse), ou <b>Autrement</b> (dis-moi quoi dans la note). Question d'accès : <b>personne ne gagne d'accès</b>. Les listes d'automatismes sont du contenu du BO, déjà lisibles par tous ; les migrations ajoutent des renvois et des variations.</p>"""

TETE_MD = """# Automatismes du lycée, probabilités : les fiches (phase 0)

> Copie des fiches de la page à cocher (lien dans le [journal](automatismes-lycee-probabilites-progress.md) § 4),
> générée par `questions/automatismes-lycee-probabilites-fiches.py`. Relevé :
> [automatismes-lycee-probabilites-releve.md](automatismes-lycee-probabilites-releve.md).
> Structure tranchée (§ 3) : renvois 1SPE-340 (1_SPE, T_SPE, T_COMP), 4-049 (six listes), 2-390 et 2-383 (1_SPE,
> 1_TECHNO, T_SPE, T_COMP) ; aucun point ⚙, aucun modèle neuf.

Chaque variation : ses `testSpecs`, trois erreurs prévues par case (écriture ordinaire) et un coup de pouce.
"""


def markdown() -> str:
    out = [TETE_MD]
    groupe = ""
    for f in FICHES:
        if f["g"] != groupe:
            groupe = f["g"]
            out.append(f"\n## {GROUPES[groupe]}\n")
        out.append(f"\n### {f['id']} — {f['titre']}\n")
        out.append(f"\n- Proposé : {f['reco']}.")
        out.append(f"\n- Modèle : {f['modele']} · point : {f['point']}.")
        out.append(f"\n- Chez eux : {f['eux']}")
        out.append(f"\n- Chez nous : {f['nous']}")
        if f["vars"]:
            out.append("\n- Variations :")
            for i, v in enumerate(f["vars"], 1):
                out.append(f"\n  {i}. {v}")
        out.append(f"\n- Réponse : {f['reponse']}.\n")
    return "".join(out)


def main() -> None:
    racine = Path(__file__).resolve().parent
    (racine.parent / "automatismes-lycee-probabilites-fiches.md").write_text(markdown())
    if len(sys.argv) > 2:
        gabarit = Path(sys.argv[1]).read_text()
        donnees = json.dumps(FICHES, ensure_ascii=False).replace("<", "\\u003c")
        page = gabarit.replace("__FICHES__", donnees).replace("__ENTETE__", ENTETE_HTML)
        Path(sys.argv[2]).write_text(page)


main()
