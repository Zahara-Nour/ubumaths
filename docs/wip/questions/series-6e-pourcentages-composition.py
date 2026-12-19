# Découpage et composition des séries de « Calculer une part : fractions et pourcentages » (6e)
# m = (id8, quantité[, variations retenues, numérotées depuis 0]) ; « ecrire » = modèles à écrire ;
# « neufs » = modèles neufs repris une fois dans un bilan ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = bilan).
# Arbre (prod, 2026-12-14) : 6-131 → « fraction d'une quantité » (30897b1d) ; 6-136 → « multiplication »
# (ba8077bb) ; 6-135, 6-205 → « addition et soustraction » (bd15426a) ; 6-137, 6-138 → « Fractions : calculs »
# (20b2daba), parent des trois autres (Nombres et calculs) ; 6-105, 6-139 → « Proportionnalité › Pourcentages ›
# définition » (eca7dd32) ; 6-140, 6-141 → « Pourcentages › calculs de pourcentages » (a013145c) ; 6-106 → point
# sous « Nombres et calculs › Décimaux : numération », ses modèles sous « forme fractionnaire » (1756bff9).
# Bilans 1 et 2 : nœud commun « Fractions : calculs ». Bilan 3 : aucun nœud commun (Pourcentages / Décimaux) →
# question à David (recommandation : « Pourcentages »).
import json
import sys

P1 = 'Appliquer une fraction'
P2 = 'Additionner et soustraire des fractions'
P3 = 'Les pourcentages'
FQ, MUL = "Fraction d'un nombre", 'Multiplier une fraction par un entier'
ADD, PB = 'Additionner et soustraire des fractions', 'Problèmes de fractions'
SENS, ECR = "Sens d'un pourcentage", 'Virgule, fraction, pourcentage'
APP, PROP = 'Appliquer un pourcentage', 'Exprimer une proportion en pourcentage'

S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=FQ, r="fraction d'une quantité", t='Cours', m=[('ece43e92', 1)], ecrire=[
  "C1. Carte : prendre une fraction d'un nombre (« de » se traduit par × : 3/4 de 20 = 3/4 × 20 ; de tête, le quart de 20 puis 3 fois : (20 ÷ 4) × 3 = 15 ; la moitié de, le tiers de = 1/2 de, 1/3 de ; 3/4 de 7 = 21/4 quand 7 n'est pas un multiple de 4) — 6-131",
  "C2. Vrai ou faux, 3 var. : « a/b de n, c'est a/b × n » (vrai) ; « a/b de n (a < b) est plus grand que n » (faux, nombres tirés) ; « 1/q de n, c'est n ÷ q » (vrai) ×2 — 6-131"],
  note="1 carte + 3 questions. ece43e92 (« calculer p/q de n, c'est calculer… ») est un « À savoir » à choix : en Cours."),
 dict(p=P1, g=FQ, r="fraction d'une quantité", t='Méthodes', m=[], ecrire=[
  "M1. « Pour calculer a/b de n de tête (n multiple de b), que fait-on ? » choix simple : diviser n par b, puis multiplier par a (pièges : multiplier n par b puis diviser par a ; diviser n par a puis multiplier par b ; ajouter a/b à n), nombres tirés ×2 — 6-131",
  "M2. « 3/4 de 7 : 7 n'est pas un multiple de 4. Comment donner le résultat ? » choix simple : la fraction (3 × 7)/4 = 21/4 (pièges : c'est impossible ; on arrondit 7 à 8 ; 3/(4 × 7)), nombres tirés ×1 — 6-131"],
  note="3 questions : la démarche (diviser d'abord) et le cas non entier, sens d'opérateur que le BO met en avant en 6e."),
 dict(p=P1, g=FQ, r="fraction d'une quantité", t='Applications', m=[('c9c3a8a3', 2, [0, 1]), ('0be55013', 3, [0, 1, 2]), ('8ffdbdb1', 1, [0]), ('9293eb9a', 1, [1])], ecrire=[],
  note="7 questions : p/q de n, entier puis fraction (c9c3a8a3), fraction d'un nombre, en écriture décimale, d'une heure en minutes (0be55013), puis écrite en produit dans les deux ordres (8ffdbdb1 v1, 9293eb9a v2)."),
 dict(p=P1, g=MUL, r='multiplication', t='Cours', m=[], ecrire=[
  "C3. Carte : multiplier une fraction par un entier (a/b × n = (a × n)/b, le dénominateur ne change pas ; n × a/b = a/b × n ; 7 × 1/4 = 7 quarts = 7/4 ; quand n est un multiple de b, diviser d'abord : 5/6 × 12 = 5 × 2 = 10) — 6-136",
  "C4. Vrai ou faux, 3 var. : « a/b × n = (a × n)/(b × n) » (faux, nombres tirés) ; « n × 1/b = n/b » (vrai) ; « a/b × n = n × a/b » (vrai) ×2 — 6-136"],
  note="1 carte + 2 questions : le piège « on multiplie aussi le dénominateur »."),
 dict(p=P1, g=MUL, r='multiplication', t='Applications', m=[('378aa770', 2, [0, 1]), ('53045ec4', 1), ('5af91ef2', 1)], ecrire=[],
  note="4 questions : a/b × n dans les deux ordres (378aa770), échanger les facteurs (53045ec4), simplifier d'abord (5af91ef2). Courte : la fraction d'un nombre fait le reste."),
 dict(p=P1, g=None, r='Fractions : calculs', t='Bilan', m=[('ece43e92', 1), ('c9c3a8a3', 1, [0]), ('0be55013', 2, [1, 2]), ('9293eb9a', 1, [0]), ('378aa770', 1, [0]), ('5af91ef2', 1)], ecrire=[],
  neufs=['C2', 'M1', 'M2', 'C4'],
  note="7 de l'existant + les 4 neufs évaluables de la partie (C2, M1, M2, C4) → 11. Nœud commun des deux groupes : « Fractions : calculs »."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=ADD, r='addition et soustraction', t='Cours', m=[], ecrire=[
  "C5. Carte : additionner et soustraire des fractions (même dénominateur : on ajoute ou retranche les numérateurs, on garde le dénominateur ; un dénominateur multiple de l'autre : on réécrit l'autre fraction, 2/3 + 1/6 = 4/6 + 1/6 = 5/6 ; on n'ajoute jamais les dénominateurs ; un entier s'écrit en fraction, 2 = 6/3) — 6-135, 6-205",
  "C6. Vrai ou faux, 3 var. : « a/d + c/d = (a + c)/(d + d) » (faux, nombres tirés) ; « 2/3 + 1/6 = 4/6 + 1/6 » (vrai, nombres tirés) ; « n − c/d = (n × d − c)/d » (vrai, nombres tirés) ×2 — 6-135"],
  note="1 carte + 2 questions : le piège « on additionne les dénominateurs »."),
 dict(p=P2, g=ADD, r='addition et soustraction', t='Méthodes', m=[], ecrire=[
  "M3. « Pour calculer a/b ± c/d (d multiple de b), que faire d'abord ? » choix simple, 2 var. (somme, différence) : écrire a/b avec le dénominateur d (pièges : ajouter ou retrancher numérateurs et dénominateurs ; écrire c/d avec le dénominateur b ; ajouter les numérateurs sans rien changer), nombres tirés ×2 — 6-135, 6-205",
  "M4. « Pour calculer n − c/d, que faire d'abord ? » choix simple : écrire n sous la forme d'une fraction de dénominateur d (pièges : retrancher c à n ; retrancher c/d au dénominateur ; écrire n/1 − c/d = (n − c)/(1 − d)) ×1 — 6-205"],
  note="3 questions : la mise au même dénominateur, choisie avant de calculer."),
 dict(p=P2, g=ADD, r='addition et soustraction', t='Applications', m=[('58bbee5d', 3, [0, 1, 2]), ('c99be374', 1, [0]), ('ddf5d292', 2, [0, 1]), ('2ff6e717', 1)], ecrire=[],
  note="7 questions : même dénominateur, entier + fraction, segments bout à bout (58bbee5d), un dénominateur multiple de l'autre (c99be374 v1, ddf5d292 v2), même dénominateur en soustraction (ddf5d292 v1), entier − fraction (2ff6e717). Écartées : c99be374 v2 et ddf5d292 v3, dénominateurs quelconques (2/3 + 3/4), programme de 5e."),
 dict(p=P2, g=PB, r='Fractions : calculs', t='Méthodes', m=[], ecrire=[
  "M5. « Quel calcul répond à la question ? » choix simple, 3 var. : une part d'un tout (les 3/4 de 28 élèves → 3/4 × 28) ; deux parts réunies (2/5 en rouge, 1/10 en bleu → 2/5 + 1/10) ; ce qui reste (Inès dépense 1/3 de son argent → 1 − 1/3) (pièges : les deux autres calculs ; 28 ÷ 3/4), nombres tirés ×2 — 6-137",
  "M6. « Quel énoncé se résout par ce calcul ? » choix simple, 3 var. : a/b × n, a/b + c/d, 1 − a/b (pièges : énoncés des deux autres calculs ; un énoncé où il manque une donnée), nombres tirés ×2 — 6-138 (inventer un problème, sous forme de choix)"],
  note="4 questions : choisir l'opération, et dans l'autre sens relier un calcul à un énoncé (le point « inventer des problèmes » n'a aucun modèle, et ne se corrige pas en saisie)."),
 dict(p=P2, g=PB, r='Fractions : calculs', t='Problèmes', m=[('5cd25c2b', 5, [1, 2, 3, 4, 5])], ecrire=[],
  note="5 questions, 5cd25c2b v2 à v6 : demi-pensionnaires, argent dépensé, mur peint, élèves (3 cases), jardin. Écartée : v1 (parts 1/m et 1/n d'un gâteau, dénominateurs quelconques : 5e)."),
 dict(p=P2, g=None, r='Fractions : calculs', t='Bilan', m=[('58bbee5d', 1, [1]), ('c99be374', 1, [0]), ('ddf5d292', 1, [1]), ('2ff6e717', 1), ('5cd25c2b', 2, [1, 3])], ecrire=[],
  neufs=['C6', 'M3', 'M4', 'M5', 'M6'],
  note="6 de l'existant + les 5 neufs évaluables de la partie (C6, M3, M4, M5, M6) → 11. Nœud commun : « Fractions : calculs »."),
 # ── Partie 3 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P3, g=SENS, r='définition', t='Cours', m=[('f9e9637c', 1, [0])], ecrire=[
  "C7. Carte : un pourcentage (p % = p/100, « p sur 100 » ; 100 % = le tout ; 50 % = la moitié, 25 % = le quart, 10 % = le dixième ; exemple : 30 % des élèves = 30 élèves sur 100) — 6-105, 6-139",
  "C8. Vrai ou faux, 3 var. : « p % des élèves, c'est p élèves sur 100 » (vrai, p tiré) ; « 100 % des élèves, ce sont tous les élèves » (vrai) ; « 50 % = 1/50 » (faux) ×2 — 6-105"],
  note="1 carte + 3 questions. f9e9637c v1 (« p % signifie : sur 100 élèves, ? ») est un « À savoir » à phrase : en Cours."),
 dict(p=P3, g=SENS, r='définition', t='Applications', m=[('62590cd3', 1), ('8fd459da', 1, [0]), ('f9e9637c', 3, [1, 2, 4])], ecrire=[],
  note="5 questions : p % en fraction sur 100 (62590cd3) et l'inverse (8fd459da v1), « n sur 100 » en %, tous / la moitié / aucun, le complément à 100 % (f9e9637c v2, v3, v5)."),
 dict(p=P3, g=ECR, r='forme fractionnaire', t='Cours', m=[], ecrire=[
  "C9. Carte : un nombre, plusieurs écritures (0,25 = 25/100 = 1/4 = 25 % ; 0,5 = 1/2 = 50 % ; 0,75 = 3/4 = 75 % ; 0,1 = 1/10 = 10 % ; 1,5 = 3/2 = 1 + 1/2 = 150 % ; nombre mixte 2 + 3/10 = 2,3 ; écrire en % : multiplier par 100) — 6-106",
  "C10. Vrai ou faux, 3 var. : « 0,n = n % » (faux, n tiré) ; « 3/4 = 0,75 = 75 % » (vrai) ; « a + b/10 = a,b » (vrai, nombres tirés) ×2 — 6-106"],
  note="1 carte + 2 questions : les égalités que le BO veut automatiques (1/4 = 0,25, 3/2 = 1,5…) et le piège 0,3 = 3 %."),
 dict(p=P3, g=ECR, r='forme fractionnaire', t='Méthodes', m=[], ecrire=[
  "M7. « Pour écrire a/b en pourcentage (b diviseur de 100), que faire ? » choix simple : écrire une fraction égale de dénominateur 100 (pièges : mettre % après le numérateur ; diviser 100 par a ; ajouter 100 au numérateur), nombres tirés ×1 — 6-106",
  "M8. « Pour écrire un nombre décimal en pourcentage, que faire ? » choix simple : le multiplier par 100 (pièges : le diviser par 100 ; écrire % après lui ; le multiplier par 10) ×1 — 6-106"],
  note="2 questions : les deux passages vers le pourcentage."),
 dict(p=P3, g=ECR, r='forme fractionnaire', t='Applications', m=[('c1a83c8f', 1), ('000368e1', 1, [1]), ('5d7726eb', 1), ('8fd459da', 1, [1]), ('a153437d', 3, [0, 2, 4]), ('c178356b', 1, [0])], ecrire=[],
  note="8 questions : décimal en fraction simplifiée (c1a83c8f), compléter 0,75 = ?/4 (000368e1 v2), % en fraction simplifiée (5d7726eb), fraction en % par le dénominateur 100 (8fd459da v2), nombre mixte ↔ écriture décimale, fraction en nombre mixte, décimal en % (a153437d v1, v3, v5), tableau décimal / fraction / % (c178356b v1, 8 cases). Écartés : 81a64b0a et 000368e1 v1, doublons de c1a83c8f ; a2ae7206 (fraction décimale ↔ écriture décimale), automatisme du ch. 1."),
 dict(p=P3, g=APP, r='calculs de pourcentages', t='Cours', m=[], ecrire=[
  "C11. Carte : appliquer un pourcentage (p % de N = p/100 × N ; de tête : 50 % = la moitié, 25 % = le quart, 10 % = diviser par 10, 75 % = 3 quarts ; décomposer : 60 % = 50 % + 10 % ; une réduction de 20 % sur 30 € : on retire 20 % de 30 €) — 6-141",
  "C12. Vrai ou faux, 3 var. : « 10 % de N = N ÷ 10 » (vrai, N tiré) ; « p % de N = N − p » (faux, nombres tirés) ; « une réduction de 20 % sur 30 € : on paie 10 € » (faux, nombres tirés) ×2 — 6-141"],
  note="1 carte + 2 questions."),
 dict(p=P3, g=APP, r='calculs de pourcentages', t='Méthodes', m=[], ecrire=[
  "M9. « Pour calculer p % de N de tête, quel calcul ? » choix simple, 3 var. : 50 % → N ÷ 2 ; 25 % → N ÷ 4 ; 75 % → N ÷ 4 × 3 (pièges : N − p ; N ÷ p ; N × p), N tiré ×2 — 6-141"],
  note="2 questions : le pourcentage usuel reconnu comme une fraction."),
 dict(p=P3, g=APP, r='calculs de pourcentages', t='Applications', m=[('0e4284e3', 1), ('fc34853f', 1), ('892540a1', 1), ('625ef069', 1), ('ab9fa42c', 1), ('75b46e1c', 1), ('f2ffb9fd', 2, [0, 2]), ('f9e9637c', 1, [3])], ecrire=[],
  note="9 questions : 50 %, 10 % (résultat entier puis décimal), 25 %, 75 %, 20 à 40 % de N (six modèles d'une variation), 60 % en décomposant et une réduction (f2ffb9fd v1, v3), sucre d'un yaourt (f9e9637c v4). Écartée : f2ffb9fd v2 (90 %), doublon de v1."),
 dict(p=P3, g=PROP, r='calculs de pourcentages', t='Cours', m=[], ecrire=[
  "C13. Carte : exprimer une proportion en pourcentage (proportion = partie ÷ tout ; 12 élèves sur 50 = 12/50 = 24/100 = 24 % ; sur 200 : diviser par 2 ; « dans des cas simples » : le tout divise 100 ou est un multiple de 100) — 6-140",
  "C14. Vrai ou faux, 3 var. : « a sur d, c'est a % » (faux, d ≠ 100, nombres tirés) ; « 1 sur 4, c'est 25 % » (vrai) ; « k × 10 sur 1 000, c'est k % » (vrai, nombres tirés) ×2 — 6-140"],
  note="1 carte + 2 questions : le piège « 15 sur 25 = 15 % »."),
 dict(p=P3, g=PROP, r='calculs de pourcentages', t='Méthodes', m=[], ecrire=[
  "M10. « a élèves sur d (d diviseur de 100). Pour l'exprimer en pourcentage, que faire ? » choix simple : multiplier a et d par 100 ÷ d (pièges : écrire a % ; calculer d − a ; diviser a par 100), nombres tirés ×1 — 6-140"],
  note="1 question."),
 dict(p=P3, g=PROP, r='calculs de pourcentages', t='Applications', m=[('35754c24', 2), ('5c8a6da6', 2, [0, 1])], ecrire=[],
  note="4 questions : tout diviseur de 100 (35754c24, deux tirages), multiple de 100, sur 1 000 (5c8a6da6). Écarté : ade95ae4 (5e, n sur t quelconque)."),
 dict(p=P3, g=None, r='Pourcentages', t='Bilan', m=[('f9e9637c', 2, [1, 4]), ('62590cd3', 1), ('c1a83c8f', 1), ('8fd459da', 1, [1]), ('a153437d', 1, [4]), ('75b46e1c', 1), ('f2ffb9fd', 1, [2]), ('35754c24', 1), ('5c8a6da6', 1, [0])], ecrire=[],
  neufs=['C8', 'C10', 'M7', 'M8', 'C12', 'M9', 'C14', 'M10'],
  note="10 de l'existant + les 8 neufs évaluables de la partie → 18. Pas de nœud commun : « forme fractionnaire » est sous « Nombres et calculs › Décimaux : numération » ; recommandation : le bilan sous « Pourcentages » (comme le bilan 2 de la proportionnalité)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["CM1", "CM2"]).
PREPARATION = [
 dict(titre='Calculer avec des fractions au CM1 et au CM2', m=[('ef1ed0ce', 1, [0]), ('cf85bd1b', 1, [0]), ('c257a672', 1), ('13ccf7b1', 1, [0]), ('a14767bc', 1), ('1170d061', 1, [0])],
  note="6 questions : moitié, tiers d'une collection (ef1ed0ce v1, CM1), m/k d'une quantité (cf85bd1b v1), n × a/d (c257a672), somme et différence de même dénominateur (13ccf7b1 v1, a14767bc), dénominateurs multiples (1170d061 v1). Aucun modèle de pourcentage au CM (le BO les ouvre en 6e)."),
]

# Modèles publiés retenus sans erreur prévue sur une case (question:specs, variations depuis 0) : à compléter.
ERREURS_A_ECRIRE = {
 'c9c3a8a3 v0, v1': "p/q de n, entier et fraction",
 '0be55013 v0': "b/c de a·c",
 '8ffdbdb1 v0': "fraction × entier, écrit en produit",
 '9293eb9a v0, v1': "(b/c) × a·c, dans les deux ordres",
 '378aa770 v0, v1': "a/b × n, n × a/b",
 '53045ec4 v0': "échanger les facteurs",
 '5af91ef2 v0': "simplifier d'abord",
 '58bbee5d v0': "a/c + b/c",
 'c99be374 v0': "un dénominateur multiple de l'autre",
 'ddf5d292 v0, v1': "soustraction, même dénominateur et multiple",
 '2ff6e717 v0': "n − c/d",
 '5cd25c2b v1, v2, v3': "problèmes de fractions",
 'f9e9637c v0, v1, v2': "sens d'un pourcentage",
 '62590cd3 v0': "p % en fraction sur 100",
 '8fd459da v0': "a/100 en pourcentage",
 'c1a83c8f v0': "décimal en fraction simplifiée",
 '5d7726eb v0': "% en fraction simplifiée",
 '0e4284e3, fc34853f, 892540a1, 625ef069, ab9fa42c, 75b46e1c v0': "p % de N (six modèles)",
 '35754c24 v0': "proportion en %, tout diviseur de 100",
 '5c8a6da6 v0': "proportion en %, tout multiple de 100",
 'ef1ed0ce v0, cf85bd1b v0, c257a672 v0, 13ccf7b1 v0, a14767bc v0, 1170d061 v0': "Préparation (CM1, CM2)",
}

# Variations depuis 0 (les notes des séries comptent depuis 1, comme l'appli).
ECARTES = {
 '81a64b0a, 000368e1 v0': "décimal en fraction : doublons de c1a83c8f",
 'a2ae7206': "fraction décimale ↔ écriture décimale : automatisme du ch. 1 (Nombres décimaux)",
 'c99be374 v1, ddf5d292 v2': "dénominateurs quelconques (2/3 + 3/4) : 5e",
 '5cd25c2b v0': "parts 1/m et 1/n, dénominateurs quelconques : 5e",
 'f2ffb9fd v1': "90 % de N : doublon de v0 (60 %)",
 'ade95ae4, 950cfa36': "pourcentages de 5e (proportion quelconque, passer par 1 %)",
 '13c81b90, 92d75bb7, 845e4c44': "Méthodes de 3e (fraction du reste, fraction d'une fraction)",
 'acfdddb3, 884908d3, edb7fca8': "CM1-CM2 : couverts par la Préparation retenue",
}

if __name__ == '__main__':
  json.dump(dict(series=S, preparation=PREPARATION, ecartes=ECARTES, sans_erreur=ERREURS_A_ECRIRE),
            sys.stdout, ensure_ascii=False, indent=1)
