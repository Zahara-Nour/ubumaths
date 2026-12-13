# Découpage et composition des séries de « Prévoir avant de calculer : opérations sur les décimaux » (6e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = le groupe est le nœud).
P1, P2, P3, P4 = 'Additionner et soustraire', 'Multiplier', 'Contrôler et résoudre', 'Programmes de calcul'
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Additionner et soustraire', r='Décimaux : calculs', t='Cours', m=[], ecrire=[
  "C1. Carte : poser une addition ou une soustraction de décimaux (virgules alignées, chiffres de même rang en colonne, zéros ajoutés à droite, virgule du résultat sous les autres) — 6-114",
  "C2. Vrai ou faux, 3 var. : « pour poser 12,7 + 3,85, on aligne les derniers chiffres » (faux) ; « pour calculer 15 − 3,6, on peut écrire 15 sous la forme 15,0 » (vrai) ; « 4,5 + 2,8 = 6,13 » (faux, 7,3), nombres tirés ×2 — 6-198"],
  note="1 carte + 2 questions, sur les deux erreurs classiques (aligner à droite, additionner les parties séparément)."),
 dict(p=P1, g='Additionner et soustraire', r='Décimaux : calculs', t='Méthodes', m=[('51c8a618', 1), ('5ae38a8a', 1)], ecrire=[
  "M1. Calculer 3,7 + 5,8 + 6,3 astucieusement : quels nombres regrouper d'abord ? ceux dont la somme est un entier (3,7 et 6,3) (pièges : les deux premiers ; les deux plus grands) (choix simple, 2 var. : 3 et 4 termes) ×1 — 6-114",
  "M2. Calculer 24,6 + 1,9 de tête : que faire ? ajouter 2 puis retirer 0,1 (pièges : ajouter 2 puis ajouter 0,1 ; ajouter 1 puis 9) (choix simple, 2 var. : + 1,9 et − 1,9) ×2 — 6-198"],
  note="5 questions sans calcul : reconnaître une opération bien posée (virgules alignées), choisir un regroupement ou une compensation."),
 dict(p=P1, g='Additionner et soustraire', r='Décimaux : calculs', t='Applications', m=[('b586bdf8', 2), ('4b0b03b7', 2), ('7d57fb3b', 1), ('6a16303a', 1), ('e69cfdc9', 1), ('01bdf786', 1), ('0a93ac99', 1), ('6adcd053', 1), ('85c1b573', 1), ('a2ba4759', 1)], ecrire=[],
  note="12 questions, tous de 6e : sommes et différences de longueurs différentes (12,7 + 3,85 ; 10 − 3,6), avec retenues, posées dans la grille (addition, soustraction par cassage), regroupements, compensation (+ 0,9, − 1,9)."),
 dict(p=P1, g=None, r='Décimaux : calculs', t='Bilan', m=[('51c8a618', 1), ('5ae38a8a', 1), ('b586bdf8', 1), ('4b0b03b7', 1), ('7d57fb3b', 1), ('e69cfdc9', 1), ('01bdf786', 1), ('6adcd053', 1), ('85c1b573', 1)], ecrire=[],
  note="9 de l'existant + les 3 neufs évaluables de la partie (C2, M1, M2) → 12."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Multiplier par 0,1 ; 0,01 ; 0,001', r='Décimaux : calculs', t='Cours', m=[('e3d87166', 1, [0])], ecrire=[
  "C3. Carte : multiplier par 0,1 ; 0,01 ; 0,001, c'est diviser par 10 ; 100 ; 1 000 : chaque chiffre recule de 1, 2, 3 rangs (tableau des rangs, 45,6 × 0,01 = 0,456) — 6-116",
  "C4. Vrai ou faux, 3 var. : « multiplier par 0,1 rend un nombre plus grand » (faux) ; « 45 × 0,01 = 0,45 » (vrai) ; « 3,2 × 0,1 = 3,02 » (faux), nombres tirés ×2 — 6-115"],
  note="1 carte + 3 questions. e3d87166 variation 1 (« multiplier par 0,1, c'est… », choix) : un « À savoir » à choix, donc en Cours."),
 dict(p=P2, g='Multiplier par 0,1 ; 0,01 ; 0,001', r='Décimaux : calculs', t='Méthodes', m=[], ecrire=[
  "M3. Calculer 34,5 × 0,01 : que faire ? reculer chaque chiffre de 2 rangs, comme pour diviser par 100 (pièges : avancer de 2 rangs ; ajouter deux zéros ; écrire 0,01 devant) (choix simple, 2 var. : × 0,01 et × 0,001) ×2 — 6-115"],
  note="2 questions."),
 dict(p=P2, g='Multiplier par 0,1 ; 0,01 ; 0,001', r='Décimaux : calculs', t='Applications', m=[('d3348c15', 1), ('7c1f54d2', 1), ('bac3e110', 1), ('4a097db2', 1), ('e1b540fa', 1), ('44d352a2', 2), ('e3d87166', 2, [1, 2, 3])], ecrire=[],
  note="9 questions : × 0,1 d'un entier et d'un décimal, × 0,01, × 0,001, compléter le facteur ou le produit, × 0,1 ↔ ÷ 10 (variations 2 à 4 de e3d87166)."),
 dict(p=P2, g='Produit de deux décimaux', r='multiplication', t='Cours', m=[], ecrire=[
  "C5. Carte : multiplier deux décimaux (multiplier sans les virgules, puis le produit a autant de chiffres après la virgule que les deux facteurs ensemble ; on n'aligne pas les virgules ; 2,3 × 1,4 = 3,22, l'aire d'un rectangle de 2,3 m sur 1,4 m) — 6-118",
  "C6. Vrai ou faux, 4 var. : « un produit est toujours plus grand que ses facteurs » (faux : 8 × 0,5) ; « 0,2 × 0,3 = 0,6 » (faux, 0,06) ; « 2,5 × 4 = 4 × 2,5 » (vrai) ; « pour poser 3,2 × 1,5, on aligne les virgules » (faux) ×3 — 6-117"],
  note="1 carte + 3 questions : le BO demande de dépasser « multiplier, c'est agrandir » (addition itérée)."),
 dict(p=P2, g='Produit de deux décimaux', r='multiplication', t='Méthodes', m=[], ecrire=[
  "M4. Calculer 2,4 × 1,35 : étapes à ranger (calculer 24 × 135 = 3 240 ; compter les chiffres après la virgule, 1 + 2 = 3 ; placer la virgule, 3,240 ; contrôler : 2 × 1 = 2, proche de 3,24), nombres tirés ×1 — 6-118"],
  note="1 question ; 33ff7000 (nombre de chiffres après la virgule sans calculer) reste en Applications : on y répond par un nombre."),
 dict(p=P2, g='Produit de deux décimaux', r='multiplication', t='Applications', m=[('f5651c7d', 1), ('814a46a9', 1), ('3c40e59b', 1), ('ddbce820', 2), ('571ca739', 1), ('6268eb21', 1), ('33ff7000', 2), ('a29bf7c7', 1)], ecrire=[],
  note="10 questions : le sens par l'aire et les conversions (dm → cm), entier × décimal, décimal × décimal (dont deux < 1), produit déduit d'un produit connu, placer la virgule, dernier chiffre et nombre de décimales sans calculer, multiplication posée dans la grille."),
 dict(p=P2, g='Calculer astucieusement', r='multiplication', t='Méthodes', m=[], ecrire=[
  "M5. Calculer 0,25 × 7,3 × 4 astucieusement : que faire d'abord ? 0,25 × 4 = 1 (pièges : de gauche à droite ; 7,3 × 4) (choix simple, 3 var. : 0,5 × 2, 0,25 × 4, 2,5 × 4) ×2 — 6-118"],
  note="2 questions : le BO demande d'expliciter commutativité et associativité, même sans les nommer."),
 dict(p=P2, g='Calculer astucieusement', r='multiplication', t='Applications', m=[('9826af8b', 1), ('4b543657', 1), ('918598f5', 1), ('341cdac0', 1), ('04586513', 1), ('e8db6091', 1), ('7607426e', 1)], ecrire=[],
  note="7 questions : regrouper deux facteurs dont le produit est 10 ou 100, × 0,5 (entier, décimal), × 1,5, × 2,5."),
 dict(p=P2, g=None, r='Décimaux : calculs', t='Bilan', m=[('e3d87166', 1, [1, 2, 3]), ('d3348c15', 1), ('bac3e110', 1), ('44d352a2', 1), ('f5651c7d', 1), ('ddbce820', 1), ('571ca739', 1), ('6268eb21', 1), ('33ff7000', 1), ('4b543657', 1), ('04586513', 1)], ecrire=[],
  note="11 de l'existant + les 5 neufs évaluables de la partie (C4, M3, C6, M4, M5) → 16."),
 # ── Partie 3 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P3, g='Ordres de grandeur', r='arrondis et ordres de grandeur', t='Méthodes', m=[], ecrire=[
  "M6. Pour contrôler 38,7 × 5,2, par quel calcul le remplacer ? 40 × 5 (pièges : 30 × 5 ; 387 × 52 ; 38 × 5,2) (choix simple, 2 var. : produit, somme) ×1 — 6-119",
  "M7. Léo trouve 38,7 × 5,2 = 20,124 : que penser ? c'est faux, le produit est proche de 40 × 5 = 200 (pièges : c'est juste, il y a 3 chiffres après la virgule ; on ne peut pas savoir sans poser) (choix simple, 2 var.) ×2 — 6-119"],
  note="3 questions : le BO demande le « recours systématique » à l'ordre de grandeur."),
 dict(p=P3, g='Ordres de grandeur', r='arrondis et ordres de grandeur', t='Applications', m=[('7deff4e0', 5)], ecrire=[],
  note="5 questions sur les 6 variations : bon résultat d'un produit ou d'une somme (virgule déplacée), ordre de grandeur d'un produit, arrondis puis produit, en contexte (verger, salle, bouteilles)."),
 dict(p=P3, g='Résoudre des problèmes', r='multiplication', t='Méthodes', m=[('60ad8893', 2)], ecrire=[
  "M8. Choisir l'opération : « Le kilogramme de pommes coûte 2,40 €. Léa en achète 1,5 kg. Que calcule-t-on ? » 2,40 × 1,5 (pièges : 2,40 + 1,5 ; 2,40 ÷ 1,5 ; 2,40 − 1,5) (choix simple, 3 var. : prix au kilo × masse, aire d'un rectangle, prix au litre × volume) ×2 — 6-120"],
  note="4 questions sans calcul : choisir l'opération (au-delà de « multiplier, c'est répéter »), trier les données utiles (60ad8893, 6e/5e)."),
 dict(p=P3, g='Résoudre des problèmes', r='multiplication', t='Problèmes', m=[('32b7a9bc', 4), ('7dcb0da1', 2), ('2aae946c', 2)], ecrire=[],
  note="8 questions : produits en contexte (prix au kilo, essence, masse < 1 kg), problèmes à plusieurs étapes, données inutiles (2aae946c, 6e/5e)."),
 dict(p=P3, g=None, r='Nombres et calculs', t='Bilan', m=[('7deff4e0', 2), ('60ad8893', 1), ('32b7a9bc', 2), ('7dcb0da1', 1), ('2aae946c', 1)], ecrire=[],
  note="7 de l'existant + les 3 neufs de la partie (M6, M7, M8) → 10. Notion = la branche : « ordres de grandeur » est sous « Décimaux : numération », « multiplication » sous « Décimaux : calculs »."),
 # ── Partie 4 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P4, g='Programmes de calcul', r='Préalgorithmique', t='Algorithmes', m=[('4aa51892', 2), ('f1295102', 3), ('befab91c', 3)], ecrire=[],
  note="8 questions : identifier une instruction (Scratch, dont entrée et sortie), exécuter un programme de calcul (à la main, Scratch, nombre décimal), écrire un programme pour un résultat donné (blocs). Pas de bilan (un bilan ne contient pas de programme). Robot (4cdf6959) et lutin (363058b7), rangés sous 6-195 : laissés au ch. 6 (chemin, angles)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["CM2"]).
PREPARATION = [
 dict(titre='Calculer avec les décimaux au CM2', m=[('ff3ee576', 1), ('eca617ae', 1), ('819df2a9', 2), ('34bfa4b1', 1), ('0fad085e', 1), ('4643ed4a', 1)],
  note="7 questions de CM2 : somme avec retenues, retirer des unités d'un rang, × 10, 100, 1 000 (819df2a9, CM2 et 6e), multiplication posée décimal × entier, × 5, multiples de 10 (pour les ordres de grandeur)."),
]

ECARTES = {
 '4cdf6959': "robot sur quadrillage (6-195) : un chemin, mieux au ch. 6 (6-197, tourner)",
 '363058b7': "tracé du lutin (6-195) : idem",
 '08bbf1c6': "regroupements à 4 termes : 0a93ac99 (3 termes) et 6adcd053 suffisent",
 '819df2a9': "× 10, 100, 1 000 (automatisme du BO, CM2 et 6e) : en Préparation, pas dans le bloc",
 'f73f7bba / 8f2aff1d': "ajouter des unités d'un rang (CM2) : b586bdf8 fait plus en 6e",
 '7b0b17fd': "double d'un décimal (CM2) : 0fad085e (× 5) suffit",
 '98f54315': "programme de calcul (CM2) : f1295102 le fait en 6e",
}
