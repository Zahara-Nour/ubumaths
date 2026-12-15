# Découpage et composition des séries de « Mesurer la chance : données et probabilités » (6e)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation ; dans les notes, les variations sont numérotées depuis 1, comme dans l'appli.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-15) : « Statistiques › Représenter des données » (d5f49f81) porte 6-182 ; sa sous-notion
# « tableaux » (5b23f7ba) porte 6-183, 6-184, 6-185. « Probabilités › Expériences aléatoires » (ef42f135) :
# 6-186 sur « probabilité simple » (a96ca5c4), 6-187 sur « équiprobabilité » (52f15108), 6-188 sur
# « fréquences » (fee494e2).
# Automatisme du BO (sans point) : lire un tableau, un diagramme en barres, un diagramme circulaire ou une courbe
# « dans des cas adaptés à une lecture immédiate » : groupe 1, modèles publiés CM2 + 6e.
# Ni démonstration, ni algorithme, ni approfondissement au BO de 6e pour ces deux rubriques.
# Les neufs évaluables (cartes exclues) entrent chacun une fois dans le bilan de leur partie.
P1, P2 = 'Organiser et lire des données', 'Probabilités'
DONNEES, TABLEAUX = 'Représenter des données', 'tableaux'
EXP, SIMPLE, EQUI, FREQ = 'Expériences aléatoires', 'probabilité simple', 'équiprobabilité', 'fréquences'
S = [
 # ── Partie 1 : Organiser et lire des données ───────────────────────────────────────────
 dict(p=P1, g='Lire un tableau, un diagramme ou une courbe', r=DONNEES, t='Cours', m=[], ecrire=[
  "C1. Carte « Lire un tableau, un diagramme, une courbe » : d'abord le titre, les en-têtes ou les axes et leurs unités ; trouver le pas de la graduation (deux graduations voisines) ; diagramme en barres : la hauteur de la barre se lit sur l'axe vertical ; diagramme circulaire : le disque entier = le total, un demi-disque = la moitié, un quart = 25 % ; courbe : partir de l'axe horizontal, monter jusqu'à la courbe, lire sur l'axe vertical — automatisme",
  "C2. Vrai ou faux, 4 var. : « dans un diagramme circulaire, le disque entier représente tous les élèves interrogés » (vrai) ; « sur un axe gradué de 0 à 1 000 avec 10 intervalles, une graduation vaut 10 » (faux) ; « un quart de disque représente 25 % du total » (vrai) ; « la hauteur d'une barre se lit sur l'axe horizontal » (faux) ×2 — automatisme"],
  note="1 carte + 2 questions : aucun Cours n'existe ; la lecture est un automatisme du BO de 6e."),
 dict(p=P1, g='Lire un tableau, un diagramme ou une courbe', r=DONNEES, t='Méthodes', m=[], ecrire=[
  "M1. « Trouver le pas d'une graduation » choix simple, 2 var. (diagramme en barres, courbe ; deux graduations étiquetées et n intervalles entre elles, tirés) : écart entre deux nombres écrits ÷ nombre d'intervalles (pièges : ÷ nombre de traits ; 1 par trait ; le premier nombre écrit) ×2 — automatisme"],
  note="2 questions : la seule démarche de la lecture, c'est la graduation (lue sans calculer la valeur)."),
 dict(p=P1, g='Lire un tableau, un diagramme ou une courbe', r=DONNEES, t='Applications', m=[('c382e240', 2, [0, 3]), ('04cccd58', 1), ('9d601156', 2, [0, 1, 2]), ('d8a1484c', 2, [0, 1, 4]), ('4e196673', 2)], ecrire=[],
  note="9 questions, une lecture immédiate chacune : tableau (c382e240 v1 grands nombres, v4 double entrée) ; emploi du temps (04cccd58) ; diagramme en barres (9d601156 v1 à v3, axes de 100, 500, 200) ; diagramme circulaire (d8a1484c v1, v2, v5) ; courbe (4e196673, ses 4 var.). Modèles CM2-6e : déjà au niveau 6. Écartées : 9d601156 v4 et v5 (encadrer, comparer), d8a1484c v3, v4 (doublent v1)."),
 dict(p=P1, g='Mener une enquête', r=DONNEES, t='Cours', m=[], ecrire=[
  "C3. Carte « Les étapes d'une enquête » : poser une question précise ; choisir qui interroger (assez de personnes, pas seulement ses amis) ; recueillir les réponses ou faire les mesures ; les ranger dans un tableau ; les représenter (diagramme, courbe) ; conclure en répondant à la question — 6-182",
  "C4. Vrai ou faux, 4 var. : « pour connaître l'avis des élèves du collège, il suffit d'interroger ses amis » (faux) ; « on range les réponses dans un tableau avant de les représenter » (vrai) ; « « Aimes-tu le sport ? » permet de savoir combien d'heures de sport font les élèves » (faux) ; « une enquête se termine par une conclusion qui répond à la question posée » (vrai) ×2 — 6-182"],
  note="1 carte + 2 questions : 6-182 n'a aucun modèle."),
 dict(p=P1, g='Mener une enquête', r=DONNEES, t='Méthodes', m=[], ecrire=[
  "M2. « Ranger les étapes d'une enquête » : 5 étapes à ranger (poser la question ; choisir qui interroger ; recueillir les réponses ; les ranger dans un tableau ; conclure), sujet tiré (sport préféré, temps d'écran, trajet du matin) ×1 — 6-182",
  "M3. « Quelle question poser ? » choix simple, 3 var. (but de l'enquête tiré : heures de sommeil, moyen de transport, nombre de livres lus) : la question précise, à réponse comptable (pièges : question vague « Dors-tu bien ? » ; question qui donne la réponse ; question sur un autre sujet) ×1 — 6-182",
  "M4. « Qui interroger ? » choix simple, 2 var. (avis des élèves du collège ; temps de trajet des élèves de 6e) : des élèves de toutes les classes concernées, assez nombreux (pièges : ses trois meilleurs amis ; les professeurs ; une seule classe d'un autre niveau) ×1 — 6-182"],
  note="3 questions : planifier l'enquête, sans la faire."),
 dict(p=P1, g='Construire un tableau', r=TABLEAUX, t='Cours', m=[], ecrire=[
  "C5. Carte « Présenter des données dans un tableau » : une ligne (ou une colonne) par catégorie ; l'effectif = le nombre de fois où la catégorie apparaît ; une case Total = le nombre de données ; l'unité des mesures dans l'en-tête (mm, °C) ; compter en barrant chaque donnée pour ne pas l'oublier ni la compter deux fois — 6-183, 6-184",
  "C6. Vrai ou faux, 4 var. : « le total des effectifs est égal au nombre de personnes interrogées » (vrai) ; « on peut écrire l'unité une seule fois, dans l'en-tête » (vrai) ; « l'effectif d'une catégorie, c'est le nombre de catégories » (faux) ; « si le total ne tombe pas juste, ce n'est pas grave » (faux) ×2 — 6-184"],
  note="1 carte + 2 questions."),
 dict(p=P1, g='Construire un tableau', r=TABLEAUX, t='Méthodes', m=[], ecrire=[
  "M5. « Ranger des réponses dans un tableau » : 4 étapes à ranger (lister les catégories ; compter chaque catégorie en barrant les réponses ; écrire les effectifs ; vérifier que le total est égal au nombre de réponses), sujet tiré ×1 — 6-184",
  "M6. « Le total ne tombe pas juste » choix simple : on a interrogé n élèves et le tableau donne un total de n − 1 (ou n + 1) : recompter, une réponse a été oubliée (ou comptée deux fois) (pièges : changer une case pour tomber juste ; garder le tableau ; enlever une catégorie) ×1 — 6-184"],
  note="2 questions : la démarche du comptage et son contrôle."),
 dict(p=P1, g='Construire un tableau', r=TABLEAUX, t='Applications', m=[('6cabd2db', 5)], ecrire=[],
  note="5 questions : sport préféré, avec et sans total (6cabd2db v1, v2) ; pluie et température relevées chaque jour (v3, v5 : des mesures consignées, 6-183) ; déchets pesés (v4). 6-183 n'a pas de modèle propre : v3 et v5 le couvrent."),
 dict(p=P1, g="Filtrer les données d'un tableau", r=TABLEAUX, t='Méthodes', m=[], ecrire=[
  "M7. « Filtrer selon un critère » choix simple, 2 var. (villes et pluie ; forfaits et prix) : regarder la colonne du critère et garder les lignes qui le vérifient (pièges : garder la plus grande valeur seulement ; regarder l'autre colonne ; garder les lignes qui ne le vérifient pas) ×1 — 6-185",
  "M8. « Deux critères à la fois » choix simple : « moins de 20 € et au moins 50 Go » : garder les lignes qui vérifient les deux (pièges : une des deux suffit ; seulement le premier ; la moins chère de toutes) ×1 — 6-185"],
  note="2 questions : la démarche du filtre, sans lire le tableau."),
 dict(p=P1, g="Filtrer les données d'un tableau", r=TABLEAUX, t='Applications', m=[('b371908d', 4)], ecrire=[],
  note="4 questions : villes selon la pluie, total, forfait le moins cher selon un critère, équipes (b371908d, ses 4 var.)."),
 dict(p=P1, g="Filtrer les données d'un tableau", r=TABLEAUX, t='Problèmes', m=[], ecrire=[
  "P1. « Problème : choisir une sortie » : tableau de 5 activités (prix par personne, durée, âge minimum), une famille avec un budget, l'âge du plus jeune et un temps donnés ; combien d'activités conviennent ? (1 case) ; erreurs : un seul critère appliqué (prix) ; âge minimum lu à l'envers ; « au plus » pris au sens strict — 6-185",
  "P2. « Problème : le trajet le moins cher qui arrive à l'heure » : tableau de 4 trajets (départ, arrivée, prix) ; arriver avant une heure donnée ; prix pour n personnes ? (1 case) ; erreurs : le moins cher sans le critère d'heure ; le prix pour une personne ; le premier trajet qui arrive à l'heure — 6-185"],
  note="2 problèmes : faire un choix en filtrant (le mot du BO), puis calculer."),
 dict(p=P1, g=None, r=DONNEES, t='Bilan', m=[('c382e240', 1, [3]), ('9d601156', 1, [0, 1, 2]), ('d8a1484c', 1, [0, 1, 4]), ('4e196673', 1), ('6cabd2db', 1, [2, 4]), ('b371908d', 1, [0, 2])], ecrire=[],
  note="6 de l'existant (tableau, barres, circulaire, courbe, construire, filtrer) + les 13 neufs évaluables de la partie (C2, C4, C6, M1 à M8, P1, P2) → 19."),
 # ── Partie 2 : Probabilités ─────────────────────────────────────────────────────────────
 dict(p=P2, g='Une probabilité, de 0 à 1', r=SIMPLE, t='Cours', m=[('78dcb478', 2, [0, 4])], ecrire=[
  "C7. Carte « Une probabilité est un nombre de 0 à 1 » : impossible → 0 ; certain → 1 ; une chance sur deux → 1/2 = 0,5 = 50 % ; plus la probabilité est proche de 1, plus l'évènement a de chances d'arriver ; elle s'écrit en fraction, en décimal ou en pourcentage ; jamais plus de 1 ni moins de 0 — 6-186",
  "C8. Vrai ou faux, 4 var. : « une probabilité peut valoir 1,5 » (faux) ; « un évènement impossible a une probabilité de 0 » (vrai) ; « 3/4, 0,75 et 75 % sont la même probabilité » (vrai) ; « un évènement de probabilité 0,9 a moins de chances d'arriver qu'un évènement de probabilité 0,3 » (faux) ×2 — 6-186"],
  note="1 carte + 4 questions : « lequel ne peut pas, ou peut, être une probabilité ? » (78dcb478 v1, v5, « À savoir » à choix, donc en Cours)."),
 dict(p=P2, g='Une probabilité, de 0 à 1', r=SIMPLE, t='Applications', m=[('78dcb478', 5, [1, 2, 3, 5, 6]), ('101cd4bd', 1, [1])], ecrire=[],
  note="6 questions : sac tout rouge (78dcb478 v2), relier évènements et probabilités (v3), placer sur une droite graduée (v4), compter les nombres possibles (v6), compléter la fraction (v7) ; probabilité 0 d'un nombre absent du dé (101cd4bd v2)."),
 dict(p=P2, g='Calculer une probabilité', r=EQUI, t='Cours', m=[], ecrire=[
  "C9. Carte « Calculer une probabilité » : quand toutes les issues ont autant de chances (dé équilibré, boules pareilles au toucher, roue aux parts égales) ; a chances sur b → probabilité a/b (« a sur b ») = nombre d'issues favorables ÷ nombre total d'issues ; exemple du dé ; écrite en fraction, en décimal ou en pourcentage (1/4 = 0,25 = 25 %) — 6-187",
  "C10. Vrai ou faux, 4 var. : « 3 chances sur 4, c'est une probabilité de 3/4 » (vrai) ; « avec un dé truqué, chaque face a une probabilité de 1/6 » (faux) ; « sur une roue aux parts inégales, chaque part a autant de chances » (faux) ; « une probabilité de 2/5 est égale à 40 % » (vrai) ×2 — 6-187"],
  note="1 carte + 2 questions : le passage de « a chances sur b » à a/b, objectif majeur du BO."),
 dict(p=P2, g='Calculer une probabilité', r=EQUI, t='Méthodes', m=[], ecrire=[
  "M9. « Que divise-t-on par quoi ? » choix simple, 2 var. (dé, sac de boules ; évènement tiré) : nombre d'issues favorables ÷ nombre total d'issues (pièges : total ÷ favorables ; favorables ÷ défavorables ; 1 ÷ nombre d'issues favorables) ×2 — 6-187",
  "M10. « Peut-on calculer a/b ? » choix simple, 3 var. : roue aux parts égales (oui) ; roue aux parts inégales (non, les issues n'ont pas autant de chances) ; somme de deux dés, 11 sommes possibles (non, 7 a plus de chances que 2) (pièges : les autres réponses) ×1 — 6-187"],
  note="3 questions : la formule, et quand elle s'applique (équiprobabilité)."),
 dict(p=P2, g='Calculer une probabilité', r=EQUI, t='Applications', m=[('101cd4bd', 4, [0, 2, 3, 4]), ('cc4bd4ba', 3)], ecrire=[],
  note="7 questions : dé à a faces, un nombre, un nombre pair, un multiple (101cd4bd v1, v3, v4) ; une probabilité en fraction, décimal et pourcentage (v5) ; tirer une sorte, « ne pas », « ou » (cc4bd4ba, ses 3 var.)."),
 dict(p=P2, g='Calculer une probabilité', r=EQUI, t='Problèmes', m=[], ecrire=[
  "P3. « Problème : on ajoute des boules » : sac de r rouges et b bleues ; on ajoute k boules rouges ; probabilité de tirer une rouge ? (fraction) ; erreurs : k ajoutées aux rouges mais pas au total ; ancienne probabilité r/(r + b) ; k ajoutées au total seulement — 6-187",
  "P4. « Problème : la roue de la kermesse » : roue de n parts égales, g parts « gagné un lot », s parts « rejoue », le reste « perdu » ; probabilité de ne pas perdre ? (fraction) ; erreurs : g seulement ; perdu au lieu de ne pas perdre ; g + s sur le nombre de parts perdues — 6-187",
  "P5. « Problème : quel sac choisir ? » : sac A (a rouges sur t) et sac B (c rouges sur u), dénominateurs différents (multiples) ; probabilité de tirer une rouge dans le meilleur sac ? (fraction) ; erreurs : le sac qui a le plus de rouges ; la probabilité de l'autre sac ; le nombre de rouges sur le nombre de bleues — 6-187"],
  note="3 problèmes : modéliser, puis calculer ; P5 compare deux fractions (ch. 5)."),
 dict(p=P2, g='Fréquence et probabilité', r=FREQ, t='Cours', m=[], ecrire=[
  "C11. Carte « Fréquence et probabilité » : fréquence = nombre de fois où l'issue est sortie ÷ nombre de lancers ; sur peu de lancers, elle peut être loin de la probabilité ; quand on répète l'expérience un grand nombre de fois, elle se rapproche de la probabilité ; le hasard n'a pas de mémoire — 6-188",
  "C12. Vrai ou faux, 4 var. : « sur 10 lancers d'une pièce, on obtient toujours 5 fois pile » (faux) ; « sur 10 000 lancers, la fréquence de pile est proche de 0,5 » (vrai) ; « après 5 piles de suite, face a plus de chances » (faux) ; « la fréquence est le nombre de fois divisé par le nombre de lancers » (vrai) ×2 — 6-188"],
  note="1 carte + 2 questions : l'approche fréquentiste, nouvelle au BO de 6e."),
 dict(p=P2, g='Fréquence et probabilité', r=FREQ, t='Méthodes', m=[], ecrire=[
  "M11. « Le dé est-il truqué ? » choix simple, 3 var. (fréquence du 6 tirée) : 20 lancers, fréquence 0,3 → on ne peut pas conclure, trop peu de lancers ; 6 000 lancers, fréquence proche de 1/6 → rien ne le montre ; 6 000 lancers, fréquence 0,3 → il est sans doute truqué (pièges : les autres conclusions) ×2 — 6-188"],
  note="2 questions : comparer une fréquence à une probabilité, en tenant compte du nombre de lancers."),
 dict(p=P2, g='Fréquence et probabilité', r=FREQ, t='Applications', m=[('4290259a', 3)], ecrire=[
  "A1. « Comparer une fréquence à la probabilité » 2 var. (dé, pièce), 2 cases : fréquence observée (décimal) et probabilité (fraction) ; erreurs : fréquence = lancers ÷ nombre de fois ; effectif recopié ; probabilité 1 ÷ nombre de fois ; probabilité = fréquence ×2 — 6-188"],
  note="5 questions : fréquence d'apparition (4290259a, ses 3 var.) ; comparer à la probabilité (A1)."),
 dict(p=P2, g='Fréquence et probabilité', r=FREQ, t='Problèmes', m=[], ecrire=[
  "P6. « Problème : le dé de la classe » : tableau des résultats de 600 lancers (effectif de chaque face, une face nettement à part) ; fréquence de cette face (décimal) ; erreurs : effectif recopié ; effectif ÷ 6 ; 1/6 — 6-188"],
  note="1 problème : lire un tableau d'effectifs (partie 1), puis calculer une fréquence et la comparer à 1/6 dans la correction."),
 dict(p=P2, g=None, r=EXP, t='Bilan', m=[('78dcb478', 1, [1, 3, 6]), ('101cd4bd', 1, [4]), ('cc4bd4ba', 1), ('4290259a', 1)], ecrire=[],
  note="4 de l'existant + les 11 neufs évaluables de la partie (C8, C10, C12, M9, M10, M11, A1, P3 à P6) → 15."),
]

PREPARATION = [
 dict(titre='Le hasard et les chances au CM2', niveaux=['CM1', 'CM2'],
  m=[('5081e180', 1, [0]), ('c8ea1f9a', 1, [0]), ('07fdaf1b', 2, [0, 1]), ('0f60db1a', 1, [1]), ('400f5c43', 1, [0])],
  note="6 questions : toutes les issues possibles (5081e180 v1, CM1-CM2) ; issues qui réalisent l'évènement (c8ea1f9a v1) ; « a chances sur b », dé et sac (07fdaf1b v1, v2) ; plus d'une chance sur deux ? (0f60db1a v2) ; le hasard n'a pas de mémoire (400f5c43 v1). La lecture de tableaux et de graphiques du CM2 est déjà dans le groupe 1 (modèles CM2-6e)."),
]

ERREURS_A_ECRIRE = {
 'c382e240 v1, v4 ; 04cccd58 v1 ; 9d601156 v1 à v3 ; 4e196673 v1 à v4': "valeur de la ligne ou de la barre voisine ; graduation comptée 1 au lieu du pas ; axe lu à l'envers",
 'd8a1484c v1, v2, v5': "fraction d'une autre part ; quart pris pour un tiers ; effectif d'une autre part",
 '6cabd2db v1, v2, v3, v5 (4 ou 5 cases)': "une réponse oubliée ou comptée deux fois (± 1) ; effectif d'une autre catégorie ; total = nombre de catégories",
 'b371908d v2, v3 (cases à saisie)': "total sans le critère ; forfait le moins cher sans le critère",
 '78dcb478 v2, v7 ; 101cd4bd v1 à v4 ; 4290259a v1 à v3': "probabilité inversée (total sur favorables) ; favorables sur défavorables ; effectif recopié ; 1 pour un évènement impossible",
 'Préparation : 5081e180 v1, c8ea1f9a v1, 07fdaf1b v1, v2 (2 cases)': "issues oubliées ; nombre de catégories au lieu du nombre de boules ; chances comptées sur les autres issues",
}

ECARTES = {
 '9d601156 v4, v5 ; d8a1484c v3, v4': "encadrer, comparer, doublons de lecture : hors de la « lecture immédiate »",
 'modèles de 5e (Interpréter un tableau, Calculer une fréquence, Probabilité : issues équiprobables…)': "niveau suivant : on ne prend que des modèles des années antérieures",
 'cad4418d, 76e184e8 (construire un diagramme, placer des points, CM2)': "construire un diagramme n'est pas au BO de 6e (seulement un tableau)",
 'bf378626 (tableau des issues, CM2), dd7065d9, 837b6cfb (problèmes CM2)': "deux épreuves : hors du BO de 6e ; problèmes de CM2 doublés par les lectures CM2-6e du groupe 1",
}


def nb_questions(s):
    return sum(q for _, q, *_ in s['m'])


def neuf(e):
    if e.split('. ', 1)[1].startswith('Carte'):
        return 0
    for k in (3, 2):
        if f'×{k}' in e:
            return k
    return 1


def total_serie(s):
    if s['t'] == 'Bilan':
        neufs = [e for x in S if x['p'] == s['p'] for e in x['ecrire'] if neuf(e)]
        return nb_questions(s) + len(neufs)
    return nb_questions(s) + sum(neuf(e) for e in s['ecrire'])


if __name__ == '__main__':
    tot = 0
    for s in S:
        k = total_serie(s)
        tot += k
        print(f"{s['p'][:24]:24} {str(s['g']):44} {s['t']:12} {k:3}")
    prep = sum(q for _, q, *_ in PREPARATION[0]['m'])
    print('Préparation', prep, '— total', tot + prep, '— séries', len(S) + 1,
          '— à écrire', sum(len(s['ecrire']) for s in S))
