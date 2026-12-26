# Découpage et composition des séries de « Écrire l'infiniment grand et petit : les puissances » (3e)
# m = (id8, quantité) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
P1, P2 = 'Puissances', 'Notation scientifique'
S = [
 dict(p=P1, g='Exposants négatifs', r='définition', t='Cours', m=[], ecrire=[
  "C1. Carte : pour a ≠ 0 et n entier positif, a⁻ⁿ = 1/aⁿ ; a⁰ = 1 ; a⁻¹ est l'inverse de a ; 10⁻ⁿ = 0,0…01 (n zéros en comptant celui des unités) — 3-004",
  "C2. Vrai ou faux : 2⁻³ est un nombre négatif (faux) ; 5⁰ = 0 (faux) ; 10⁻² = 0,01 (vrai) ; 7⁻¹ est l'inverse de 7 (vrai) (4 var., nombres tirés) ×2 — 3-004",
  "C3. 10⁻³ est égal à… (0,001 ; pièges : −1 000, 0,0001, −30) (choix, 2 var. : 10⁻ⁿ et 4⁻²) ×1 — 3-004"],
  note="1 carte + 3 questions. Aucun modèle de cours aujourd'hui."),
 dict(p=P1, g='Exposants négatifs', r='définition', t='Applications', m=[('15368b02', 4), ('65110463', 3)], ecrire=[
  "A1. Puissances de 10 d'exposant négatif : écrire 10⁻ⁿ en écriture décimale ; écrire 0,0001 comme une puissance de 10 (case, 2 var.) ×2 — 3-004"],
  note="9 questions : définition de a⁻ⁿ, calcul en fraction, a⁰, 1/(a × a × a) en une puissance, inverse par l'exposant −1 ; A1 pour 10⁻ⁿ ↔ 0,0…01, que personne ne fait aujourd'hui."),
 dict(p=P1, g='Calculer avec des puissances', r='Puissances : calculs', t='Cours', m=[], ecrire=[
  "C4. Carte : aᵐ × aⁿ = aᵐ⁺ⁿ ; aᵐ / aⁿ = aᵐ⁻ⁿ (a ≠ 0) ; aⁿ × bⁿ = (a × b)ⁿ ; pas de règle pour aᵐ + aⁿ — 3-005, 3-052",
  "C5. a³ × a⁴ est égal à… (a⁷ ; pièges : a¹², 2a⁷, a³⁴) ; même question pour un quotient et pour aⁿ × bⁿ (choix, 3 var.) ×2 — 3-005",
  "C6. Vrai ou faux, pièges classiques : 2³ × 3² = 6⁵ (faux) ; 2³ + 2⁴ = 2⁷ (faux) ; 5⁶ / 5² = 5³ (faux) ; 3⁴ × 3⁻⁴ = 1 (vrai) (4 var.) ×2 — 3-052"],
  note="1 carte + 4 questions."),
 dict(p=P1, g='Calculer avec des puissances', r='Puissances : calculs', t='Méthodes', m=[], ecrire=[
  "M1. Quelle règle utiliser ? (2⁵ × 2⁻³ → ajouter les exposants ; 7⁸ / 7³ → soustraire ; 2⁴ × 5⁴ → regrouper en (2 × 5)⁴ ; 2³ + 2⁵ → aucune règle, calculer chaque puissance) (choix simple, 4 var.) ×2 — 3-005",
  "M2. Écrire (3⁵ × 3⁻²) / 3⁴ sous la forme d'une seule puissance : étapes à ranger (produit au numérateur, puis quotient, puis résultat) ×1 — 3-052",
  "M3. Calculer 2⁷ × 5⁷ sans calculatrice : par quoi commencer ? regrouper en (2 × 5)⁷ = 10⁷ (pièges : calculer 2⁷ puis 5⁷ ; ajouter les exposants ; multiplier 2 par 5 et les exposants) (choix simple) ×1 — 3-005"],
  note="4 questions, aucune ne fait le calcul."),
 dict(p=P1, g='Calculer avec des puissances', r='Puissances : calculs', t='Applications', m=[('bb9cff7b', 2), ('8b213d74', 1), ('18761148', 2), ('2e9b26b0', 2), ('dc68386c', 3)], ecrire=[],
  note="10 questions : produit et quotient de puissances d'un même nombre (exposants relatifs, base négative), puissance d'un produit (4e, automatisme de 3e : voir la question 2), bases cachées (8 = 2³ dans un quotient)."),
 dict(p=P1, g=None, r='puissances de 10', t='Applications', m=[('5b627bb7', 1), ('1db08bdc', 1), ('743c0809', 1), ('8ac99be4', 2)], ecrire=["A1 (ci-dessus) ×1"],
  note="6 questions : produit et quotient de puissances de 10, exposants relatifs, puis les deux à la fois ; A1. Prépare la notation scientifique. Pas de Cours : les règles sont celles de la série précédente."),
 dict(p=P1, g=None, r='Nombres et calculs', t='Bilan', m=[('15368b02', 1), ('65110463', 1), ('bb9cff7b', 1), ('18761148', 1), ('2e9b26b0', 1), ('dc68386c', 1), ('743c0809', 1), ('8ac99be4', 1)], ecrire=[],
  note="8 de l'existant + les 8 neufs évaluables de la partie (C2, C3, A1, C5, C6, M1, M2, M3) → 16."),
 dict(p=P2, g=None, r='notation scientifique', t='Cours', m=[], ecrire=[
  "C7. Carte : notation scientifique = a × 10ⁿ avec 1 ⩽ a < 10 et n entier relatif ; 3 200 = 3,2 × 10³ ; 0,0045 = 4,5 × 10⁻³ ; un nombre plus petit que 1 a un exposant négatif — 3-006",
  "C8. Vrai ou faux : « est-ce une notation scientifique ? » 32 × 10⁴ (non) ; 0,5 × 10³ (non) ; 7,1 × 10⁻⁶ (oui) ; 1 × 10⁵ (oui) (4 var., nombres tirés) ×2 — 3-006",
  "C9. Le nombre 0,000 3 s'écrit en notation scientifique avec un exposant… (négatif ; pièges : positif, nul, ça dépend du chiffre) ; même question pour 52 000 (choix, 2 var.) ×1 — 3-006"],
  note="1 carte + 3 questions."),
 dict(p=P2, g=None, r='notation scientifique', t='Méthodes', m=[], ecrire=[
  "M4. Écrire 45 × 10³ en notation scientifique : par quoi commencer ? écrire 45 = 4,5 × 10¹, puis ajouter les exposants (pièges : écrire 4,5 × 10³ ; compter les chiffres de 45 000 et s'arrêter ; diviser l'exposant) (choix simple, 2 var. : 45 × 10³ et 0,6 × 10⁻²) ×1 — 3-006",
  "M5. Écrire 0,036 × 10⁵ en notation scientifique : étapes à ranger (0,036 = 3,6 × 10⁻², produit des puissances de 10, résultat 3,6 × 10³) ×1 — 3-006",
  "M6. Comparer deux nombres en notation scientifique : par quoi commencer ? comparer les exposants, puis les nombres a si les exposants sont égaux (pièges : comparer les a d'abord ; le plus long est le plus grand) (choix simple) ×1 — 3-006"],
  note="3 questions : une petite série vaut mieux qu'une série remplie."),
 dict(p=P2, g=None, r='notation scientifique', t='Applications', m=[('953574d4', 3), ('9f380957', 3)], ecrire=[],
  note="6 questions : écrire en notation scientifique un nombre décimal, puis un nombre déjà écrit avec une puissance de 10 (12,5 × 10⁻⁴)."),
 dict(p=P2, g='Problèmes et notation scientifique', r='notation scientifique', t='Méthodes', m=[], ecrire=[
  "M7. Quelle opération ? « masse de 5 × 10⁶ molécules de 3 × 10⁻²⁶ kg » → multiplier ; « combien de fois le proton est-il plus lourd que l'électron ? » → diviser ; « temps mis par la lumière » → distance ÷ vitesse (choix simple, 3 var.) ×2 — 3-007",
  "M8. La lumière va à 3 × 10⁵ km/s, la sonde est à 6 × 10⁸ m : avant de calculer, que faut-il faire ? écrire les deux grandeurs dans la même unité (pièges : diviser tout de suite ; arrondir ; ajouter les exposants) (choix simple, 2 var.) ×1 — 3-007"],
  note="3 questions, sans calcul."),
 dict(p=P2, g='Problèmes et notation scientifique', r='notation scientifique', t='Problèmes', m=[('3a27da01', 2), ('f0ad3ff0', 2), ('d95b5eff', 2), ('65d05984', 2), ('35f82aad', 2)], ecrire=[],
  note="10 questions, tous les modèles de 3e du point : molécules d'une goutte, masses de particules, trajet de la lumière, octets, préfixes (nm, μm, MW, GW) et bactéries alignées."),
 dict(p=P2, g=None, r='notation scientifique', t='Bilan', m=[('953574d4', 1), ('9f380957', 1), ('35f82aad', 1), ('3a27da01', 1), ('f0ad3ff0', 1), ('d95b5eff', 1), ('65d05984', 1)], ecrire=[],
  note="7 de l'existant + les 7 neufs évaluables de la partie (C8, C9, M4 à M8) → 14."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4"]).
PREPARATION = [
 dict(titre="Puissances d'exposant positif", m=[('3fe98dd9', 2), ('d9f2003b', 1), ('9f660581', 1), ('27d0361f', 1), ('2d8e7948', 1), ('ac0e5b62', 1)],
  note="7 questions de 4e : puissance ↔ produit, (−3)² et −3², produit de puissances d'exposant positif, 10ⁿ en écriture décimale, 7 × 10³."),
 dict(titre="Inverse d'un nombre", m=[('62eae788', 2), ('4115768c', 1)],
  note="3 questions de 4e : l'inverse d'un entier, d'un décimal, d'une fraction ; sert à a⁻ⁿ = 1/aⁿ."),
]

ECARTES = {
 'cf4468c3': "puissance d'une puissance (3e, sans point) : hors du BO de 3e (multiplier et diviser), point de 2de (2-260) — voir la question 1",
 'de2cd6a1': "produit de puissances de 10 (4e) : 5b627bb7 le fait en 3e, exposants relatifs",
 'ae8ad17a': "nombre entier → puissance de 10 (4e) : ac0e5b62 suffit en Préparation",
 'dfe8ca79': "lire une puissance (4e) : trop facile en 3e",
 '0fe6015f': "problèmes avec des puissances (4e, bactéries, cadenas) : exposants positifs, hors de la notation scientifique",
 '7b08589b': "le cube de 10 (5e) : trop facile",
 '9d9b2301': "carrés et cubes (5e) : trop facile",
 '2de': "les 16 modèles de 2de de « Puissances : calculs » : année postérieure",
}
