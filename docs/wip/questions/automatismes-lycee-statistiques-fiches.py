"""Fiches de la phase 0 du chantier automatismes-lycee-statistiques.

Une seule source pour les deux sorties : la copie Markdown des fiches (docs/wip) et la page à cocher
(HTML publié en artefact, verdicts enregistrés dans sa base `verdicts`).

Usage : python3 docs/wip/questions/automatismes-lycee-statistiques-fiches.py [<gabarit.html> <page.html>]
(le gabarit est celui de la phase 0 de la géométrie, où `__FICHES__` remplace la liste des fiches et
`__ENTETE__` les paragraphes d'introduction)
"""

import json
import sys
from pathlib import Path

GROUPES = {"NEUF": "Modèles neufs", "PUB": "Variations de modèles publiés", "RIEN": "Idées laissées"}

FICHES = [
    {
        "g": "NEUF",
        "id": "N1",
        "titre": "Deux séries brutes : même moyenne ? même médiane ?",
        "reco": "Nouveau modèle de 4e, 3 variations",
        "eux": "S02-6 : deux séries de 3 valeurs (4 ; 8 ; 12 et 6 ; 8 ; 10). Quatre cas : mêmes moyenne et médiane, même médiane seulement, même moyenne seulement, aucune des deux. QCM de 4 phrases.",
        "nous": "Aucun modèle ne fait calculer les deux indicateurs sur des valeurs brutes pour comparer (893eb3cd et 6b2b7055 donnent les indicateurs tout faits). ⚠️ Je t'avais dit « modèle de 2de » : aucun point de 2de ne le porte ; 4-040 (médiane d'une série de petit effectif, dans les six listes du lycée) le porte, d'où un modèle de 4e. Erreurs prévues : médiane prise sans trier ; « même médiane, donc même moyenne » ; moyenne de la série confondue avec la valeur du milieu.",
        "modele": "Nouveau : « Deux séries : même moyenne, même médiane ? », rangé avec la médiane (nœud de b2908d52)",
        "point": "4-040 (dans les six listes du lycée)",
        "vars": [
            "Deux séries de 3 valeurs non triées : QCM des quatre phrases (le cas est tiré)",
            "Deux séries de 5 valeurs : « Ont-elles la même moyenne ? », « la même médiane ? » (deux choix oui / non)",
            "Une série de 5 valeurs et sa moyenne, une seconde dont il manque une valeur : la valeur qui donne la même moyenne, puis la médiane est-elle la même ?",
        ],
        "reponse": "v1 : case choix ; v2 : deux cases choix ; v3 : case nombre puis case choix",
    },
    {
        "g": "NEUF",
        "id": "N2",
        "titre": "Taux d'évolution lu sur un graphique",
        "reco": "Nouveau modèle de 2de, 3 variations",
        "eux": "S01-11 : courbe des taux d'évolution annuels d'une grandeur (de −2 % à +4 %, pas de 0,5) sur 9 années ; un point marqué : « En [année], la grandeur augmente / diminue de … % par rapport à l'année précédente ».",
        "nous": "Aucun modèle ne lit un taux sur un graphique : 927b676b, 1c86d122 et 6f3c6c5f lisent des valeurs. Le piège qui compte : un taux positif qui baisse veut dire que la grandeur augmente encore. Erreurs prévues : « diminue » quand le taux baisse mais reste positif ; signe gardé dans « diminue de −1,5 % » ; année précédente lue.",
        "modele": "Nouveau : « Lire un taux d'évolution sur un graphique », rangé avec les taux d'évolution (nœud de 2-367)",
        "point": "2-367 (variation relative, dans les six listes)",
        "vars": [
            "Une année marquée : la grandeur augmente ou diminue (choix), et de combien de % (nombre positif)",
            "« En quelle année la baisse a-t-elle été la plus forte ? » (le taux le plus bas, négatif)",
            "« Entre 2019 et 2021, la grandeur a-t-elle diminué ? » avec des taux positifs qui baissent : non, elle augmente moins vite (choix)",
        ],
        "reponse": "Case choix « augmente / diminue » et case nombre ; année en case nombre",
    },
    {
        "g": "NEUF",
        "id": "N3",
        "titre": "Histogramme à classes de largeurs différentes",
        "reco": "Nouveau modèle de 2de, hors programme, 2 variations",
        "eux": "S01-6 : histogramme des âges, 5 ou 6 classes de 10 à 30 ans de large, hauteurs en carreaux ; « un carreau = 10 (20, 25, 50) habitants » : effectifs par l'aire.",
        "nous": "7ca1d2da (2-372) : classes de même largeur, hauteur = effectif. Le BO de 2de dit « classes de même amplitude » (2.md, l. 587) : hors programme, pour les meilleurs (décision du 2026-12-01). Le bloc histogramme sait déjà les largeurs différentes (aire proportionnelle). Erreurs prévues : hauteur lue comme effectif ; largeur oubliée ; carreau compté pour 1 habitant.",
        "modele": "Nouveau : « Histogramme à classes inégales », sans point, rangé avec l'histogramme (nœud de 7ca1d2da)",
        "point": "aucun (hors programme)",
        "vars": [
            "Effectif d'une classe large (aire en carreaux × valeur d'un carreau)",
            "Nombre d'habitants de s ans ou plus (plusieurs classes additionnées)",
        ],
        "reponse": "Case nombre",
    },
    {
        "g": "PUB",
        "id": "P1",
        "titre": "Choisir le diagramme circulaire qui va avec les données",
        "reco": "1 variation de 9852d62c, si le diagramme tient dans un choix",
        "eux": "S01-1 : « sur 120 personnes, 30 font A, 60 font B, les autres C » : choisir parmi 4 diagrammes circulaires dessinés.",
        "nous": "9852d62c (5-113) : v0 et v1 calculent l'angle d'un secteur. Le choix accepte horloge, collection, monnaie, cubes ; un ```circulaire dans un choix n'a jamais été essayé : je l'essaie en base locale. S'il ne tient pas, la fiche part en outil manquant. Erreurs prévues (distracteurs) : secteurs échangés ; quart pris pour un tiers ; « les autres » oubliés.",
        "modele": "9852d62c Angle d'un secteur d'un diagramme circulaire (2 var.)",
        "point": "5-113 (inchangé)",
        "vars": ["Trois groupes (fractions simples : moitié, quart, tiers, sixième) : choisir parmi 4 diagrammes sans étiquettes"],
        "reponse": "Case choix (4 diagrammes)",
    },
    {
        "g": "PUB",
        "id": "P2",
        "titre": "Diagramme circulaire : cumul de secteurs ; quart et trois quarts",
        "reco": "2 variations de 86e43598",
        "eux": "S01-2 : 1 000 joueurs en 6 tranches d'âge (étiquettes en effectifs) : pourcentage de « 24 ans et moins », « moins de 25 ans », « plus de 35 ans »… S04-10 : disque sans étiquettes, un secteur d'un quart ou de trois quarts (angle droit visible) sur N élèves (40 à 200) : combien d'élèves ?",
        "nous": "86e43598 (5-138) : v0 et v1 lisent un seul secteur, en pourcentages affichés. Erreurs prévues : borne incluse ou exclue à tort (« moins de 25 ans » avec la tranche 25-35) ; effectif donné au lieu du pourcentage ; complémentaire.",
        "modele": "86e43598 Interpréter un diagramme circulaire (2 var.)",
        "point": "5-138 (inchangé)",
        "vars": [
            "5 ou 6 tranches d'âge, effectifs affichés (total 1 000) : pourcentage d'un cumul « … et moins », « moins de … », « plus de … »",
            "Disque sans étiquettes, un secteur d'un quart ou de trois quarts : effectif de ce secteur, ou des autres",
        ],
        "reponse": "Case nombre (% dans l'énoncé)",
    },
    {
        "g": "PUB",
        "id": "P3",
        "titre": "Diagramme en barres : au plus, au moins ; proportions et pourcentages",
        "reco": "3 variations de 98db0948",
        "eux": "S01-3 : exercices faits (3 à 10), total 20 à 40 : combien ont fait au plus / au moins s exercices ? S04-7 : la même chose en proportion, fraction. S04-2, S04-3 : notes, n = 10, 20 ou 25 : pourcentage d'une note, puis de ceux qui ont la moyenne.",
        "nous": "98db0948 (5-137) : v0 à v2 lisent une barre, une différence, le total ; ni cumul ni pourcentage. Erreurs prévues : barre de s oubliée (strict au lieu de large) ; sens inversé ; effectif donné au lieu de la proportion ; pourcentage sur le nombre de barres.",
        "modele": "98db0948 Interpréter un diagramme en barres (3 var.)",
        "point": "5-137 (inchangé)",
        "vars": [
            "8 barres (3 à 10 exercices) : nombre d'élèves qui en ont fait au plus s, ou au moins s (sens tiré)",
            "Même diagramme : proportion de ceux qui en ont fait au plus / au moins s, en fraction",
            "Notes sur 10, effectif total qui divise 100 : pourcentage de ceux qui ont au moins 5",
        ],
        "reponse": "Case nombre ; v2 fraction (toute écriture égale acceptée)",
    },
    {
        "g": "PUB",
        "id": "P4",
        "titre": "Quartile d'une liste de valeurs",
        "reco": "1 variation de acaa7317",
        "eux": "S02-2 : 5 à 10 valeurs (2 à 30), non triées : Q1 ou Q3.",
        "nous": "acaa7317 (3-029) : v0 à v2 partent d'un tableau ou de barres, jamais d'une liste. Erreurs prévues : liste non triée ; rang de la médiane ; moyenne des deux voisins (convention d'ailleurs).",
        "modele": "acaa7317 Quartiles d'une série à effectifs (3 var.)",
        "point": "3-029 (inchangé)",
        "vars": ["Liste de 7 à 10 valeurs non triées : Q1 ou Q3 (tiré)"],
        "reponse": "Case nombre",
    },
    {
        "g": "PUB",
        "id": "P5",
        "titre": "Moyenne : valeur à ajouter ; effet d'un remplacement",
        "reco": "2 variations de a4de4154",
        "eux": "S02-3 : 4 ou 5 valeurs, moyenne visée = actuelle ± 1 : valeur à ajouter. S02-10 : deux valeurs remplacées : la moyenne augmente-t-elle ?",
        "nous": "a4de4154 (2-371, ajouté aux six listes) : la valeur ajoutée est donnée, on cherche la nouvelle moyenne ; v2 « sans calcul » pour l'ajout seulement. Erreurs prévues : moyenne visée donnée ; cible × n au lieu de cible × (n + 1) ; somme des écarts mal signée.",
        "modele": "a4de4154 Moyenne après l'ajout ou le retrait d'une valeur (3 var.)",
        "point": "2-371 (inchangé ; ajouté aux six listes)",
        "vars": [
            "Série de 4 ou 5 valeurs : la valeur à ajouter pour que la moyenne soit M",
            "Série de 5 valeurs, deux remplacées par deux autres : la moyenne augmente, ne change pas ou diminue",
        ],
        "reponse": "v1 : case nombre ; v2 : case choix",
    },
    {
        "g": "PUB",
        "id": "P6",
        "titre": "Médiane : valeur à ajouter ; effet d'un remplacement",
        "reco": "2 variations de 3c411c3b",
        "eux": "S02-9 : 4 notes, médiane voulue M : une note à ajouter (toute note de 0 à M qui convient est juste). S02-10 : deux valeurs remplacées : la médiane augmente-t-elle ?",
        "nous": "3c411c3b (2-479, ajouté aux six listes) : on cherche la nouvelle médiane, jamais la valeur à ajouter. La réponse en intervalle se fait déjà (règle range de b2908d52). Erreurs prévues : M donné comme note ; médiane sans trier ; « la médiane bouge » quand les valeurs changées restent du même côté.",
        "modele": "3c411c3b Médiane après l'ajout ou le retrait d'une valeur (3 var.)",
        "point": "2-479 (inchangé ; ajouté aux six listes)",
        "vars": [
            "4 notes : une note à ajouter pour que la médiane soit M (toute note qui convient)",
            "Série de 5 valeurs, deux remplacées : la médiane augmente, ne change pas ou diminue",
        ],
        "reponse": "v1 : case nombre (intervalle accepté) ; v2 : case choix",
    },
    {
        "g": "PUB",
        "id": "P7",
        "titre": "Note manquante pour une moyenne visée",
        "reco": "1 variation de c2497d96",
        "eux": "S02-4 : 3 ou 4 notes de coefficient 1 et une note x de coefficient 2 ou 3, moyenne visée de 10 à 16 : x (« impossible » si x > 20).",
        "nous": "c2497d96 (4-039) : v3 calcule une moyenne à coefficients, jamais une note manquante. Le cas « impossible » n'est pas repris (tirages où x ≤ 20 seulement). Erreurs prévues : coefficient oublié dans la somme ; division par le nombre de notes ; moyenne visée × nombre de notes.",
        "modele": "c2497d96 Moyenne pondérée (5 var.)",
        "point": "4-039 (inchangé)",
        "vars": ["3 notes de coefficient 1, une note x de coefficient 2 ou 3 : x pour une moyenne M"],
        "reponse": "Case nombre",
    },
    {
        "g": "PUB",
        "id": "P8",
        "titre": "Deux séries brutes : même moyenne, laquelle est la plus dispersée ?",
        "reco": "1 variation de 893eb3cd",
        "eux": "S02-7 : séries E et F de 4 valeurs, moyennes égales : comparer moyennes et écarts types.",
        "nous": "893eb3cd (2-382) : v0 et v1 donnent moyennes et écarts types dans un tableau. Ici on les tire de deux séries courtes dont la dispersion se voit (ou se calcule : variances entières). Erreurs prévues : « même moyenne donc même écart type » ; série aux plus grandes valeurs prise pour la plus dispersée.",
        "modele": "893eb3cd Comparer deux séries : moyenne et écart type (2 var.)",
        "point": "2-382 (inchangé)",
        "vars": ["Deux séries de 4 valeurs, même moyenne : laquelle a le plus grand écart type ?"],
        "reponse": "Case choix",
    },
    {
        "g": "PUB",
        "id": "P9",
        "titre": "Boîte à moustaches : écart interquartile ; part entre deux repères",
        "reco": "2 variations de 1bd7378d",
        "eux": "S03-1 : boîte (multiples de 5) : Q3 − Q1. S03-2 : deux repères parmi min, Q1, médiane, Q3, max : environ quel pourcentage des valeurs entre les deux (25, 50, 75, 100 %) ?",
        "nous": "1bd7378d (3-062) : v1 lit Q1 et Q3, v2 l'étendue, jamais Q3 − Q1 ni une part entre deux repères. Erreurs prévues : étendue donnée ; Q3 seul ; 50 % entre Q1 et la médiane.",
        "modele": "1bd7378d Lire une boîte à moustaches (5 var.)",
        "point": "3-062 (inchangé)",
        "vars": [
            "Écart interquartile Q3 − Q1",
            "Deux repères tirés : environ quel pourcentage des valeurs entre les deux",
        ],
        "reponse": "Case nombre (% dans l'énoncé pour v2)",
    },
    {
        "g": "PUB",
        "id": "P10",
        "titre": "Deux boîtes : quelle phrase est juste (minimums, maximums, 75 %) ?",
        "reco": "1 variation de b73677c8",
        "eux": "S03-4 : deux boîtes sur un même axe ; une seule phrase vraie parmi : environ 75 % de la série 2 sous la médiane de la série 1 ; au moins une valeur de la série 2 plus petite que toutes celles de la série 1 (minimums) ; idem par les maximums…",
        "nous": "b73677c8 (2-484) : v0 à v3 comparent médianes, étendues, écarts interquartiles, et « au moins quel pourcentage ». Les phrases sur minimums et maximums manquent. Erreurs prévues (distracteurs) : Q1 lu pour la médiane ; « 75 % » au lieu de « 25 % » ; minimums comparés à l'envers.",
        "modele": "b73677c8 Comparer deux séries sur leurs boîtes à moustaches (4 var.)",
        "point": "2-484 (inchangé)",
        "vars": ["Deux boîtes : quelle phrase est juste (quatre phrases, une seule vraie, tirée)"],
        "reponse": "Case choix",
    },
    {
        "g": "PUB",
        "id": "P11",
        "titre": "Quartile lu sur des barres de fréquences cumulées",
        "reco": "1 variation de 7a56029d",
        "eux": "S04-6 : valeurs entières de 0 à 8, diagramme en barres des fréquences cumulées croissantes (en %) : Q3.",
        "nous": "7a56029d (2-480) : polygone par classes. Valeurs discrètes en barres : faisable avec ```barres en pourcentages. 2-480 reste hors des listes du lycée (décision du 2026-12-01) : la variation sert en 2de. Erreurs prévues : valeur dont la barre atteint 75 % ratée de un ; Q1 donné ; fréquence lue au lieu de la valeur.",
        "modele": "7a56029d Lire un polygone des fréquences cumulées (4 var.)",
        "point": "2-480 (inchangé)",
        "vars": ["Barres des fréquences cumulées croissantes (valeurs 0 à 8) : Q1, médiane ou Q3 (tiré)"],
        "reponse": "Case nombre",
    },
    {
        "g": "PUB",
        "id": "P12",
        "titre": "Amplitude thermique sur une courbe",
        "reco": "1 variation de 6f3c6c5f",
        "eux": "S04-8 : températures de 0 h à 20 h (11 points reliés), minimum de −4 à 8 °C, amplitude de 8 à 16 : max − min.",
        "nous": "6f3c6c5f (5-096) : v0 lit une hauteur d'eau, jamais un écart, jamais un négatif. ```courbe sait les ordonnées négatives. Erreurs prévues : max + min (signe du minimum perdu) ; maximum seul ; heures lues au lieu des températures.",
        "modele": "6f3c6c5f Lire un graphique cartésien (2 var.)",
        "point": "5-096 (inchangé)",
        "vars": ["Courbe des températures d'une journée, minimum parfois négatif : amplitude thermique en °C"],
        "reponse": "Case nombre",
    },
    {
        "g": "RIEN",
        "id": "R",
        "titre": "Déjà couvert, hors des listes, ou en attente d'un outil",
        "reco": "Rien",
        "eux": "Couverts : S01-4 (9852d62c v1, 593cb70b v2), S01-8 (1bd7378d v0 à v3), S02-1 (b2908d52), S02-5 (90e2e7d8), S02-8 (c2497d96 v2), S02-11 (c2497d96 v0), S02-12 (96992ea8 ; n pair vérifié à l'écriture), S03-3 (1bd7378d v0), S04-1 (98db0948 v2), S04-4 (96992ea8 v1), S04-5 (c2497d96 v1), S04-9 (21ebfb57 v3, v4).",
        "nous": "S01-5 (choisir une représentation : ccb8407b, 5-079) et le cas « étendue » de S02-10 (4604b429, 4-041) : leurs points restent hors des listes du lycée (décision du 2026-12-01), la variation ne servirait qu'au collège. S01-10 (barres empilées) et S01-12 (second axe vertical) : outils n° 114 et 115.",
        "modele": "—",
        "point": "—",
        "vars": [],
        "reponse": "—",
    },
]

ENTETE_HTML = """<p class="lead">Phase 0 du chantier <code>automatismes-lycee-statistiques</code>. Structure tranchée : <b>2-371, 2-479</b> (effet de l'ajout ou du retrait d'une valeur sur la moyenne, sur la médiane) ajoutés aux six listes ; aucun point ⚙ ; l'histogramme à classes inégales en modèle hors programme ; barres empilées et second axe en outils.</p>
    <p class="lead">Si tout est oui : <b>3 modèles neufs</b> (8 variations) et <b>18 variations</b> ajoutées à 12 modèles publiés. Chaque variation a ses tests, ses trois erreurs prévues et un coup de pouce. ⚠️ N1 : je l'avais annoncé en 2de, il sera de 4e (seul 4-040 le porte).</p>
    <p class="lead">Pour chaque fiche : <b>Oui</b> (je l'écris comme décrit), <b>Non</b> (on laisse), ou <b>Autrement</b> (dis-moi quoi dans la note). Question d'accès : <b>personne ne gagne d'accès</b>. Les listes d'automatismes sont du contenu du BO, déjà lisibles par tous ; les migrations ajoutent des renvois, rangent des modèles et ajoutent des variations.</p>"""

TETE_MD = """# Automatismes du lycée, statistiques : les fiches (phase 0)

> Copie des fiches de la page à cocher (lien dans le [journal](automatismes-lycee-statistiques-progress.md) § 4),
> générée par `questions/automatismes-lycee-statistiques-fiches.py`. Relevé :
> [automatismes-lycee-statistiques-releve.md](automatismes-lycee-statistiques-releve.md).
> Structure tranchée (§ 3) : renvois 2-371, 2-479 aux six listes, aucun point ⚙, histogramme à classes inégales
> hors programme, outils n° 114 et 115.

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
    (racine.parent / "automatismes-lycee-statistiques-fiches.md").write_text(markdown())
    if len(sys.argv) > 2:
        gabarit = Path(sys.argv[1]).read_text()
        donnees = json.dumps(FICHES, ensure_ascii=False).replace("<", "\\u003c")
        page = gabarit.replace("__FICHES__", donnees).replace("__ENTETE__", ENTETE_HTML)
        Path(sys.argv[2]).write_text(page)


main()
