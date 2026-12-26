# Découpage et composition des séries de « Choisir la bonne écriture : le calcul algébrique » (2de)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
P1, P2 = 'Puissances et racines carrées', 'Calcul littéral'
S = [
 # ── Partie 1 ──────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Règles de calcul sur les puissances', r='Puissances : calculs', t='Cours',
  m=[('3ec2075b', 1), ('50c3bc2f', 1), ('31f959ed', 2), ('97ca2ef8', 1), ('f6d63dfa', 2)], ecrire=[],
  note="7 questions, toutes de l'existant : carte des règles (3e), produit ou quotient de deux puissances (3e), vrai/faux sur les règles et sur les exposants négatifs (3e), signe d'une puissance de base négative (2de, (−a)ⁿ, −aⁿ, (−a)⁻ⁿ). Le point 2-260 reprend les règles du cycle 4 : aucun Cours de 2de n'est nécessaire."),
 dict(p=P1, g='Règles de calcul sur les puissances', r='Puissances : calculs', t='Méthodes',
  m=[('78029184', 2), ('69b33e85', 1), ('58e55361', 1)], ecrire=[
  "Quelle démarche ? écrire 8ⁿ × 4ⁿ⁺¹ comme une puissance de 2 → écrire 8 = 2³ et 4 = 2², puis les règles ; comparer 2³⁰ et 3²⁰ → les écrire avec le même exposant 10 ; 3ⁿ⁺² − 3ⁿ → factoriser par 3ⁿ ; 2ᵖ + 2ᵖ → 2 × 2ᵖ = 2ᵖ⁺¹ (pièges : ajouter les exposants d'une somme, multiplier les bases, calculer à la calculatrice) (choix simple, 4 var.) ×2 — 2-270"],
  note="~6 questions : quelle règle (3e), ranger les étapes (3e), regrouper un produit de même exposant (3e) ; le neuf ajoute ce qui est propre à la 2de : changer de base, factoriser une puissance (« bases cachées », énigmes)."),
 dict(p=P1, g='Règles de calcul sur les puissances', r='Puissances : calculs', t='Applications',
  m=[('8fb1a23a', 2), ('747d5773', 1), ('634b55b8', 2), ('04b1cc7f', 1), ('73514cdb', 1), ('777c5d31', 2, [2, 3, 4, 5]), ('fa0dd978', 1)], ecrire=[],
  note="10 questions : valeur de (−a)ⁿ, a⁻ⁿ, a⁰ ; écrire un nombre comme une puissance ; une seule puissance ; puissance d'un produit, d'un quotient ; réduire avec des exposants littéraux (n) ; bases cachées. 777c5d31 sans v0 et v1 (pas d'erreur prévue, et déjà couverts par 04b1cc7f)."),
 dict(p=P1, g='Puissances de 10 et écriture scientifique', r='Puissances : calculs', t='Applications',
  m=[('0369c9ac', 3), ('a80f1a52', 2), ('204ac445', 2)], ecrire=[],
  note="7 questions : calculer avec des puissances de 10 (dont la pile de feuilles), écriture scientifique, préfixes (kilo, milli, micro, nano, méga, giga). Groupe à part : c'est l'outil des sciences, le point 2-270."),
 dict(p=P1, g='Première puissance qui dépasse un seuil', r='boucle non bornée', t='Algorithmes',
  m=[('bcc687bb', 3), ('3cacefc5', 1, [1])], ecrire=[],
  note="4 questions : l'exemple d'algorithme du BO (2-283) : lire, compléter la condition du while, seuil inférieur avec 0,5ⁿ ; capital qui double (3cacefc5, sa seule variation sur les puissances). Exécuter puis compléter : une progression."),
 dict(p=P1, g='Racines carrées', r='Racines carrées : calculs', t='Cours',
  m=[('0d2edda7', 2), ('516273a4', 2)], ecrire=[
  "Carte « Racines carrées : règles de calcul » : √a défini pour a ⩾ 0, positif ; (√a)² = a ; √(a²) = |a| ; √(ab) = √a × √b et √(a/b) = √a / √b pour a, b positifs ; en général √(a + b) ≠ √a + √b (√9 + 16 = 5, √9 + √16 = 7) — 2-261, 2-423"],
  note="5 questions : la carte, vrai/faux racines et opérations, une racine existe-t-elle ? (choix, en Cours)."),
 dict(p=P1, g='Racines carrées', r='Racines carrées : calculs', t='Méthodes', m=[], ecrire=[
  "Quelle démarche ? réduire √72 → chercher le plus grand carré parfait qui divise 72 (36) ; écrire 5/√3 sans racine au dénominateur → multiplier numérateur et dénominateur par √3 ; 1/(√5 − 2) → multiplier par √5 + 2 ; √((x − 3)²) avec x < 3 → c'est |x − 3| = 3 − x (pièges : √72 = √70 + √2, multiplier seulement le dénominateur, √((x − 3)²) = x − 3 toujours) (choix simple, 4 var.) ×3 — 2-271"],
  note="~3 questions, sans calcul : la démarche des quatre techniques de la série d'Applications."),
 dict(p=P1, g='Racines carrées', r='Racines carrées : calculs', t='Applications',
  m=[('4c79b893', 2), ('5ddd58db', 1), ('37ef27bc', 2), ('b1e27739', 1), ('f57c0a5a', 1), ('db1834a6', 2), ('96ede34c', 2), ('498d6d3e', 1)], ecrire=[],
  note="12 questions : (√a)², p√a × q√a ; racine d'un carré parfait ; √(a²) = |a| (2-423) ; réduire a√b ; développer avec des racines ; rationaliser ; deux expressions égales ? Une question de plus qu'une dizaine : chaque technique du BO y est une fois."),
 dict(p=P1, g='Racines carrées', r='Racines carrées : calculs', t='Démonstrations',
  m=[('efd6bdb4', 3)], ecrire=[],
  note="3 questions : la démonstration du BO √(ab) = √a √b (2-282) : compléter le calcul, pourquoi les deux nombres sont positifs, ranger les étapes."),
 dict(p=P1, g=None, r='Nombres et calculs', t='Bilan',
  m=[('31f959ed', 1), ('f6d63dfa', 1), ('78029184', 1), ('8fb1a23a', 1), ('634b55b8', 1), ('04b1cc7f', 1), ('73514cdb', 1), ('777c5d31', 1, [2, 3, 4, 5]), ('fa0dd978', 1), ('0369c9ac', 1), ('a80f1a52', 1),
     ('0d2edda7', 1), ('516273a4', 1), ('4c79b893', 1), ('37ef27bc', 1), ('b1e27739', 1), ('db1834a6', 1), ('96ede34c', 1)], ecrire=[],
  note="18 de l'existant + les 2 Méthodes neuves → ~20. Ni Python (bcc687bb), ni démonstration (efd6bdb4). Rangé sous « Nombres et calculs », nœud commun à « Puissances : calculs » et « Racines carrées : calculs »."),
 # ── Partie 2 ──────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Développer et réduire', r='Calcul littéral', t='Cours',
  m=[('f44a9209', 1, [2]), ('f5cc8558', 1, [2])], ecrire=[
  "Carte « Identités remarquables » : (a + b)², (a − b)², (a + b)(a − b), dans les deux sens ; (a + b + c)² = a² + b² + c² + 2ab + 2ac + 2bc ; (a + b)³ = a³ + 3a²b + 3ab² + b³ ; (−a − b)² = (a + b)² — 2-262, 2-284, 2-285",
  "Vrai ou faux : « (a + b)² = a² + b² », « (a − b)² = (b − a)² », « −(x + 2)² = −x² − 4x − 4 », « (2x)³ = 6x³ », « (a + b + c)² a six termes une fois développé et réduit » (vrai/faux, 5 var.) ×2 — 2-262"],
  note="4 questions : la carte, deux vrai/faux, « qu'a-t-il oublié dans (a + b + c)² ? » et « que vaut (a − b)³ ? » (choix de f44a9209 et f5cc8558, en Cours)."),
 dict(p=P2, g='Développer et réduire', r='Calcul littéral', t='Applications',
  m=[('34e569e7', 1, [3, 4]), ('36a37542', 2, [4, 5, 6, 7]), ('a1f649aa', 2), ('9c51a729', 2), ('f44a9209', 1, [0, 1]), ('f5cc8558', 1, [0, 1])], ecrire=[],
  note="9 questions : opposé d'une expression ; calcul multiplicatif (automatisme 2-489 : 0/p, a × b/c, inverse du double) ; identités avec coefficients négatifs ou fractions ; somme de produits et de carrés ; (a + b + c)² ; (a + b)³. Les « Développer (a ± b)² » de 2de (sans erreur prévue) laissés : a1f649aa les couvre."),
 dict(p=P2, g='Factoriser', r='Calcul littéral', t='Méthodes', m=[], ecrire=[
  "Quelle démarche pour factoriser ? x² − 49 → a² − b² ; (2x + 1)² − 9 → a² − b² avec a = 2x + 1 ; 3x² + 6x → facteur commun 3x ; (x + 1)(x − 2) + 3x(x + 1) → facteur commun (x + 1) ; x² + 1 → pas factorisable avec ces outils (pièges : facteur commun x seul, développer d'abord, (a − b)² pour une différence de carrés) (choix simple, 5 var.) ×3 — 2-262"],
  note="~3 questions, sans calcul : reconnaître la forme avant de factoriser."),
 dict(p=P2, g='Factoriser', r='Calcul littéral', t='Applications',
  m=[('d1648508', 4, [2, 3, 4, 5, 6])], ecrire=[],
  note="4 questions : facteur commun, a² − b² avec une parenthèse, x² − a (racine, fraction), « pas factorisable ». d1648508 sans v0 et v1 (pas d'erreur prévue, redits par v2)."),
 dict(p=P2, g='Expressions fractionnaires', r='expressions fractionnaires', t='Cours',
  m=[('aece0612', 1, [4])], ecrire=[
  "Carte « Calculer avec des quotients » : a/b + c/d = (ad + bc)/(bd) ; a/b × c/d = ac/(bd) ; diviser, c'est multiplier par l'inverse ; 1 + k/x = (x + k)/x ; on ne simplifie que des facteurs, jamais des termes : (x + 3)/(x + 5) ≠ 3/5 — 2-272",
  "Vrai ou faux : « (x + 3)/(x + 5) = 3/5 », « 1/a + 1/b = 1/(a + b) », « 2x/(2y) = x/y », « (a/b)/c = a/(bc) », « a/b + c/b = (a + c)/b » (vrai/faux, 5 var.) ×2 — 2-272"],
  note="4 questions : la carte, deux vrai/faux, « une seule de ces égalités est juste » (choix de aece0612, en Cours)."),
 dict(p=P2, g='Expressions fractionnaires', r='expressions fractionnaires', t='Méthodes', m=[], ecrire=[
  "Quelle démarche pour écrire en un seul quotient ? a/x + b/(2x) → même dénominateur 2x ; (a/x) ÷ (b/x²) → multiplier par l'inverse ; 1 + k/x → écrire 1 = x/x ; 2/(x − 1) − 1/x → dénominateur commun x(x − 1) (pièges : ajouter numérateurs et dénominateurs, simplifier des termes, dénominateur commun x² ) (choix simple, 4 var.) ×3 — 2-272"],
  note="~3 questions, sans calcul."),
 dict(p=P2, g='Expressions fractionnaires', r='expressions fractionnaires', t='Applications',
  m=[('aece0612', 2, [0, 1, 2, 3]), ('3e4a8f6c', 1), ('7b4a0268', 1), ('a5f9a809', 2), ('9882dc64', 1), ('33d8874a', 2), ('f3665dda', 2)], ecrire=[],
  note="11 questions : somme, produit, quotient de fractions numériques (irréductible) ; priorités et fractions étagées ; entier + fraction < 1 ; expressions littérales en un seul quotient (33d8874a, f3665dda : le cœur du point 2-262 « expressions fractionnaires »)."),
 dict(p=P2, g='Expressions fractionnaires', r='expressions fractionnaires', t='Problèmes',
  m=[('502e4f97', 2), ('46b95c39', 2)], ecrire=[],
  note="4 questions : fraction faite et fraction restante ; une fraction du reste (argent de poche, bouteille, acompte)."),
 dict(p=P2, g='Formules : isoler une variable', r='Calcul littéral', t='Méthodes', m=[], ecrire=[
  "Quelle démarche ? isoler I dans U = RI → diviser les deux membres par R ; isoler h dans V = πr²h → diviser par πr² ; isoler C dans F = 1,8C + 32 → soustraire 32, puis diviser par 1,8 ; isoler r dans S = πr² (r > 0) → diviser par π, puis prendre la racine carrée (pièges : diviser avant de soustraire, soustraire πr², oublier la racine) (choix simple, 4 var.) ×3 — 2-273"],
  note="~3 questions, sans calcul : l'ordre des opérations inverses."),
 dict(p=P2, g='Formules : isoler une variable', r='Calcul littéral', t='Applications',
  m=[('c1c9cfc3', 3), ('ec690625', 4), ('d7aa3f33', 2), ('304f7238', 1)], ecrire=[],
  note="10 questions : application numérique d'une formule de physique (2-496) ; isoler une grandeur (U = RI, d = vt, V = πr²h, S = πr², F = 1,8C + 32…) (2-273) ; ax + by = c (2-274) ; somme d'inverses (1/R = 1/R₁ + 1/R₂)."),
 dict(p=P2, g='Choisir la forme adaptée', r='Calcul littéral', t='Méthodes', m=[], ecrire=[
  "Quelle forme choisir ? f(x) = (x − 2)(x + 3) = x² + x − 6 : calculer f(0) → développée ; résoudre f(x) = 0 → factorisée ; résoudre f(x) = −6 → développée (x² + x = 0) ; calculer f(−3) → factorisée (un facteur nul) (pièges : toujours développer d'abord, la forme factorisée pour f(0)) (choix simple, 4 var.) ×3 — 2-275"],
  note="~3 questions, sans calcul : le cœur du titre du chapitre."),
 dict(p=P2, g='Choisir la forme adaptée', r='Calcul littéral', t='Applications',
  m=[('610a25fb', 3), ('3c235b93', 2)], ecrire=[],
  note="5 questions : choisir la forme puis l'utiliser (f(0), f(x) = 0, f(x) = c) ; calculer une expression pour une valeur (entier, fraction, √n)."),
 dict(p=P2, g='Choisir la forme adaptée', r='Calcul littéral', t='Problèmes',
  m=[('bfbd40fc', 3)], ecrire=[],
  note="3 questions (3e) : deux programmes de calcul donnent-ils toujours le même résultat ? Écrire chaque programme, développer, conclure."),
 dict(p=P2, g='Variables et affectations en Python', r='Variables et instructions', t='Algorithmes',
  m=[('b7785962', 2), ('b3db9b3c', 1), ('1bb39e2d', 2), ('bfdb42c0', 2), ('3f4c0e5f', 1), ('c84a1b13', 2), ('9d41aaa0', 2)], ecrire=[],
  note="12 questions, les sept points d'algorithmique du chapitre (2-218 à 2-225, 2-414) : type d'une variable ; affectation en langage naturel et en Python ; séquence d'instructions (échanger deux variables) ; compléter une affectation ; écrire une formule, une suite d'instructions. Lire puis écrire : une progression, on garde tout. Rangée dans cette partie : écrire une formule en Python (2-225) prolonge le calcul littéral."),
 dict(p=P2, g=None, r='Calcul littéral', t='Bilan',
  m=[('f44a9209', 1, [2]), ('34e569e7', 1, [3, 4]), ('36a37542', 1, [4, 5, 6, 7]), ('a1f649aa', 1), ('9c51a729', 1), ('f5cc8558', 1, [0, 1]), ('d1648508', 2, [2, 3, 4, 5, 6]),
     ('aece0612', 1, [0, 1, 2, 3]), ('a5f9a809', 1), ('33d8874a', 1), ('f3665dda', 1), ('502e4f97', 1), ('46b95c39', 1),
     ('c1c9cfc3', 1), ('ec690625', 1), ('d7aa3f33', 1), ('610a25fb', 1), ('3c235b93', 1)], ecrire=[],
  note="19 de l'existant + les 6 neufs évaluables (deux vrai/faux, quatre Méthodes) → ~25. Aucun programme (ni la série Python, ni c84a1b13). Rangé sous « Calcul littéral », nœud commun aux cinq groupes."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["3"]) : modèles publiés de 3e.
PREPARATION = [
 dict(titre='Puissances (3e)', m=[('15368b02', 2, [1, 2]), ('bb9cff7b', 1, [1]), ('9fd3475d', 2)],
  note="5 questions : a⁻ⁿ et a⁰, produit de puissances de base négative, puissances de 10 d'exposant négatif."),
 dict(titre='Développer et réduire (3e)', m=[('c32ebff9', 2, [2, 3, 4]), ('8c291e87', 2), ('18e2afca', 1, [5]), ('eef988e6', 1)],
  note="6 questions : enlever des parenthèses, développer et réduire, (b ± ax)², factoriser a² ± 2ab + b²."),
]

QUESTIONS = [
 "Emprunter des modèles de 3e (Cours et Méthodes de puissances : 3ec2075b, 50c3bc2f, 31f959ed, 97ca2ef8, 78029184, 69b33e85, 58e55361 ; Problèmes : bfbd40fc), niveauxAcceptes: [\"3\"] ? Recommandation : oui.",
 "Bilan de la partie 1 sous « Nombres et calculs » (nœud commun à « Puissances : calculs » et « Racines carrées : calculs ») ? Recommandation : oui.",
 "La série Python « Variables et affectations » dans la partie Calcul littéral (aucun bilan ne la reprend) ? Recommandation : oui.",
 "Préparation : deux séries de 3e (puissances ; développer et réduire), niveauxPreparation: [\"3\"] ? Recommandation : oui.",
]
