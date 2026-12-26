# Découpage et composition des séries de « Choisir la bonne écriture : développer et factoriser » (3e)
# m = (id8, quantité[, variations]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
# « completer » = modèles publiés repris sans erreur prévue sur les variations retenues : erreurs ajoutées dans le lot.
P1, P2, P3 = 'Développer et factoriser', 'Identités remarquables', 'Variables en programmation'
S = [
 dict(p=P1, g='Réduire une expression', r='Calcul littéral', t='Cours', m=[], ecrire=[
  "C1. Vrai ou faux, 4 var. : 3x × 2x = 6x (faux, 6x²) ; 2x + 3x = 5x² (faux) ; x × x × x = x³ (vrai) ; 4x × (−2) = −8x (vrai) ×2 — 3-012",
  "C2. Vrai ou faux, 3 var. : −(5 − 4x) = −5 + 4x (vrai) ; −(x + 3) = −x + 3 (faux) ; l'opposé de 2x − 7 est −2x + 7 (vrai) ×1 — 3-011"],
  note="3 questions. Aucun modèle de cours aujourd'hui."),
 dict(p=P1, g='Réduire une expression', r='Calcul littéral', t='Applications',
  m=[('c32ebff9', 3), ('843c3186', 1), ('93a5f7a9', 2, [18, 19]), ('77b82211', 2, [3, 4])], ecrire=[
  "A1. Simplifier un quotient à facteurs communs, 3 var. : 12x²/(4x) = 3x ; 6ab/(9a) = 2b/3 ; 15x/(10x²) = 3/(2x) ; case, erreurs prévues (3x² : x non simplifié ; 8x : soustraction ; 2b/3a : a laissé) ×2 — 3-012"],
  note="10 questions : enlever des parenthèses précédées de + ou de − puis réduire (c32ebff9), opposé d'une expression (843c3186), réduire un produit de monômes (93a5f7a9, variations 18 et 19 : x^g × bx et (m a^u b)(n b c^v) ; les 18 autres ne changent que l'ordre des signes), réduire une somme, « si c'est possible » (77b82211, 3e sans point, variations 3 et 4), et A1 : les « rapports » du point 3-012, qu'aucun modèle ne fait."),
 dict(p=P1, g='Double distributivité', r='développement', t='Cours', m=[], ecrire=[
  "C3. Carte « Développer » : développer = transformer un produit en somme ; k(a + b) = ka + kb ; (a + b)(c + d) = ac + ad + bc + bd, avec les quatre flèches ; un signe − devant un produit : garder des parenthèses — 3-013",
  "C4. Vrai ou faux, 4 var. : (x + 2)(x + 3) = x² + 6 (faux) ; (x + 2)(x + 3) = x² + 5x + 6 (vrai) ; développer (a + b)(c + d) donne 4 produits (vrai) ; 5 − (x + 1)(x + 2) = 5 − x² + 3x + 2 (faux) ×2 — 3-013"],
  note="1 carte + 2 questions."),
 dict(p=P1, g='Double distributivité', r='développement', t='Méthodes', m=[], ecrire=[
  "M1. « Pour développer (2x + 1)(x − 3), quels produits faut-il calculer ? » choix simple : 2x × x, 2x × (−3), 1 × x, 1 × (−3) (pièges : 2x × x et 1 × (−3) seulement ; 2x × 1 et x × (−3) ; 2x × (−3) et 1 × x) ; 2 var. ×1 — 3-013",
  "M2. « Pour développer 5 − (x + 2)(x − 1), par quoi commencer ? » choix simple : développer (x + 2)(x − 1) en gardant le résultat entre parenthèses (pièges : calculer 5 − x − 2 ; enlever les parenthèses de (x + 2) ; multiplier 5 par (x + 2)) ×1 — 3-013",
  "M3. Développer et réduire 2x − (x + 3)(x − 1) : 4 étapes à ranger (développer le produit entre parenthèses ; réduire dans les parenthèses ; enlever les parenthèses en changeant les signes ; réduire) ×1 — 3-013"],
  note="3 questions, aucune ne fait le calcul."),
 dict(p=P1, g='Double distributivité', r='développement', t='Applications',
  m=[('62528060', 2), ('1703620c', 2), ('8c291e87', 4)], ecrire=[],
  note="8 questions : développer avec un tableau (62528060, 2 var.), double produit (1703620c), puis k(ax + b)(cx + d), m ± produit, produit − produit (8c291e87, 4 var.)."),
 dict(p=P1, g='Factoriser', r='factorisation', t='Cours', m=[], ecrire=[
  "C5. Carte « Factoriser » : factoriser = transformer une somme en produit ; ka + kb = k(a + b) ; le facteur commun peut être une parenthèse : (x + 3)(2x − 1) + (x + 3)(x + 5) = (x + 3)[(2x − 1) + (x + 5)] ; (x + 3)² = (x + 3)(x + 3) ; (x + 3) = (x + 3) × 1 — 3-054",
  "C6. Vrai ou faux, 3 var. : factoriser transforme une somme en produit (vrai) ; 3(x + 1) + x(x + 1) = (x + 1)(3 + x) (vrai) ; (x + 2)(x − 1) + 4 se factorise par (x + 2) (faux) ×1 — 3-054"],
  note="1 carte + 1 question."),
 dict(p=P1, g='Factoriser', r='factorisation', t='Méthodes', m=[], ecrire=[
  "M4. « Quel est le facteur commun ? » choix simple, 3 var. : (x + 3)(2x − 1) + (x + 3)(x + 5) → x + 3 ; (2x − 1)² − (2x − 1)(x + 4) → 2x − 1 ; 5(x − 2) + x(x − 2) → x − 2 (pièges : x ; le facteur non commun ; le carré entier) ×2 — 3-054",
  "M5. Factoriser (x + 3)(2x − 1) − (x + 3)(x + 5) : 4 étapes à ranger (repérer le facteur commun ; l'écrire devant des crochets ; recopier les autres facteurs avec le signe −, en parenthèses ; réduire dans les crochets) ×1 — 3-054"],
  note="3 questions, sans calcul."),
 dict(p=P1, g='Factoriser', r='factorisation', t='Applications', m=[('dcaabf69', 5)], ecrire=[],
  note="5 questions : le seul modèle du point en a 7 variations, toutes différentes (somme, différence, facteur à droite, facteur au carré, facteur seul, c(ax + b) ± x(ax + b))."),
 dict(p=P1, g=None, r='Calcul littéral', t='Bilan',
  m=[('c32ebff9', 1), ('93a5f7a9', 1, [18, 19]), ('77b82211', 1, [3, 4]), ('62528060', 1), ('1703620c', 1), ('8c291e87', 1), ('dcaabf69', 2)], ecrire=[],
  note="8 de l'existant + les 10 neufs évaluables de la partie (C1, C2, A1, C4, M1, M2, M3, C6, M4, M5 ; cartes exclues) → 18."),
 dict(p=P2, g='Développer avec les identités remarquables', r='identités remarquables', t='Cours', m=[], ecrire=[
  "C7. Carte « Les trois identités remarquables » : (a + b)² = a² + 2ab + b² ; (a − b)² = a² − 2ab + b² ; (a + b)(a − b) = a² − b² ; lues dans les deux sens (développer → , ← factoriser) ; figure du carré de côté a + b — 3-016",
  "C8. Vrai ou faux, 4 var. : (a + b)² = a² + b² (faux) ; (x − 3)² = x² − 6x + 9 (vrai) ; (x + 5)(x − 5) = x² − 25 (vrai) ; (2x)² = 2x² (faux) ×2 — 3-016"],
  note="1 carte + 2 questions."),
 dict(p=P2, g='Développer avec les identités remarquables', r='identités remarquables', t='Méthodes', m=[], ecrire=[
  "M6. « Quelle identité pour développer… ? » choix simple, 3 var. : (3x − 2)² → (a − b)² avec a = 3x, b = 2 ; (x + 7)(x − 7) → (a + b)(a − b) ; (2x + 5)² → (a + b)² (pièges : l'identité voisine ; a = 3, b = 2 ; la double distributivité seule) ×2 — 3-016"],
  note="2 questions."),
 dict(p=P2, g='Développer avec les identités remarquables', r='identités remarquables', t='Applications',
  m=[('18e2afca', 4), ('32cf5766', 2), ('a6a6c491', 1)], ecrire=[],
  note="7 questions : (x ± n)², (ax ± b)², (b ± ax)² (18e2afca, 6 var.), (a + b)(a − b) avec des nombres (32cf5766) puis avec des lettres (a6a6c491)."),
 dict(p=P2, g='Factoriser avec les identités remarquables', r='identités remarquables', t='Méthodes', m=[], ecrire=[
  "M7. « Quelle identité pour factoriser… ? » choix simple, 3 var. : x² − 49 → a² − b² ; x² + 10x + 25 → a² + 2ab + b² ; 9x² − 12x + 4 → a² − 2ab + b² (pièges : l'identité voisine ; « aucune », facteur commun x) ×2 — 3-058",
  "M8. « x² + 6x + 4 se factorise-t-il avec une identité remarquable ? » choix simple : non, 4 = 2² mais 2 × x × 2 = 4x, pas 6x (pièges : oui, (x + 2)² ; oui, (x + 3)² ; oui, (x + 2)(x − 2)) ; 2 var. (x² − 6x + 4) ×1 — 3-058"],
  note="3 questions : reconnaître la forme, puis vérifier le double produit."),
 dict(p=P2, g='Factoriser avec les identités remarquables', r='identités remarquables', t='Applications',
  m=[('ff9bb2fb', 3), ('eef988e6', 4)], ecrire=[],
  note="7 questions : a² − b² avec des nombres, puis k(c² − a²) (ff9bb2fb, 3 var.), carrés de sommes et de différences, et le terme qui manque (eef988e6, 4 var.)."),
 dict(p=P2, g='Calculer astucieusement', r='identités remarquables', t='Problèmes',
  m=[('ea76da91', 3), ('b3f6aaf8', 2), ('bfbd40fc', 3)], ecrire=[
  "P1. Aire d'un carré agrandi, 2 var. : un carré de côté x cm ; on ajoute 3 cm à son côté ; de combien son aire augmente-t-elle ? (x + 3)² − x² = 6x + 9 ; ou on retire 2 cm : x² − (x − 2)² = 4x − 4 ; case ×2 — 3-016",
  "P2. Allée autour d'une pelouse, 2 var. : pelouse carrée de côté x m, allée de 2 m de large tout autour ; aire de l'allée (x + 4)² − x² ; l'écrire sous forme factorisée (4(2x + 4) ou (x + 4 − x)(x + 4 + x)) ; case ×2 — 3-058"],
  note="12 questions : 103², 99², 101 × 99 de tête (ea76da91, b3f6aaf8), programmes de calcul équivalents (bfbd40fc), et deux problèmes en contexte géométrique (P1, P2), qu'aucun modèle ne fait. Plus longue qu'une dizaine : la série est la seule où le calcul littéral sert à autre chose qu'à lui-même ; ou la couper (ea76da91 et b3f6aaf8 seuls, ×4)."),
 dict(p=P2, g=None, r='identités remarquables', t='Bilan',
  m=[('18e2afca', 2), ('32cf5766', 1), ('ff9bb2fb', 1), ('eef988e6', 2), ('ea76da91', 1), ('bfbd40fc', 1)], ecrire=[],
  note="8 de l'existant + les 6 neufs évaluables de la partie (C8, M6, M7, M8, P1, P2) → 14."),
 dict(p=P3, g=None, r='variables et affectation', t='Algorithmes',
  m=[('962da675', 3, [0, 1, 2]), ('dbab36af', 1, [0]), ('a0b27395', 1)], ecrire=[
  "G1. Programme Scratch → expression, 2 var. : « mettre y à x + 3 ; mettre y à y × y » → (x + 3)² ; « mettre y à x − 2 ; mettre z à x + 2 ; mettre y à y × z » → (x − 2)(x + 2) ; choix simple de l'expression (pièges : x² + 3 ; x + 3² ; x² + 9) puis case : la forme développée ×2 — 3-047"],
  note="7 questions : la variable informatique (3-047) reliée à la lettre de l'expression : faire tourner un programme à deux variables, prix × quantité + frais, échanger deux variables (962da675, variations 0 à 2 ; les 3 à 6 sont d'autres chapitres : Thalès, équations, produit nul, Pythagore), l'écrire en blocs (dbab36af v0), la spirale à deux variables (a0b27395), et G1. Partie à part : un bilan ne contient pas d'algorithme, et la notion n'est pas celle du calcul littéral."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4", "5"]).
PREPARATION = [
 dict(titre="Somme ou produit ?", m=[('ee9256c0', 3)],
  note="3 questions de 5e : la nature d'une expression (automatisme du BO de 3e) ; développer = produit → somme, factoriser = somme → produit."),
 dict(titre="Simple distributivité", m=[('54107079', 2, [16, 17]), ('32a81f6f', 1), ('d7f2568a', 1), ('dac2e771', 1)],
  note="5 questions de 4e : développer kx(ax + b) et c ± k(ax + b), développer k(a + b), factoriser ka + kb, puis a + abc (le facteur 1)."),
 dict(titre="Réduire une somme", m=[('378f7535', 2)],
  note="2 questions de 5e : regrouper les termes en x et les nombres."),
]

# Pour aller plus loin (question à David) : prolongement du BO « identité de Sophie Germain ».
PLUS_LOIN = dict(p=P2, g='Pour aller plus loin', r='identités remarquables', t='Problèmes', m=[], ecrire=[
  "S1. Identité de Sophie Germain, guidée : x⁴ + 4 = x⁴ + 4x² + 4 − 4x² ; reconnaître (x² + 2)² − (2x)² ; factoriser en (x² − 2x + 2)(x² + 2x + 2) ; 3 cases ; 2 var. (x⁴ + 4, x⁴ + 64 = (x² + 8)² − (4x)²) ×1 — 3-058"],
  note="1 question, hors bilan. Le BO la range dans les « mises en perspective historiques » ; Thalès et les puissances n'en avaient pas fait de série (repères historiques seulement) : celle-ci est un vrai calcul.")

# Modèles publiés repris sans erreur prévue (variations retenues) : erreurs prévues ajoutées dans le lot.
COMPLETER = {
 'c32ebff9': "variations 0 et 1 (enlever des parenthèses précédées de + ou de −)",
 '843c3186': "variation 0 (opposé de ax + b)",
 '1703620c': "variations 0 à 3 (double produit)",
 'dcaabf69': "variations 0 à 4 (facteur commun)",
 '18e2afca': "variations 0 à 4 ((x ± n)², (ax ± b)²)",
 '32cf5766': "variations 0 à 3 ((a + b)(a − b), nombres)",
 'a6a6c491': "variations 0 à 3 ((a + b)(a − b), lettres)",
 'ff9bb2fb': "variations 0 et 1 (a² − b²)",
 'bfbd40fc': "variation 1, case 2",
 '962da675': "variations 0 et 1 (valeurs finales, prix)",
}

ECARTES = {
 'aeb86af9': "opposé d'un monôme (3e) : trop simple, 843c3186 et c32ebff9 font l'opposé d'une somme",
 '9fefb94c': "double produit (3e) : doublon de 1703620c",
 'ff8082bd': "factoriser a² − c² (3e) : doublon de ff9bb2fb",
 '93a5f7a9': "variations 0 à 17 : produits de trois facteurs qui ne diffèrent que par l'ordre des signes (règle des signes de 4e) ; seules 18 et 19 retenues",
 '2120ce5f': "factoriser (4e) : facteur numérique, la Préparation en a deux",
 '11607586': "idem",
 '39c5bcfa': "plus grand facteur commun numérique (4e) : M4 le fait avec des parenthèses",
 '3abfcd7b': "idem",
 '610a25fb': "choisir la forme adaptée (2de) : f(x), équations ; chapitre 8 au plus tôt",
 'd1648508': "factoriser une expression du second degré (2de) : au-delà du « facteur apparent » de 3e",
 '34e569e7': "opposé d'une expression (2de) : 843c3186 et c32ebff9 en 3e",
 '43c4f21f': "démontrer avec le calcul littéral (4e) : bfbd40fc fait les programmes équivalents en 3e",
 '9a06de2e': "pairs et impairs (4e, automatisme de 3e) : sans lien avec développer et factoriser",
}
