# Découpage et composition des séries de « Simplifier pour mieux calculer : les fractions » (3e)
# m = (id8, quantité) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe (None = pas de groupe).
P1, P2 = 'Nombres premiers', 'Fractions'
S = [
 dict(p=P1, g='Nombres premiers et décomposition', r='Nombres premiers', t='Cours', m=[], ecrire=[
  "C1. Carte : nombre premier (exactement deux diviseurs, 1 et lui-même ; 1 n'est pas premier ; 2 est le seul pair) ; les nombres premiers jusqu'à 30 — 3-010",
  "C2. Carte : tout entier ⩾ 2 s'écrit, de façon unique à l'ordre près, comme produit de nombres premiers (60 = 2² × 3 × 5) — 3-010",
  "C3. Vrai ou faux : 1 est premier ; tout nombre impair est premier (9, 15, 21) ; 2 est le seul nombre premier pair (3 var.) ×2 — 3-010",
  "C4. Est-ce une décomposition en facteurs premiers ? 2² × 15 (non : 15 n'est pas premier), 4 × 3 × 5 (non), 2² × 3 × 5 (oui) (vrai/faux, 2 var.) ×2 — 3-010"],
  note="2 cartes + 4 questions. Aucun modèle de cours aujourd'hui."),
 dict(p=P1, g='Nombres premiers et décomposition', r='Nombres premiers', t='Méthodes', m=[], ecrire=[
  "M1. N est-il premier ? Jusqu'où chercher un diviseur : les nombres premiers p tant que p × p ⩽ N (choix simple, 3 var. : 91, 97, 143) ×2 — 3-010",
  "M2. Décomposer N : par quoi commencer ? diviser par le plus petit nombre premier qui divise N, repéré par un critère de divisibilité (choix simple, 2 var.) ×2 — 3-010",
  "M3. Décomposer 360 par divisions successives : étapes à ranger ×1 — 3-010"],
  note="5 questions, aucune ne fait le calcul."),
 dict(p=P1, g='Nombres premiers et décomposition', r='Nombres premiers', t='Applications', m=[('415db113', 3), ('00f35c55', 1), ('f7d51551', 1), ('77ab770d', 3), ('1550954d', 2)], ecrire=[],
  note="10 questions : reconnaître un nombre premier (cocher, donner un diviseur qui le prouve, 169 = 13²), labyrinthe, chiffre manquant pour un critère de divisibilité, décomposer (cases puis une seule case avec puissances)."),
 dict(p=P1, g='Partages et rencontres', r='multiples et diviseurs', t='Problèmes', m=[('49a3d8ad', 3), ('f4a88e1a', 3)], ecrire=[],
  note="6 questions, problèmes du brevet : lots identiques (plus grand diviseur commun, à partir des décompositions ou non), bus et engrenages (plus petit multiple commun). Modèles de 3e sans point du BO : voir la question 1."),
 dict(p=P1, g=None, r='Arithmétique', t='Bilan', m=[('415db113', 1), ('00f35c55', 1), ('f7d51551', 1), ('77ab770d', 1), ('1550954d', 1), ('49a3d8ad', 1), ('f4a88e1a', 1)], ecrire=[],
  note="7 de l'existant + les 5 neufs évaluables de la partie (C3, C4, M1, M2, M3) → 12."),
 dict(p=P2, g='Fraction irréductible', r='simplification', t='Cours', m=[], ecrire=[
  "C5. Carte : simplifier = diviser numérateur et dénominateur par un même diviseur commun ; fraction irréductible = 1 est leur seul diviseur commun positif — 3-001",
  "C6. Vrai ou faux : cette fraction est irréductible (15/28 oui ; 21/35 non ; 91/65 non, 13 caché) (3 var.) ×2 — 3-001",
  "C7. Pour simplifier 12/18, on peut… (diviser les deux par 6 ; pièges : soustraire 6 aux deux, ne diviser que le numérateur, diviser par 4) (choix, 2 var.) ×1 — 3-001"],
  note="1 carte + 3 questions."),
 dict(p=P2, g='Fraction irréductible', r='simplification', t='Méthodes', m=[], ecrire=[
  "M4. On connaît les décompositions de A et B : comment écrire A/B sous forme irréductible ? barrer les facteurs premiers communs (choix simple, 2 var.) ×1 — 3-001",
  "M5. Comment être sûr qu'une fraction est irréductible ? numérateur et dénominateur n'ont aucun facteur premier commun (choix simple, 2 var.) ×1 — 3-001",
  "M6. Rendre 84/126 irréductible : étapes à ranger (décomposer, repérer les facteurs communs, diviser, vérifier) ×1 — 3-001"],
  note="3 questions : une petite série vaut mieux qu'une série remplie."),
 dict(p=P2, g='Fraction irréductible', r='simplification', t='Applications', m=[('acbd2280', 1), ('90dca27a', 4), ('c9d6c5db', 2)], ecrire=[
  "A1. Calculer puis donner le résultat sous forme irréductible : somme de dénominateurs quelconques, produit, quotient (case, 3 var.) ×3 — 3-001"],
  note="10 questions : simplifier par 10, en plusieurs étapes, à partir des décompositions, avec des signes ; calculer puis simplifier."),
 dict(p=P2, g='Calculer avec des fractions', r='Fractions : calculs', t='Applications', m=[('79a9aaa1', 1), ('86b80159', 1), ('f705befd', 1), ('4bbe387a', 1), ('30a906e7', 1), ('a395f569', 1), ('3527eaae', 1), ('4115768c', 1), ('a270c7aa', 2)], ecrire=[
  "A1 (ci-dessus) ×1"],
  note="11 questions, l'automatisme du BO (« additionner, soustraire, multiplier et diviser des fractions ») : modèles de 4e et de 5e (question 2), plus A1 pour les dénominateurs quelconques, que personne ne fait seul aujourd'hui. Pas de Cours : les règles sont de 5e et de 4e."),
 dict(p=P2, g='Problèmes avec des fractions', r='Fractions : calculs', t='Méthodes', m=[], ecrire=[
  "M7. Quelle opération ? « les 2/3 de 60 » → multiplier ; « les 2/5 font 12 m, le tout ? » → diviser par 2/5 ; « combien de verres de 1/8 L dans 3/4 L ? » → diviser (choix simple, 3 var.) ×2 — 3-003",
  "M8. « Une fraction du reste » : par quoi commencer ? calculer la fraction qui reste (1 − a/b), puis en prendre la fraction (choix simple, 2 var.) ×1 — 3-003",
  "M9. « Les autres » : quelle fraction ? 1 moins la somme des fractions données (choix simple, 2 var.) ×1 — 3-003"],
  note="4 questions, sans calcul."),
 dict(p=P2, g='Problèmes avec des fractions', r='Fractions : calculs', t='Problèmes', m=[('93998734', 3), ('1764d709', 2), ('ac63bdae', 2), ('eede19fb', 3)], ecrire=[],
  note="10 questions, tous les modèles de 3e : la part qui reste, une fraction du reste (à l'endroit et à rebours), le réservoir, la tarte, une partie d'une partie (fraction, aire, aire du tout)."),
 dict(p=P2, g=None, r='Nombres et calculs', t='Bilan', m=[('90dca27a', 1), ('c9d6c5db', 1), ('79a9aaa1', 1), ('f705befd', 1), ('30a906e7', 1), ('a270c7aa', 1), ('93998734', 1), ('1764d709', 1), ('ac63bdae', 1), ('eede19fb', 1)], ecrire=[],
  note="10 de l'existant + les 9 neufs évaluables de la partie (C6, C7, M4 à M9, A1) → 19."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4", "5", "6"]).
PREPARATION = [
 dict(titre='Multiples et diviseurs', m=[('faf57d3b', 2), ('e81493f7', 1), ('9c03423a', 1)],
  note="4 questions de 5e : multiple, diviseur, critères de divisibilité par 3 et par 9."),
 dict(titre='Fractions égales', m=[('5aa1d44c', 2), ('eae76a51', 1), ('d14fe0cf', 1)],
  note="4 questions : compléter une égalité de fractions, même dénominateur (6e), simplifier par 2, 3 ou 5 (4e)."),
]

ECARTES = {
 '73bceb97': "nombre premier, décomposition : 2de, année postérieure",
 'b0c57a57': "rendre une fraction irréductible par les facteurs premiers : 2de, année postérieure",
 '943033bf': "critères de divisibilité : 2de",
 '5e6ce5a3': "tous les diviseurs : 2de",
 '4f4a5c94': "simplifier (4e) : doublon de d14fe0cf, pris en Préparation",
 'b2af6f39': "simplifier les signes (4e) : c9d6c5db le fait en 3e",
 '70c52ae9': "nombre rationnel (4e) : définition de 4e, hors des points du chapitre",
 '05818fa0': "problèmes (4e) : les 4 modèles de 3e suffisent ; M7 couvre la division d'une quantité",
 '63a06b04': "fraction d'une fraction en schéma (4e) : eede19fb le fait en 3e",
 'a635df43': "fraction d'une fraction (4e) : idem",
 'e8de8b81': "multiplication à trou (4e) : f705befd et 4bbe387a suffisent",
 '23b29a15': "idem",
 '25b78a6f': "produit (4e) : idem",
 'f4e3c18f': "produit sans simplification (4e) : idem",
 '2cefbf89': "quotient en étage (4e) : 30a906e7 et a395f569 suffisent",
 '9c8d35a9': "idem",
 '62eae788': "inverse, définition (4e) : 4115768c suffit",
 '7d12a172': "addition à trou (5e) : 86b80159 (relatifs, 4e) le fait",
 'ae988cc8': "même dénominateur (5e) : trop facile en 3e",
 '71ee6212': "dénominateurs multiples (5e) : 79a9aaa1 et A1",
 '176e619d': "entier + fraction (5e) : idem",
 'a6e5acf2': "problème (5e) : les modèles de 3e",
 'b30d199c': "idem",
}
