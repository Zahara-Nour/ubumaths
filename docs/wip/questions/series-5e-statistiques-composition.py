# Découpage et composition des séries de « Résumer des données et prévoir le hasard : statistiques et probabilités » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-statistiques-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2, P3 = 'Effectifs, fréquences et moyenne', 'Lire et représenter des données', 'Probabilités'
G1, G2 = 'Effectifs et fréquences', 'Moyenne'
G3, G4, G5, G6 = 'Lire une donnée', 'Interpréter des données', 'Représenter des données', 'Choisir une représentation'
G7, G8, G9 = 'Expérience, issue, évènement', 'Calculer une probabilité', 'Répéter une expérience'
EF, MOY, STAT = 'effectifs et fréquences', 'moyenne', 'Statistiques'
RD, CHOIX = 'Représenter des données', 'choisir une représentation'
EVT, EQUI, FREQ, EXP = 'événements', 'équiprobabilité', 'fréquences', 'Expériences aléatoires'
CARTES = {'8435e844'}
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r=EF, t='Cours', m=[], ecrire=[
  ('C1', 1, "Carte « Effectif et fréquence » : l’effectif d’une valeur est le nombre de fois où elle apparaît ; l’effectif total est le nombre de données ; fréquence = effectif ÷ effectif total, un nombre de 0 à 1, qui s’écrit en fraction, en décimal ou en pourcentage (6 élèves sur 24 : 6/24 = 1/4 = 0,25 = 25 %) ; la somme des fréquences vaut 1 (100 %) — 5-134, 5-076"),
  ('C2', 3, "Vrai ou faux, 4 var. : « une fréquence peut valoir 1,5 » (faux) ; « 1/4, 0,25 et 25 % sont la même fréquence » (vrai) ; « la somme des fréquences de toutes les valeurs vaut 1 » (vrai) ; « la classe qui a le plus grand effectif a aussi la plus grande fréquence, même si les classes n’ont pas le même nombre d’élèves » (faux) — 5-134")],
  note="1 carte + 3 questions : la définition, les trois écritures d’une fréquence, et le piège de la comparaison d’effectifs entre groupes de tailles différentes."),
 dict(p=P1, g=G1, r=EF, t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Méthode : calculer une fréquence », choix simple, 3 var. : pour la fréquence des élèves qui viennent à pied, on divise… l’effectif « à pied » par l’effectif total (pièges : l’effectif total par l’effectif « à pied », l’effectif « à pied » par 100, l’effectif « à pied » par l’effectif des autres) ; pour écrire la fréquence 3/20 en pourcentage, on… cherche la fraction égale de dénominateur 100 (pièges : on écrit 3 %, on écrit 20 %, on calcule 20 ÷ 3) ; pour comparer deux classes d’effectifs totaux différents, on compare… les fréquences (piège : les effectifs) — 5-134")],
  note="2 questions sans calcul : quoi diviser par quoi, et passer au pourcentage ; la troisième variation prépare le problème P1."),
 dict(p=P1, g=G1, r=EF, t='Applications', m=[('273050b8', 2), ('d85ade81', 2), ('21ebfb57', 5)], ecrire=[],
  note="9 questions : compter des effectifs dans une liste (273050b8), ranger un relevé dans un tableau d’effectifs (d85ade81, 5-078 ; c’est « recueillir et organiser »), puis calculer une fréquence en fraction, en décimal, en pourcentage, depuis un tableau ou un diagramme (21ebfb57, ses 5 variations)."),
 dict(p=P1, g=G1, r=EF, t='Problèmes', m=[], ecrire=[
  ('P1', 2, "« Problème : comparer deux groupes avec les fréquences », saisie puis choix, 2 var. : en 5e A, 9 élèves sur 25 font du sport en club ; en 5e B, 10 sur 30 ; fréquence de chaque classe en pourcentage (36 % et 33,3… → on tire des totaux qui donnent des pourcentages entiers : 20, 25, 50), puis quelle classe a la plus grande part ; deux collèges et le nombre d’élèves demi-pensionnaires. Erreurs : effectif total ÷ effectif, effectif lu comme pourcentage (9 %), comparaison des effectifs — 5-134"),
  ('P2', 2, "« Problème : dépouiller une enquête », saisie, 2 var. : liste brute de 20 réponses (couleur préférée, fruit préféré) ; effectif d’une catégorie puis sa fréquence en pourcentage. Erreurs : une réponse comptée deux fois (effectif ± 1), effectif écrit en pourcentage, effectif ÷ nombre de catégories — 5-075")],
  note="4 questions en situation : comparer deux groupes de tailles différentes (le cœur de la fréquence) et dépouiller une enquête (5-075, point sans modèle jusqu’ici)."),
 dict(p=P1, g=G2, r=MOY, t='Cours', m=[('8190200a', 2, [0, 1])], ecrire=[
  ('C3', 1, "Carte « La moyenne d’une série » : moyenne = somme des valeurs ÷ nombre de valeurs (12 ; 15 ; 9 ; 14 → 50 ÷ 4 = 12,5) ; elle est comprise entre la plus petite et la plus grande valeur ; elle n’est pas forcément une des valeurs ; une moyenne de 12 ne veut pas dire que chacun a 12, mais que le total est le même que si chacun avait 12 — 5-080, 5-139"),
  ('C4', 2, "Vrai ou faux, 3 var. : « la moyenne de 8 ; 10 ; 15 est la valeur du milieu, 10 » (faux) ; « la moyenne de cinq notes peut être plus grande que la plus grande note » (faux) ; « si chaque note augmente de 1 point, la moyenne augmente de 1 point » (vrai) — 5-139")],
  note="1 carte + 4 questions : la définition, puis interpréter une moyenne (8190200a, 2 de ses 3 variations : « quelles phrases sont vraies », un « À savoir » à choix, donc en Cours) et ses pièges (C4)."),
 dict(p=P1, g=G2, r=MOY, t='Méthodes', m=[], ecrire=[
  ('M2', 2, "« Méthode : calculer une moyenne », choix simple, 2 var. : pour la moyenne de 12 ; 15 ; 9 ; 14, on… additionne les quatre notes et on divise par 4 (pièges : on prend la note du milieu, on ajoute la plus petite et la plus grande et on divise par 2, on divise la somme par 2) ; Sami a 11 de moyenne sur trois notes et a 15 à la quatrième : sa moyenne… augmente (pièges : baisse, ne change pas, devient 13) — 5-080, 5-139")],
  note="2 questions sans calcul : la démarche, et ce que fait une valeur plus grande que la moyenne."),
 dict(p=P1, g=G2, r=MOY, t='Applications', m=[('c73289f0', 2), ('087c7c9c', 2)], ecrire=[],
  note="4 questions : moyenne entière (c73289f0, notes et températures), puis non entière (087c7c9c)."),
 dict(p=P1, g=G2, r=MOY, t='Problèmes', m=[], ecrire=[
  ('P3', 3, "« Problème : raisonner avec une moyenne », saisie, 3 var. : Sami a 11, 14 et 9 ; quelle note au quatrième contrôle pour 12 de moyenne (total visé 48) ; une équipe de 5 joueurs a 13 points de moyenne par joueur : total des points (65) ; moyenne de deux groupes de même taille. Erreurs : moyenne des trois notes, 12 (la moyenne visée), total visé sans soustraire ; 13 + 5, 13 ; moyenne des moyennes mal faite — 5-080")],
  note="3 questions : remonter de la moyenne au total, le geste qui fait comprendre la définition."),
 dict(p=P1, g=None, r=STAT, t='Bilan', m=[('273050b8', 1), ('d85ade81', 1), ('21ebfb57', 1), ('8190200a', 1), ('c73289f0', 1), ('087c7c9c', 1)], ecrire=[
  ('C2', 1, ''), ('M1', 1, ''), ('P1', 1, ''), ('P2', 1, ''), ('C4', 1, ''), ('M2', 1, ''), ('P3', 1, '')],
  note="13 questions, une par geste. Notion : « Statistiques », nœud commun d’« effectifs et fréquences » (sous « Représenter des données ») et de « moyenne » (sous « Indicateurs »)."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G3, r=RD, t='Cours', m=[('8435e844', 1), ('bc331c81', 2)], ecrire=[],
  note="1 carte + 2 questions de 6e (CM2, 6) : lire une valeur dans un tableau, un diagramme en barres, un diagramme circulaire, une courbe. Le geste est le même qu’en 6e ; on ne réécrit pas ces cartes."),
 dict(p=P2, g=G3, r=RD, t='Méthodes', m=[('df574c92', 2)], ecrire=[],
  note="2 questions de 6e : trouver le pas d’une graduation, l’erreur de lecture la plus fréquente."),
 dict(p=P2, g=G3, r=RD, t='Applications', m=[('c5aa0dd9', 2), ('eeba38c7', 2), ('593cb70b', 3), ('06c07f43', 2)], ecrire=[],
  note="9 questions : lire un tableau (c5aa0dd9), un diagramme en barres (eeba38c7), un diagramme circulaire en fraction ou en pourcentage (593cb70b), un graphique dans les deux sens (06c07f43)."),
 dict(p=P2, g=G4, r=RD, t='Cours', m=[], ecrire=[
  ('C5', 1, "Carte « Interpréter des données » : la valeur la plus fréquente a le plus grand effectif (la plus haute barre, le plus grand secteur), pas la plus grande valeur ; dans un diagramme circulaire, la part d’un secteur est proportionnelle à son angle (demi-disque 50 %, quart 25 %) ; sur un graphique, la plus forte hausse est le segment qui monte le plus, un segment qui descend est une baisse — 5-137"),
  ('C6', 2, "Vrai ou faux, 3 var. : « dans ce tableau des âges, l’âge le plus fréquent est 14 ans, le plus grand » (faux, nombres tirés) ; « le plus grand secteur d’un diagramme circulaire représente la catégorie la plus nombreuse » (vrai) ; « sur un graphique, entre deux années, la hausse est la plus forte là où la courbe est la plus haute » (faux) — 5-136")],
  note="1 carte + 2 questions : les trois confusions de l’interprétation (valeur et effectif, part et angle, niveau et hausse)."),
 dict(p=P2, g=G4, r=RD, t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Méthode : interpréter un graphique ou un diagramme », choix simple, 3 var. : pour savoir entre quelles années la valeur a le plus augmenté, on… compare les écarts d’une année à la suivante (pièges : on cherche l’année la plus haute, on compare la première et la dernière année) ; pour savoir quel âge est le plus fréquent dans un tableau, on cherche… le plus grand effectif (pièges : le plus grand âge, l’âge du milieu) ; pour la part du secteur de 90°, on calcule… 90 ÷ 360 (pièges : 90 ÷ 100, 360 ÷ 90) — 5-135")],
  note="2 questions sans calcul : où regarder pour répondre."),
 dict(p=P2, g=G4, r=RD, t='Applications', m=[('446c1b41', 3), ('98db0948', 4, [0, 3, 4, 5]), ('86e43598', 3, [0, 2, 3]), ('927b676b', 2)], ecrire=[],
  note="12 questions : interpréter un tableau (446c1b41), un diagramme en barres (98db0948 v0, v3–v5 : plus choisi, « au moins », proportion, pourcentage ; v1, v2 écartées, ce sont des lectures), un diagramme circulaire (86e43598 v0, v2, v3 ; v1 écartée, une lecture) et un graphique (927b676b : plus forte hausse, baisse)."),
 dict(p=P2, g=G5, r=RD, t='Cours', m=[], ecrire=[
  ('C7', 1, "Carte « Représenter des données » : un tableau range les catégories et leurs effectifs (avec le total) ; un diagramme en barres : une barre par catégorie, même largeur, hauteur proportionnelle à l’effectif, axe gradué régulièrement à partir de 0 ; un diagramme circulaire : angle du secteur = fréquence × 360° ; un graphique cartésien : un point par couple (abscisse ; ordonnée), points reliés quand la grandeur varie de façon continue (température heure par heure) — 5-112"),
  ('C8', 2, "Vrai ou faux, 3 var. : « dans un diagramme circulaire, un secteur de fréquence 25 % a un angle de 25° » (faux : 90°) ; « l’axe d’un diagramme en barres peut commencer à 50 sans changer ce que montre le diagramme » (faux) ; « les angles de tous les secteurs font 360° en tout » (vrai) — 5-113")],
  note="1 carte + 2 questions : ce que chaque représentation demande, et le piège du pourcentage pris pour un angle."),
 dict(p=P2, g=G5, r=RD, t='Méthodes', m=[], ecrire=[
  ('M4', 2, "« Méthode : construire un diagramme », choix simple, 2 var. : pour l’angle du secteur des élèves qui viennent à vélo (12 sur 30), on calcule… 12/30 × 360° (pièges : 12 × 360, 12/30 × 100, 12° ) ; pour choisir l’échelle de l’axe d’un diagramme en barres, on regarde d’abord… le plus grand effectif (pièges : le plus petit, le nombre de catégories) — 5-113")],
  note="2 questions sans calcul : l’angle d’un secteur et l’échelle de l’axe."),
 dict(p=P2, g=G5, r=RD, t='Applications', m=[('79b46762', 2), ('324e90e2', 2)], ecrire=[
  ('A1', 3, "« Calculer l’angle d’un secteur », saisie, 3 var. : effectifs sur un total de 36, 60 ou 72 (angle entier) ; fréquence en pourcentage donnée (25 %, 10 %, 40 %) ; angle du secteur restant quand les autres sont donnés. Erreurs : le pourcentage pris pour l’angle, effectif × 360, angle sur 100° au lieu de 360° — 5-113")],
  note="7 questions : construire un diagramme en barres (79b46762), placer les points d’un graphique (324e90e2), et calculer l’angle d’un secteur (A1, 5-113 : seul un modèle de 1re l’avait)."),
 dict(p=P2, g=G6, r=CHOIX, t='Cours', m=[], ecrire=[
  ('C9', 1, "Carte « Choisir une représentation » : le diagramme circulaire montre la part de chaque catégorie dans un tout ; le diagramme en barres compare des effectifs ; le graphique cartésien montre une évolution (dans le temps) ; le tableau donne les valeurs exactes — 5-079")],
  note="1 carte : la règle, avant les cinq situations."),
 dict(p=P2, g=G6, r=CHOIX, t='Applications', m=[('ccb8407b', 5)], ecrire=[],
  note="5 questions : ses 5 situations (part d’un tout, comparer, évolution)."),
 dict(p=P2, g=None, r=RD, t='Bilan', m=[('bc331c81', 1), ('df574c92', 1), ('c5aa0dd9', 1), ('eeba38c7', 1), ('593cb70b', 1), ('06c07f43', 1),
  ('446c1b41', 1), ('98db0948', 1, [3, 4, 5]), ('86e43598', 1, [2, 3]), ('927b676b', 1), ('79b46762', 1), ('324e90e2', 1), ('ccb8407b', 1)], ecrire=[
  ('C6', 1, ''), ('M3', 1, ''), ('C8', 1, ''), ('M4', 1, ''), ('A1', 1, '')],
  note="18 questions, une par geste. Notion : « Représenter des données », nœud commun des quatre groupes."),
 # ── Partie 3 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P3, g=G7, r=EVT, t='Cours', m=[], ecrire=[
  ('C10', 1, "Carte « Le vocabulaire du hasard » : une expérience est aléatoire quand on connaît les résultats possibles sans pouvoir prévoir lequel sortira ; chaque résultat possible est une issue ; un évènement est une condition que des issues réalisent (« obtenir un nombre pair » : 2, 4, 6) ; impossible (aucune issue), certain (toutes) — 5-082"),
  ('C11', 3, "Vrai ou faux, 4 var. : « mesurer sa table avec une règle est une expérience aléatoire » (faux) ; « en lançant un dé à 6 faces, “obtenir 7” est un évènement impossible » (vrai) ; « “obtenir 5” est une issue du lancer d’un dé » (vrai) ; « l’évènement “obtenir un nombre pair” est réalisé par une seule issue » (faux) — 5-082")],
  note="1 carte + 3 questions : le vocabulaire, que le BO de 5e introduit."),
 dict(p=P3, g=G7, r=EVT, t='Applications', m=[('0d7dca16', 4)], ecrire=[],
  note="4 questions : ses 4 variations (expérience aléatoire ou non, nombre d’issues, issues d’un évènement, évènement réalisé)."),
 dict(p=P3, g=G8, r=EQUI, t='Cours', m=[], ecrire=[
  ('C12', 1, "Carte « Calculer une probabilité » : quand les issues ont toutes la même chance (dé équilibré, tirage au hasard d’objets indiscernables), probabilité d’un évènement = nombre d’issues qui le réalisent ÷ nombre d’issues ; « une chance sur quatre » = 1/4 = 0,25 = 25 % ; une probabilité va de 0 (impossible) à 1 (certain) ; pile : 1/2 ; une face d’un dé : 1/6 ; gagner au loto : presque 0 — 5-083"),
  ('C13', 3, "Vrai ou faux, 4 var. (automatismes du BO) : « “une chance sur quatre”, c’est une probabilité de 1/4 » (vrai) ; « la probabilité de ne pas trouver la bonne combinaison au loto est proche de 1 » (vrai) ; « obtenir 10 fois de suite 1 avec un dé a une probabilité de 10/6 » (faux) ; « un sac contient 3 boules rouges et 1 verte : on a une chance sur deux de tirer la verte, puisqu’il y a deux couleurs » (faux) — 5-083")],
  note="1 carte + 3 questions : la formule, les écritures d’une probabilité et l’échelle de 0 à 1 (automatismes du BO)."),
 dict(p=P3, g=G8, r=EQUI, t='Méthodes', m=[('218e78e9', 1), ('dc2b10dc', 2)], ecrire=[],
  note="3 questions de 6e : quoi diviser par quoi (218e78e9), et vérifier d’abord que les issues ont la même chance (dc2b10dc, 2 des 3). Ce sont exactement les démarches du point 5-083 ; on ne les réécrit pas."),
 dict(p=P3, g=G8, r=EQUI, t='Applications', m=[('5d0dc0e5', 3), ('f4f0d076', 2), ('78dcb478', 2, [2, 3])], ecrire=[],
  note="7 questions : calculer une probabilité en fraction (5d0dc0e5, dé, jetons, lettres), en décimal et en pourcentage (f4f0d076), et placer des évènements sur l’échelle de 0 à 1 (78dcb478 v2, v3, de 6e : l’automatisme du BO)."),
 dict(p=P3, g=G8, r=EQUI, t='Problèmes', m=[], ecrire=[
  ('P4', 2, "« Problème : quel sac choisir ? », choix puis saisie, 2 var. : sac A (3 rouges sur 8), sac B (5 rouges sur 12) ; probabilité de tirer une rouge dans chaque sac, puis le sac le plus favorable (comparer des fractions, ch. 7) ; roue à 8 secteurs égaux dont 3 gagnants contre dé à 6 faces où 2 faces gagnent. Erreurs : comparer les nombres de boules rouges, rouges ÷ autres (3/5), total ÷ rouges — 5-083")],
  note="2 questions : comparer deux probabilités, ce qui demande les fractions du ch. 7 (le 6e a « Problème : quel sac choisir ? », a6f6629a, avec des fractions de même dénominateur ; titre neuf à choisir distinct)."),
 dict(p=P3, g=G9, r=FREQ, t='Cours', m=[('06af6d1b', 2)], ecrire=[
  ('C14', 1, "Carte « Répéter une expérience » : on note les résultats de chaque essai dans un tableau d’effectifs, puis on calcule la fréquence de chaque issue (effectif ÷ nombre d’essais) ; d’une série d’essais à l’autre, les fréquences changent ; plus on répète l’expérience, plus la fréquence d’une issue se rapproche de sa probabilité — 5-084")],
  note="1 carte + 2 questions de 6e (06af6d1b : 10 lancers ne donnent pas toujours 5 piles, 10 000 lancers donnent une fréquence proche de 0,5)."),
 dict(p=P3, g=G9, r=FREQ, t='Méthodes', m=[('818ef381', 2)], ecrire=[],
  note="2 questions de 6e : le dé est-il truqué ? (trop peu de lancers, ou fréquence loin de la probabilité)."),
 dict(p=P3, g=G9, r=FREQ, t='Applications', m=[], ecrire=[
  ('A2', 3, "« Remplir un tableau d’effectifs et de fréquences », saisie, 3 var. : 40 ou 50 lancers d’un dé, effectifs de cinq faces donnés : effectif de la sixième (total − somme) ; fréquence d’une face en décimal ; fréquence de pile sur 20 lancers en pourcentage. Erreurs : total oublié (somme des cinq), effectif ÷ 6, nombre d’essais ÷ effectif — 5-084")],
  note="3 questions : enregistrer les résultats d’une expérience répétée (5-084, point sans modèle jusqu’ici)."),
 dict(p=P3, g=G9, r=FREQ, t='Problèmes', m=[('eab9c477', 1)], ecrire=[],
  note="1 question de 6e : 600 lancers du dé de la classe, fréquence d’une face et conclusion."),
 dict(p=P3, g=None, r=EXP, t='Bilan', m=[('0d7dca16', 1), ('218e78e9', 1), ('dc2b10dc', 1), ('5d0dc0e5', 1), ('f4f0d076', 1), ('78dcb478', 1, [2, 3]),
  ('06af6d1b', 1), ('818ef381', 1), ('eab9c477', 1)], ecrire=[
  ('C11', 1, ''), ('C13', 1, ''), ('P4', 1, ''), ('A2', 1, '')],
  note="13 questions, une par geste. Notion : « Expériences aléatoires », nœud commun des trois groupes."),
]

PREPARATION = [
 dict(titre='5e · Préparation · Lire des données et calculer une probabilité en 6e',
      m=[('c382e240', 1, [0]), ('9d601156', 1, [0]), ('d8a1484c', 1, [0]), ('4e196673', 1), ('c1da3261', 1), ('101cd4bd', 2, [0, 2]),
         ('4290259a', 1, [1])],
      note="8 items de 6e (et CM2) : lire un tableau, un diagramme en barres, un diagramme circulaire, une courbe ; la carte « une probabilité va de 0 à 1 », deux probabilités de dé et une fréquence de pile. Tous publiés ; les cartes de lecture de 6e (8435e844, bc331c81, df574c92) sont dans le bloc, pas ici."),
]

ECARTES = {
 '98db0948 v1, v2 ; 86e43598 v1': "ce sont des lectures (combien d’élèves ont…), déjà faites par eeba38c7 et 593cb70b",
 '8190200a v2': "Hugo et Nora : gardée hors série (3 questions à choix d’affilée en Cours, c’est assez)",
 '9852d62c (1re spé)': "angle d’un secteur, tableau à 4 catégories : niveau de 1re ; A1 le refait en 5e",
 '4d716358, abd1eeb7, bb4dc318, 17a469bb, e73b947f, 247fddd1 (4e)': "évènement contraire, réunion, simulation : programme de 4e",
 '9507c1eb, 7a0b61c7 (6e, Cours)': "redits par la carte C12 et le vrai/faux C13 de 5e, qui ajoutent l’échelle et les automatismes du BO",
 'Modèles de 6e d’enquête et de filtre (89e9b458, ba455fa4, b371908d…)': "chapitre de 6e ; « recueillir » est repris par P2",
 'Florence Nightingale (prolongement du BO)': "mise en perspective culturelle, pas une question",
}

# Modèles publiés repris sans erreur prévue (à compléter dans le lot) : variations à saisie retenues.
SANS_ERREUR = {'273050b8': 'v0, v1', 'd85ade81': 'v0, v1 (4 cases)', '21ebfb57': 'v1', 'c5aa0dd9': 'v0, v1',
               'eeba38c7': 'v0, v1', '593cb70b': 'v0, v1', '06c07f43': 'v0, v1', '446c1b41': 'v1, v2',
               '0d7dca16': 'v1', '5d0dc0e5': 'v0–v2', 'f4f0d076': 'v0, v1'}


def total(series):
    q = cartes = 0
    for s in series:
        for it in s['m']:
            if it[0] in CARTES:
                cartes += it[1]
            else:
                q += it[1]
        for (_, n, txt) in s['ecrire']:
            if s['t'] == 'Cours' and txt.startswith('Carte'):
                cartes += n
            else:
                q += n
    return q, cartes


def a_ecrire():
    vus = {}
    for s in S:
        for (i, n, txt) in s['ecrire']:
            if txt:
                vus[i] = (s, txt)
    return vus


if __name__ == '__main__':
    q, c = total(S)
    prep = sum(it[1] for p in PREPARATION for it in p['m'])
    print(f'{len(S)} séries typées + {len(PREPARATION)} de Préparation ; {q} questions + {c} cartes dans le bloc ;'
          f' {len(a_ecrire())} modèles à écrire ; Préparation : {prep} items')
    for s in S:
        qs, cs = total([s])
        print(f"  {s['p'][:12]:12} · {(s['g'] or '—')[:40]:40} · {s['t']:14} {qs:3} q {cs} c")
    if '--html' in sys.argv:
        sortie = sys.argv[sys.argv.index('--html') + 1]
        e = html.escape
        h = [f'<p><b>{len(S)} séries typées + {len(PREPARATION)} de Préparation</b> ; {q} questions + {c} cartes dans le bloc ; '
             f'<b>{len(a_ecrire())} modèles à écrire</b> (<code>grades: [\'5\']</code>) ; Préparation : {prep} items. '
             f'<b>{len(SANS_ERREUR)} modèles publiés de 5e à compléter</b> (erreurs prévues) : '
             + ', '.join(f'{k} ({v})' for k, v in SANS_ERREUR.items()) + '. Les fiches des modèles existants sont plus bas.</p>']
        partie = None
        for s in S:
            if s['p'] != partie:
                partie = s['p']
                h.append(f'<h2>{e(partie)}</h2>')
            qs, cs = total([s])
            titre = f"{s['g'] or partie} · {s['t']}"
            h.append(f'<h3>{e(titre)} <small>({qs} questions{f" + {cs} carte" if cs else ""} · notion : {e(s["r"])})</small></h3><ul>')
            for it in s['m']:
                v = f" (variations {', '.join(str(x) for x in it[2])})" if len(it) > 2 else ''
                h.append(f'<li><code>{it[0]}</code> ×{it[1]}{v} — fiche plus bas</li>')
            for (i, n, txt) in s['ecrire']:
                h.append(f'<li><b>À écrire {i}</b> ×{n}' + (f' : {e(txt)}' if txt else ' (voir plus haut)') + '</li>')
            h.append(f'</ul><p><i>Recommandation :</i> {e(s["note"])}</p>')
        h.append('<h2>Préparation</h2>')
        for p in PREPARATION:
            h.append(f'<h3>{e(p["titre"])}</h3><ul>')
            for it in p['m']:
                v = f" (variations {', '.join(str(x) for x in it[2])})" if len(it) > 2 else ''
                h.append(f'<li><code>{it[0]}</code> ×{it[1]}{v}</li>')
            h.append(f'</ul><p><i>Recommandation :</i> {e(p["note"])}</p>')
        h.append('<h2>Écartés</h2><ul>' + ''.join(f'<li><code>{e(k)}</code> : {e(v)}</li>' for k, v in ECARTES.items()) + '</ul>')
        open(sortie, 'w').write('\n'.join(h))
