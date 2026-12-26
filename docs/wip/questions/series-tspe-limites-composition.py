# Découpage et composition des séries de « Décrire le comportement aux bords : les limites de fonctions » (Tle spé)
# m = (id8, quantité) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
# Les titres de groupe évitent ceux des séries déjà en prod (« Opérations », « Comparaison et encadrement »,
# « Démonstrations du cours », « Pour aller plus loin » existent déjà au chapitre des Suites).
P1, P2 = 'Limites et asymptotes', 'Calculer une limite'
S = [
 dict(p=P1, g="Limite en l'infini", r='Limites de fonctions', t='Cours', m=[], ecrire=[
  "Carte : limite finie ℓ, +∞, −∞ d'une fonction en +∞ et en −∞ (« f(x) aussi proche de ℓ / aussi grand qu'on veut pour x assez grand ») — TSPE-397",
  "Vrai ou faux sur la limite en l'infini : une fonction croissante tend forcément vers +∞ ; une fonction peut n'avoir aucune limite en +∞ (cos x) ; une courbe peut couper son asymptote horizontale (3 var.) ×2 — TSPE-572"],
  note="~3 questions. Aucun modèle de cours aujourd'hui sur la définition (TSPE-397, 572 n'ont que la lecture sur une courbe)."),
 dict(p=P1, g="Limite en l'infini", r='Limites de fonctions', t='Applications', m=[('1b97da49', 3), ('5ab2aee2', 3)], ecrire=[],
  note="6 questions : conjecturer la limite en +∞ puis en −∞ sur une courbe (3 var. chacun). Rien à écrire."),
 dict(p=P1, g='Limite en un point', r='limite en un point', t='Cours', m=[], ecrire=[
  "Carte : limite en un point a, à gauche (x → a, x < a) et à droite (x → a, x > a) ; asymptote verticale — TSPE-573",
  "Vrai ou faux en un point : « x → a, x > a » se lit « à droite » ; limites à gauche et à droite différentes → pas de limite en a ; 1/x en 0 (3 var.) ×2 — TSPE-573"],
  note="~3 questions. TSPE-573 n'a aucun modèle publié : les deux neufs le portent."),
 dict(p=P1, g='Limite en un point', r='limite en un point', t='Applications', m=[('04ec9518', 4), ('d6eaa761', 2)], ecrire=[],
  note="6 questions : dénominateur qui tend vers 0, à gauche et à droite (6 var.) ; limites dans le tableau d'une homographique. Tous deux portent TSPE-415 (ch. 5), mais sont rangés sous « limite en un point » : c'est ici qu'on les apprend."),
 dict(p=P1, g='Asymptotes', r='asymptotes', t='Cours', m=[], ecrire=[
  "Carte : asymptote horizontale y = b ⇔ limite b en ±∞ ; asymptote verticale x = a ⇔ limite infinie en a — TSPE-398",
  "lim f = +∞ quand x → 2 : asymptote x = 2 ou y = 2 ? lim f = 3 en +∞ : laquelle ? (choix, pièges : axes inversés, « pas d'asymptote ») (2 var.) ×2 — TSPE-398"],
  note="~3 questions."),
 dict(p=P1, g='Asymptotes', r='asymptotes', t='Applications', m=[('a4d8dc52', 5)], ecrire=[],
  note="5 questions : équation d'une asymptote à partir d'une limite, d'une expression, d'un tableau de variations (7 var.). Rien à écrire."),
 dict(p=P1, g=None, r='Limites de fonctions', t='Bilan', m=[('1b97da49', 1), ('5ab2aee2', 1), ('04ec9518', 1), ('d6eaa761', 1), ('a4d8dc52', 1)], ecrire=[],
  note="5 de l'existant + les 3 neufs évaluables de la partie (sans les cartes) → ~8."),
 dict(p=P1, g='Pour aller plus loin', r='asymptotes', t='Problèmes', m=[('b4f3142b', 3), ('6248e597', 2)], ecrire=[],
  note="5 questions, hors bilan : asymptote oblique (équation, division, position), branches infinies — l'approfondissement du BO. ⚠ une variation de 6248e597 (sur 4) utilise ln, vu au ch. 7 : voir la question 2."),
 dict(p=P2, g='Limites des fonctions de référence', r='limites usuelles', t='Cours', m=[('ca158850', 2), ('24b93988', 2), ('07dc200e', 2), ('039c778c', 2), ('76e1ecb5', 2)], ecrire=[
  "Carte : limites de xⁿ (n pair, n impair), 1/xⁿ en ±∞ et en 0, √x en +∞, eˣ en ±∞ — TSPE-399"],
  note="~11 questions : les cinq « Cours : limites de la fonction … » de Tle complémentaire (carré, cube, inverse, racine, exponentielle), ×2 chacun. Points TSPE-399, 574, 575 sans modèle T_SPE : ces cinq-là les couvrent (voir la question 1)."),
 dict(p=P2, g='Limites des fonctions de référence', r='limites usuelles', t='Applications', m=[('6d611634', 5)], ecrire=[],
  note="5 questions : k·xⁿ, k/xⁿ (en 0 et en ±∞), k√x, k·eˣ (5 var.). Rien à écrire."),
 dict(p=P2, g='Opérations sur les limites', r='opérations', t='Cours', m=[('f6415cb9', 3)], ecrire=[
  "Carte : tableaux des limites d'une somme, d'un produit, d'un quotient ; les quatre formes indéterminées « ∞ − ∞ », « 0 × ∞ », « ∞/∞ », « 0/0 » — TSPE-401"],
  note="~4 questions. f6415cb9 (reconnaître une forme indéterminée, 3 var.) est une question de cours."),
 dict(p=P2, g='Opérations sur les limites', r='opérations', t='Applications', m=[('806c10f4', 5), ('a1e540c9', 3)], ecrire=[],
  note="8 questions : opérations sans forme indéterminée (7 var.) ; composition en contexte, eᵏˣ, √(…), (ax + k)ᵖ (5 var.)."),
 dict(p=P2, g='Formes indéterminées', r='formes indéterminées', t='Méthodes', m=[], ecrire=[
  "Face à cette limite, quelle méthode ? opérations directes, factoriser par le terme prépondérant, croissances comparées, encadrement, quantité conjuguée (choix simple, 5 var.) ×3 — TSPE-583",
  "Terme prépondérant : par quoi factoriser ? polynôme (plus haut degré), quotient de polynômes (haut et bas), somme avec eˣ (eˣ) (choix simple, 3 var.) ×2 — TSPE-583",
  "Encadrement : par quoi commencer ? −1 ≤ cos x ≤ 1, puis multiplier ou diviser ; étapes à ranger (2 var.) ×2 — TSPE-582"],
  note="~7 questions, la seule série de Méthodes : choisir la démarche sans faire le calcul. Aucune Méthode aujourd'hui."),
 dict(p=P2, g='Formes indéterminées', r='formes indéterminées', t='Applications', m=[('7844be9a', 5), ('ec040806', 2)], ecrire=[],
  note="7 questions : terme prépondérant (polynôme, quotients, eˣ ; 5 var.) ; quantité conjuguée (2 var.). La version « suites » (c611f92b) est déjà dans les séries du ch. 1."),
 dict(p=P2, g='Limites par comparaison', r='comparaison et encadrement', t='Cours', m=[('5bf5b452', 3)], ecrire=[
  "Carte : théorèmes de comparaison (f ≥ g, g → +∞ ⇒ f → +∞ ; f ≤ g, g → −∞ ⇒ f → −∞) et théorème des gendarmes, pour les fonctions — TSPE-400"],
  note="~4 questions. 5bf5b452 (que conclure de f ≥ g, de l'encadrement ? 4 var.) est une question de cours."),
 dict(p=P2, g='Limites par comparaison', r='comparaison et encadrement', t='Applications', m=[('ae70373c', 6)], ecrire=[],
  note="6 questions : encadrement, minoration, majoration, g bornée, cos x et sin x avec x², avec e⁻ˣ (7 var.). La version « suites » (98ba277c, ab0f98c4) est au ch. 1."),
 dict(p=P2, g='Croissances comparées', r='croissances comparées', t='Cours', m=[], ecrire=[
  "Carte : croissances comparées, eˣ/xⁿ → +∞ en +∞, xⁿe⁻ˣ → 0 en +∞, xⁿeˣ → 0 en −∞ (« l'exponentielle l'emporte ») — TSPE-405",
  "Croissances comparées : choisir la limite de xⁿ/eˣ en +∞, de xeˣ en −∞, de eˣ/x en +∞ (choix, 3 var.) ×2 — TSPE-580"],
  note="~3 questions. Aucun modèle de cours aujourd'hui."),
 dict(p=P2, g='Croissances comparées', r='croissances comparées', t='Applications', m=[('b97dabe1', 5), ('0fb97bb9', 3)], ecrire=[],
  note="8 questions : fonctions (5 var.) puis suites (TSPE-576, rangé dans ce chapitre ; pas dans les séries du ch. 1)."),
 dict(p=P2, g="Limites de l'exponentielle", r='croissances comparées', t='Démonstrations', m=[('2a86b496', 4), ('c8571d78', 4)], ecrire=[],
  note="8 questions : les deux démonstrations du chapitre, chacune entière (étapes à compléter + étapes à ranger) : limites de exp en ±∞ (TSPE-391, rangée ici par la répartition) ; croissance comparée de xⁿ et exp (TSPE-405). Rien à écrire."),
 dict(p=P2, g='Comportement à long terme', r='Limites de fonctions', t='Problèmes', m=[('c7aa6bcf', 3)], ecrire=[
  "Population logistique N(t) = a/(1 + b e^(−kt)) : vers quoi tend la population ? (case, 2 var.) — TSPE-581",
  "Chute avec frottements v(t) = V(1 − e^(−kt)) : vitesse limite, et ce que dit l'asymptote (case, 2 var.) — TSPE-581"],
  note="~5 questions. c7aa6bcf (café, coût moyen, perfusion, réserve ; 4 var.) est de Tle complémentaire : voir la question 1."),
 dict(p=P2, g=None, r='Limites de fonctions', t='Bilan', m=[('6d611634', 1), ('76e1ecb5', 1), ('f6415cb9', 1), ('806c10f4', 1), ('a1e540c9', 1), ('7844be9a', 1), ('ec040806', 1), ('5bf5b452', 1), ('ae70373c', 1), ('b97dabe1', 1), ('0fb97bb9', 1), ('c7aa6bcf', 1)], ecrire=[],
  note="12 de l'existant + les 7 neufs évaluables de la partie (sans les cartes) → ~19. Ni démonstration, ni programme."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["2", "1_SPE"]) : modèles publiés.
PREPARATION = [
 dict(titre='Fonctions de référence', m=[('602bd8d7', 2), ('a1cd5403', 2), ('1048e462', 3), ('4014a007', 1)],
  note="8 questions de 2de : courbe et variations de la fonction carré, de la fonction inverse (ensemble de définition, tableau avec la double barre), courbes de √x et x²."),
 dict(titre="Calculer avec l'exponentielle", m=[('3eb2a96c', 2), ('68166a11', 2), ('56ec6a7c', 2), ('e36e6b45', 2), ('73da0dc4', 1)],
  note="9 questions de 1re spé : courbe de exp, signe de eˣ, e⁻ˣ = 1/eˣ, quotient et puissance, croissance ou décroissance de e^(kt) : ce qui sert aux limites de eˣ, e⁻ˣ et aux croissances comparées."),
]

ECARTES = {
 '3d7d1d25': "limites usuelles d'une suite : déjà au ch. 1",
 '94e4d691': "opérations sur les suites : déjà au ch. 1",
 'c611f92b': "forme indéterminée (suites) : déjà au ch. 1",
 '98ba277c': "gendarmes (suites) : déjà au ch. 1",
 'ab0f98c4': "encadrement avec cos n (suites) : déjà au ch. 1",
 '2e10cd76': "moyenne des termes d'une arithmético-géométrique : suites, hors sujet ici",
 '2cef3442': "croissances comparées avec ln : ch. 7",
 'f68e6a98': "limite de x ln x : ch. 7",
 'e49adb14': "cours : limites de ln (T_COMP) : ch. 7",
}
