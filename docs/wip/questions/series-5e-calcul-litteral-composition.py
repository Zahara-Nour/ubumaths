# Découpage et composition des séries de « Écrire une règle pour tous les nombres : le calcul littéral » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Lancer : python3 docs/wip/questions/series-5e-calcul-litteral-composition.py [--html <sortie>] → totaux (et intro HTML).
import html
import sys

P1, P2, P3 = 'Écrire et calculer une expression', 'Transformer une expression', 'Prouver avec des lettres'
G1, G2, G3 = 'Écrire une formule', "Calculer la valeur d’une expression", 'Tester une égalité'
G4, G5, G6, G7 = 'Somme ou produit', 'Réduire une expression', 'Développer', 'Factoriser'
G8 = 'Prouver ou réfuter'
CL, SUB, RED, DEV, FAC = 'Calcul littéral', 'substitution', 'réduction', 'développement', 'factorisation'
CARTES = {'5a9211c9'}
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g=G1, r=CL, t='Cours', m=[('eca43ba8', 3)], ecrire=[
  ('C1', 1, "Carte « Écrire une formule avec une lettre » : une lettre désigne un nombre quelconque ; 3 × n s’écrit 3n (le signe × se sous-entend devant une lettre ou une parenthèse) ; n × n = n² ; double 2n, triple 3n, moitié n/2, successeur n + 1, prédécesseur n − 1 ; formules de grandeurs : aire du rectangle L × l, périmètre du carré 4c — 5-034, 5-124"),
  ('C2', 3, "Vrai ou faux, 4 var. : « 3n veut dire 3 + n » (faux) ; « n × n = 2n » (faux : n²) ; « n + n + n = 3n » (vrai) ; « 5 × n s’écrit 5n » (vrai) — 5-034")],
  note="1 carte + 6 questions : la carte, puis lire une formule (eca43ba8 : 2n, 3n, n/2, n², n + 1, n − 1 ↔ les mots ; « À savoir » à choix, donc en Cours) et les pièges de l’écriture (C2)."),
 dict(p=P1, g=G1, r=CL, t='Applications', m=[('9815bed5', 4), ('61ffb696', 3)], ecrire=[
  ('A1', 2, "« Écrire une formule en deux temps », saisie, 3 var. : le triple du successeur de n, 3(n + 1) ; le double de n augmenté de 5, 2n + 5 ; le carré du successeur, (n + 1)². Erreurs : 3n + 1 (parenthèses oubliées), n + 1 × 3, 3 + n + 1 ; 2(n + 5) ; n + 1² — 5-034")],
  note="9 questions : écrire double, triple, moitié, carré, successeur, prédécesseur (9815bed5, ses 6 variations), périmètre et aire du carré, du rectangle, du triangle équilatéral (61ffb696, ses 5 variations), puis deux opérations à la suite (A1), où les parenthèses comptent."),
 dict(p=P1, g=G1, r=CL, t='Problèmes', m=[('050c8807', 1, [2])], ecrire=[
  ('P1', 2, "« Problème : écrire une formule en situation », saisie, 3 var. : n cahiers à a € plus b € de port (a n + b) ; l’âge de Léa dans k ans (n + k) ; périmètre d’un rectangle de largeur x et de longueur x + a (réduit, 4x + 2a). Erreurs : a + n + b, a n, (a + b) n ; k n, n − k ; x + x + a, 2x + 2a … — 5-034, 5-124"),
  ('P2', 2, "« Problème : la formule d’un motif », saisie, figure (motif d’allumettes ou de jetons, comme 39bafe0e), 2 var. : rangée de carrés d’allumettes, nombre d’allumettes à l’étape n (3n + 1) ; croix de jetons (4n + 1). Erreurs : 4n, 3n, n + 3 ; 5n, 4n, n + 4 — 5-034 (automatisme du BO : suite de motifs)")],
  note="5 questions en situation : l’aire de la maison (050c8807 v2, 4e : rectangle et toit, a × b + a × h ÷ 2 ; l’aire du triangle est vue au ch. 6), une formule de prix, d’âge, de périmètre (P1) et la formule d’un motif qui grandit (P2, automatisme du BO)."),
 dict(p=P1, g=G2, r=SUB, t='Cours', m=[], ecrire=[
  ('C3', 1, "Carte « Calculer une expression pour une valeur » : on remplace la lettre par le nombre et on rétablit le signe × ; pour x = 4, 3x = 3 × 4 = 12 (pas 34) ; on respecte les priorités : 2x² = 2 × 4² = 32 (le carré d’abord) ; (2x)² = 8² = 64 — 5-035, 5-033"),
  ('C4', 3, "Vrai ou faux, 4 var., nombres tirés : « pour x = 4, 3x = 34 » (faux) ; « pour x = 5, x² = 10 » (faux) ; « pour x = 5, 2x + 1 = 11 » (vrai) ; « pour x = 3, 4x² = 144 » (faux : 36) — 5-035, 5-033")],
  note="1 carte + 3 questions : le × à rétablir et le carré avant le produit, les deux erreurs les plus fréquentes."),
 dict(p=P1, g=G2, r=SUB, t='Méthodes', m=[], ecrire=[
  ('M1', 3, "« Méthode : calculer une expression pour une valeur », choix simple, 3 var. : pour calculer 5x pour x = 3, on écrit… 5 × 3 (pièges : 53, 5 + 3, 5³) ; pour 2x² pour x = 3, on commence par… 3² (pièges : 2 × 3, 23, 6²) ; pour 4 + 3x, on commence par… 3 × x (pièges : 4 + 3, de gauche à droite) — 5-035, 5-033")],
  note="3 questions sans calcul : ce qu’on écrit en remplaçant, puis par où commencer quand il y a un carré ou une somme."),
 dict(p=P1, g=G2, r=SUB, t='Applications', m=[('d0e52256', 2), ('6f196b0c', 3), ('027d1e21', 3), ('e1f18ff5', 1)], ecrire=[],
  note="9 questions : k x et k + x (d0e52256), a x + b, deux lettres (6f196b0c, ses 3 variations), avec un carré ou un cube (027d1e21, 5-033) et avec un décimal (e1f18ff5, 1 des 3). 11aa8848 écarté (redit d0e52256)."),
 dict(p=P1, g=G2, r=SUB, t='Algorithmes', m=[('4cf28652', 2), ('57bf8629', 2)], ecrire=[],
  note="4 questions par blocs : écrire une formule (4cf28652, 5-102 : a x + b, b(x + a), x² − a), puis un programme de calcul en étapes (57bf8629, 5-103)."),
 dict(p=P1, g=G2, r=SUB, t='Problèmes', m=[], ecrire=[
  ('P3', 3, "« Problème : utiliser une formule », saisie, 3 var. : prix d’une course de taxi 2x + 4 pour x km ; aire d’un carré c² pour c tiré ; nombre d’allumettes 3n + 1 à l’étape n (n tiré, 20 à 50). Erreurs : (2 + 4) × x, 2 + x + 4, 2 × (x + 4) ; 2 × c, c + c, 4 × c ; 3 + n + 1, 4 × n, 3 × (n + 1) — 5-035")],
  note="3 questions : calculer avec une formule donnée en situation (prix, aire, motif)."),
 dict(p=P1, g=G3, r=SUB, t='Cours', m=[], ecrire=[
  ('C5', 1, "Carte « Tester une égalité » : une égalité qui contient une lettre peut être vraie pour une valeur et fausse pour une autre ; pour la tester, on calcule chaque membre séparément avec la valeur, puis on compare ; exemple : 3x + 2 = 5x − 4 est vraie pour x = 3 (11 = 11), fausse pour x = 1 (5 ≠ 1) — 5-036"),
  ('C6', 2, "Vrai ou faux, 3 var. : « si une égalité est vraie pour x = 2, elle est vraie pour tout x » (faux) ; « 2x + 3 = 11 est vraie pour x = 4 » (vrai, nombres tirés) ; « pour tester, on calcule le membre de gauche seulement » (faux) — 5-036")],
  note="1 carte + 2 questions : ce que veut dire « vraie pour une valeur »."),
 dict(p=P1, g=G3, r=SUB, t='Méthodes', m=[], ecrire=[
  ('M2', 2, "« Méthode : tester une égalité », choix simple, 2 var. : pour savoir si 3x + 2 = 5x − 4 est vraie pour x = 3, on… calcule chaque membre avec x = 3 et on compare (pièges : on résout l’équation, on calcule seulement le membre de gauche, on remplace x seulement à gauche) ; elle est vraie pour x = 3 : est-elle vraie pour tout x ? on ne sait pas, il faut tester d’autres valeurs (pièges : oui, toujours ; non, jamais) — 5-036")],
  note="2 questions sans calcul : la démarche, et ce qu’une valeur ne prouve pas (prépare la partie 3)."),
 dict(p=P1, g=G3, r=SUB, t='Applications', m=[('13d31ece', 4), ('8263693b', 2)], ecrire=[],
  note="6 questions : vraie ou fausse pour une valeur (13d31ece, ses 4 variations : a x + b, a(x + b)), puis pour quelle valeur (8263693b, à choix). Ce sont des choix : pas d’erreur prévue à compléter."),
 dict(p=P1, g=None, r=CL, t='Bilan', m=[('eca43ba8', 1), ('9815bed5', 1), ('61ffb696', 1), ('d0e52256', 1), ('6f196b0c', 1), ('027d1e21', 1), ('13d31ece', 1)], ecrire=[
  ('C2', 1, ''), ('A1', 1, ''), ('P1', 1, ''), ('P2', 1, ''), ('C4', 1, ''), ('M1', 1, ''), ('P3', 1, ''), ('M2', 1, '')],
  note="15 questions, une par geste ; aucun programme (Algorithmes écartés). Notion : « Calcul littéral », nœud commun de « Calcul littéral » et « substitution »."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g=G4, r=CL, t='Cours', m=[], ecrire=[
  ('C7', 1, "Carte « Somme ou produit » : la dernière opération effectuée décide ; 3x + 2 est une somme (de 3x et de 2, ses termes) ; 3(x + 2) est un produit (de 3 et de x + 2, ses facteurs) ; 4 + 2(x + 1) est une somme — 5-037"),
  ('C8', 2, "Vrai ou faux, 3 var. : « 5(x + 1) est une somme parce qu’il y a un + » (faux) ; « 2x + 7 est une somme » (vrai) ; « (x + 3) × 4 est un produit » (vrai) — 5-037")],
  note="1 carte + 2 questions : la dernière opération, et le piège du signe + entre parenthèses."),
 dict(p=P2, g=G4, r=CL, t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Méthode : somme ou produit ? », choix simple, 2 var. : pour savoir si 4 + 2(x + 1) est une somme ou un produit, on cherche… la dernière opération effectuée (pièges : la première opération, le premier signe lu, s’il y a des parenthèses) ; dans 3(x + 2), la dernière opération est… la multiplication par 3 (pièges : l’addition, aucune) — 5-037")],
  note="2 questions sans calcul : la règle de la dernière opération."),
 dict(p=P2, g=G4, r=CL, t='Applications', m=[('ee9256c0', 5)], ecrire=[],
  note="5 questions : les 5 variations de ee9256c0 (a x + b, a(x + b), a + b x, a(x + b) + c, (x + a) × b). Choix : pas d’erreur prévue."),
 dict(p=P2, g=G5, r=RED, t='Cours', m=[], ecrire=[
  ('C9', 1, "Carte « Réduire une expression » : 3x + 5x = 8x (on additionne les nombres devant x) ; 3x + 5 ne se réduit pas ; x = 1x ; 2 × 3x = 6x ; x × x = x² ; on regroupe les termes en x et les nombres — 5-039"),
  ('C10', 3, "Vrai ou faux, 4 var., nombres tirés : « 3x + 2 = 5x » (faux) ; « x + x = x² » (faux : 2x) ; « 7x − x = 6x » (vrai) ; « 2x × 3 = 6x » (vrai) — 5-039")],
  note="1 carte + 3 questions : ce qui se réduit et ce qui ne se réduit pas."),
 dict(p=P2, g=G5, r=RED, t='Méthodes', m=[], ecrire=[
  ('M4', 2, "« Méthode : réduire une somme », choix simple, 2 var. : pour réduire 3x + 4 + 2x + 1, on… regroupe les termes en x d’une part, les nombres d’autre part (pièges : on additionne tout, 10x ; on calcule de gauche à droite, 7x + 2x + 1 ; on ne peut pas) ; pour réduire 4x − x, on pense à… x = 1x (pièges : x = 0, on ne peut pas) — 5-039")],
  note="2 questions sans calcul : regrouper, et le coefficient 1 caché."),
 dict(p=P2, g=G5, r=RED, t='Applications', m=[('9356e80e', 2), ('378f7535', 2), ('8af22815', 1), ('ac5d0413', 1), ('08a3f943', 2), ('7410800b', 1)], ecrire=[],
  note="9 questions : a x + b x et a x − b x (9356e80e), avec un nombre (378f7535), deux lettres (8af22815), coefficients relatifs (ac5d0413 : addition des relatifs, ch. 4), réduire un produit (08a3f943), x × x = x² (7410800b)."),
 dict(p=P2, g=G5, r=RED, t='Problèmes', m=[], ecrire=[
  ('P4', 2, "« Problème : réduire un périmètre », saisie, figure, 2 var. : triangle de côtés x, x + a, 2x (périmètre réduit 4x + a) ; rectangle de côtés 3x et x + b (8x + 2b). Erreurs : 3x + a (un x oublié), 4x + 2a, x + x + a + 2x non réduit… — 5-039, 5-124")],
  note="2 questions en situation : écrire puis réduire un périmètre."),
 dict(p=P2, g=G6, r=DEV, t='Cours', m=[], ecrire=[
  ('C11', 1, "Carte « Développer » : développer, c’est transformer un produit en somme ; k(a + b) = ka + kb, k(a − b) = ka − kb ; on multiplie k par chaque terme ; exemple 4(x + 3) = 4x + 12 ; on réduit ensuite si possible — 5-107"),
  ('C12', 3, "Vrai ou faux, 4 var., nombres tirés : « 3(x + 4) = 3x + 4 » (faux) ; « 5(x − 2) = 5x − 10 » (vrai) ; « développer transforme une somme en produit » (faux) ; « 2(x + 3) = 2x + 5 » (faux) — 5-107")],
  note="1 carte + 3 questions : la règle, et le second terme oublié."),
 dict(p=P2, g=G6, r=DEV, t='Méthodes', m=[], ecrire=[
  ('M5', 2, "« Méthode : développer », choix simple, 2 var. : pour développer 4(x + 3), on… multiplie 4 par x, puis 4 par 3, et on ajoute (pièges : 4 par x seulement ; on ajoute 4, x et 3 ; 4 × x × 3) ; pour développer 6(x − 2), le second terme est… − 6 × 2 (pièges : − 2, + 12, 6 − 2) — 5-107")],
  note="2 questions sans calcul : multiplier chaque terme, et le signe du second."),
 dict(p=P2, g=G6, r=DEV, t='Applications', m=[('d4679e2d', 4), ('2f556139', 2)], ecrire=[],
  note="6 questions : k(a x + b), k(a x − b), facteur devant ou derrière (d4679e2d, ses 8 variations) et facteur décimal (2f556139, 5-107)."),
 dict(p=P2, g=G6, r=DEV, t='Problèmes', m=[], ecrire=[
  ('P5', 2, "« Problème : calculer vite en développant », saisie, 2 var. : calcul mental 7 × 102 = 7 × 100 + 7 × 2 (deux cases : 700, 14, puis le total) ; aire d’un rectangle de largeur k et de longueur x + b, écrite développée (k x + k b). Erreurs : 7 × 100 + 2, 7 × 12 ; k x + b, k + x + b, x + k b — 5-107")],
  note="2 questions : à quoi sert développer (calcul mental, aire)."),
 dict(p=P2, g=G7, r=FAC, t='Cours', m=[], ecrire=[
  ('C13', 1, "Carte « Factoriser » : factoriser, c’est transformer une somme en produit ; ka + kb = k(a + b), ka − kb = k(a − b) ; on repère le facteur commun k ; exemple 5x + 15 = 5 × x + 5 × 3 = 5(x + 3) ; on vérifie en développant — 5-038"),
  ('C14', 2, "Vrai ou faux, 3 var. : « factoriser transforme une somme en produit » (vrai) ; « 4x + 4 × 7 = 4(x + 7) » (vrai, nombres tirés) ; « 3x + 3 = 3x » (faux : 3(x + 1)) — 5-038")],
  note="1 carte + 2 questions : la règle, et le 1 qui reste."),
 dict(p=P2, g=G7, r=FAC, t='Méthodes', m=[], ecrire=[
  ('M6', 2, "« Méthode : factoriser », choix simple, 2 var. : pour factoriser 6x + 6 × 4, on cherche d’abord… le facteur commun aux deux termes (pièges : le plus grand nombre, on additionne 6x et 24, on développe) ; pour vérifier une factorisation, on… développe le résultat (pièges : on remplace x par 0 seulement, on la refait) — 5-038")],
  note="2 questions sans calcul : chercher le facteur commun, vérifier en développant."),
 dict(p=P2, g=G7, r=FAC, t='Applications', m=[('e66089e0', 2), ('9231b54b', 3), ('1e68327e', 3)], ecrire=[],
  note="8 questions : trouver le facteur commun (e66089e0), factoriser k a + k b (9231b54b), factoriser par x puis réduire, a x + b x = (a + b)x (1e68327e : le lien avec la réduction)."),
 dict(p=P2, g=G7, r=FAC, t='Problèmes', m=[], ecrire=[
  ('P6', 2, "« Problème : calculer vite en factorisant », saisie, 2 var. : 37 × 8 + 37 × 2 = 37 × 10 (le total) ; k objets à a € et k objets à b €, a + b = 10 : prix total. Erreurs : 37 × 8 + 2, 37 + 10, 37 × 16 ; k × a + b, a + b, k + a + b — 5-038")],
  note="2 questions : à quoi sert factoriser (calcul mental, prix)."),
 dict(p=P2, g=None, r=CL, t='Bilan', m=[('ee9256c0', 1), ('9356e80e', 1), ('378f7535', 1), ('08a3f943', 1), ('d4679e2d', 2), ('e66089e0', 1), ('9231b54b', 1), ('1e68327e', 1)], ecrire=[
  ('C8', 1, ''), ('M3', 1, ''), ('C10', 1, ''), ('M4', 1, ''), ('P4', 1, ''), ('C12', 1, ''), ('M5', 1, ''), ('P5', 1, ''), ('C14', 1, ''), ('M6', 1, ''), ('P6', 1, '')],
  note="20 questions, au moins une par geste des quatre groupes ; aucun programme ni démonstration. Notion : « Calcul littéral », nœud commun de « réduction », « développement » et « factorisation »."),
 # ── Partie 3 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P3, g=G8, r=CL, t='Cours', m=[], ecrire=[
  ('C15', 1, "Carte « Prouver ou réfuter » : des exemples ne prouvent pas qu’une affirmation est toujours vraie ; un seul contre-exemple suffit à prouver qu’elle est fausse ; une conjecture est une affirmation qu’on croit vraie, pas encore prouvée ; pour prouver « pour tout nombre », on écrit avec une lettre et on transforme (réduire, développer, factoriser) — 5-040, 5-041, 5-042"),
  ('C16', 3, "Vrai ou faux, 4 var. : « vérifier sur trois exemples prouve qu’une affirmation est toujours vraie » (faux) ; « un seul contre-exemple suffit à prouver qu’une affirmation est fausse » (vrai) ; « une conjecture est une affirmation déjà prouvée » (faux) ; « 3n + 3 = 3(n + 1) prouve que 3n + 3 est un multiple de 3 » (vrai) — 5-040, 5-041")],
  note="1 carte + 3 questions : exemple, contre-exemple, conjecture, preuve."),
 dict(p=P3, g=G8, r=CL, t='Méthodes', m=[], ecrire=[
  ('M7', 3, "« Méthode : prouver ou réfuter », choix simple, 3 var. : pour prouver qu’une affirmation est fausse, on… cherche un contre-exemple (pièges : on l’essaie sur trois nombres, on écrit avec une lettre) ; pour prouver qu’elle est vraie pour tout nombre, on… écrit avec une lettre et on transforme (pièges : on l’essaie sur dix nombres, un contre-exemple) ; pour prouver qu’un programme de calcul donne toujours le double du nombre choisi, on… écrit le programme avec x et on réduit (pièges : on le lance avec 1, 2, 3 ; on dessine) — 5-040, 5-041")],
  note="3 questions sans calcul : quelle démarche pour quelle affirmation."),
 dict(p=P3, g=G8, r=CL, t='Démonstrations', m=[('43c4f21f', 4)], ecrire=[
  ('D1', 2, "« Prouver avec des lettres : étapes à ranger », bloc ranger, 2 var. : un programme de calcul (ajouter a, multiplier par 2, soustraire 2a) donne toujours le double : x → x + a → 2(x + a) → 2x + 2a − 2a = 2x ; la somme de trois entiers consécutifs est un multiple de 3 : n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1) — 5-040")],
  note="6 questions : démontrer par le calcul littéral (43c4f21f, 4e, ses 5 variations : trois consécutifs, programme réduit, deux pairs ; il ne demande que réduire et factoriser, gestes de 5e), puis ranger les étapes d’une preuve (D1). Point de démonstration du BO : 5-040."),
 dict(p=P3, g=G8, r=CL, t='Applications', m=[('c18da717', 4)], ecrire=[],
  note="4 questions : choisir un contre-exemple (c18da717, ses 6 variations ; choix, pas d’erreur prévue)."),
 dict(p=P3, g=G8, r=CL, t='Algorithmes', m=[], ecrire=[
  ('AL1', 2, "« Conjecturer avec un programme », choix simple, bloc scratch ou tableur, 2 var. : un programme de calcul et ses résultats pour 1, 2, 3, 4 (bloc tableur) → la conjecture (« le résultat est toujours le double du nombre choisi » ; pièges : toujours pair, toujours 2 de plus, la suite des résultats) ; même chose pour « le résultat est toujours égal au nombre choisi plus 5 » — 5-042, intent algorithm")],
  note="2 questions : formuler une conjecture à partir d’un programme ou d’un tableur (5-042). Seul modèle du point ; hors bilan."),
 dict(p=P3, g=G8, r=CL, t='Problèmes', m=[], ecrire=[
  ('P7', 2, "« Problème : deux programmes de calcul », saisie, 2 var. : programme A (ajouter a, multiplier par k, soustraire k a) écrit avec x et réduit : k x ; programme B (ajouter a, puis multiplier par 3) écrit avec x et développé, 3x + 3a, pour le comparer au programme C (tripler, puis ajouter 3a). Erreurs : k x + k a (soustraction oubliée), x + a k − k a, k x − a ; 3x + a, x + 3a, 3 + x + a — 5-040")],
  note="2 questions : prouver qu’un programme donne toujours le même résultat qu’un autre."),
 dict(p=P3, g=None, r=CL, t='Bilan', m=[('c18da717', 1)], ecrire=[('C16', 1, ''), ('M7', 1, ''), ('P7', 1, '')],
  note="4 questions ; ni la série Démonstrations ni la série Algorithmes (règle du bilan). Notion : « Calcul littéral »."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["6", "CM2"]).
PREPARATION = [
 dict(titre='Formules, distributivité et motifs avant la 5e',
  m=[('6aef6255', 1, [0]), ('0d55c1de', 1, [0]), ('533bb8d0', 1, [0]), ('26d4c7c5', 1), ('98f54315', 1, [1]), ('5a9211c9', 1), ('3ffa86cd', 1), ('39bafe0e', 1, [0])],
  note="1 carte + 7 questions : les formules d’aire et de périmètre du rectangle et du carré écrites avec des lettres (6e), la distributivité en calcul mental (CM2, 6e), un programme de calcul (CM2), le motif évolutif (carte de 6e, étape n en CM2, régularité en 6e)."),
]

ECARTES = {
 '11aa8848 (5e)': "k x et k + x : redit d0e52256",
 '554496dd (4e)': "substitution d’une valeur négative dans un produit : multiplication des relatifs, 4e",
 '9a06de2e (4e)': "pairs et impairs (2n, 2n + 1) : le chapitre de 4e les prend ; c18da717 et 43c4f21f suffisent ici",
 '43c4f21f (4e), autres variations': "aucune écartée : ses 5 variations sont des gestes de 5e (réduire, factoriser)",
 '050c8807 (4e) v0, v1, v3, v4': "aire du triangle en formule : la variation de la maison (v2) suffit ; le reste est au ch. 6 et en 4e",
 '091c2784, 55615796, 6bf5ca7e (5e)': "programmes de calcul en nombres : ch. 1 (priorités)",
 '8dc65371 (5e)': "quelle expression donne l’aire (carrés) : ch. 10",
 'Modèles de 2de, 3e, 1re spé des mêmes nœuds': "identités remarquables, double distributivité, quotients : hors 5e",
 '4e (brouillons du chantier series-4e-calcul-litteral)': "brouillons, et de 4e : non repris",
}

# Modèles publiés repris sans erreur prévue (à compléter dans le lot) : variations à saisie retenues.
SANS_ERREUR = {'9815bed5': 'v0–v5', '61ffb696': 'v0–v4', 'd0e52256': 'v0–v3', '6f196b0c': 'v0–v2',
               '027d1e21': 'v0–v3', 'e1f18ff5': 'v0–v2', '9356e80e': 'v0, v1', '378f7535': 'v0–v5',
               '8af22815': 'v0–v2', 'ac5d0413': 'v0', '08a3f943': 'v0–v5', '7410800b': 'v0, v1',
               'd4679e2d': 'v0–v7', '2f556139': 'v0–v3', 'e66089e0': 'v0–v5', '9231b54b': 'v0–v5',
               '1e68327e': 'v0–v5 (3 cases)'}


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
