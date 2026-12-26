# Découpage et composition des séries de « Calculer dans le bon ordre : les priorités opératoires » (5e)
# m = (id8, quantité[, variations retenues]) ; « ecrire » = modèles à écrire (id provisoire, quantité, texte) ;
# « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
P1, P2, P3, P4 = 'Priorités opératoires', 'Distributivité', 'Problèmes avec des décimaux', 'Programmes'
S = [
 # ── Partie 1 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Calculer avec les priorités', r='Entiers : priorités opératoires', t='Cours', m=[], ecrire=[
  ('C1', 1, "Carte « Les priorités opératoires » : d'abord les calculs entre parenthèses, puis × et ÷, puis + et − ; à priorité égale, de gauche à droite ; exemple 20 − 2 × (3 + 4) = 20 − 2 × 7 = 6 — 5-007"),
  ('C2', 3, "Vrai ou faux, 4 var. : « 5 + 3 × 4 = 32 » (faux, 17) ; « 20 − 8 − 2 = 14 » (faux, 10 : de gauche à droite) ; « 24 ÷ 4 × 2 = 12 » (vrai) ; « 3 × (2 + 5) = 3 × 2 + 5 » (faux), nombres tirés — 5-007")],
  note="1 carte + 3 questions sur les trois pièges : l'ordre d'écriture, deux soustractions de suite, les parenthèses."),
 dict(p=P1, g='Calculer avec les priorités', r='Entiers : priorités opératoires', t='Méthodes', m=[], ecrire=[
  ('M1', 2, "« Dans 18 − 3 × 4, quel calcul fait-on en premier ? » choix simple (pièges : le premier écrit ; le plus simple ; tout de gauche à droite) ; 4 var. : a − b × c, a × (b + c), a − b + c, a ÷ b × c, une seule priorité par calcul — 5-007"),
  ('M2', 1, "« Calculer 30 − 4 × (2 + 3) » : 3 étapes à ranger (2 + 3 = 5 ; 4 × 5 = 20 ; 30 − 20 = 10), nombres tirés, 2 var. (avec et sans parenthèses) — 5-004")],
  note="3 questions sans calcul : par quoi commencer, puis l'ordre des étapes d'un enchaînement."),
 dict(p=P1, g='Calculer avec les priorités', r='Entiers : priorités opératoires', t='Applications', m=[('8e571049', 1), ('5007877e', 2), ('2250fe9f', 2), ('7d004582', 2), ('e5cf940b', 2)], ecrire=[
  ('A1', 2, "Calculer une expression avec parenthèses et priorités, 3 var. : a + b × (c − d) ; (a + b) × c − d ; a × b − (c + d) ÷ e, entiers — 5-007")],
  note="11 questions : × avant + (entiers, décimaux), parenthèses d'abord, ÷ avant + et −, deux produits, même priorité (de gauche à droite), puis le mélange parenthèses et priorités, qui manque (A1)."),
 dict(p=P1, g='Écrire un calcul en une ligne', r="écriture d'une expression", t='Cours', m=[('2f1657b0', 2), ('8df8ba2b', 2), ('25c02016', 1)], ecrire=[
  ('C3', 1, "Carte « Nommer un calcul » : un calcul porte le nom de la dernière opération effectuée (somme, différence, produit, quotient) ; les termes d'une somme, les facteurs d'un produit ; 3 + 4 × 5 est une somme, (3 + 4) × 5 un produit — 5-006")],
  note="1 carte + 5 questions : somme ou produit, termes et facteurs (« À savoir » à choix, donc en Cours), comment se lit un calcul (25c02016, de 4e : voir question 2)."),
 dict(p=P1, g='Écrire un calcul en une ligne', r="écriture d'une expression", t='Méthodes', m=[], ecrire=[
  ('M3', 2, "« Ajoute 3 à 5, puis multiplie le résultat par 2 : pour l'écrire en une seule expression, faut-il des parenthèses ? » choix simple : oui, sinon la multiplication passerait avant (pièges : non, on écrit dans l'ordre ; oui, il en faut dès qu'il y a deux opérations ; non, la multiplication est prioritaire) ; 3 var. (ajoute puis multiplie → oui ; multiplie puis ajoute → non ; soustrais puis divise → oui) — 5-116"),
  ('M4', 1, "« Pour nommer le calcul 7 × (8 − 3), quelle opération regarde-t-on ? » choix simple : la dernière effectuée (pièges : la première écrite ; celle entre parenthèses ; celle qui est prioritaire), 2 var. — 5-006")],
  note="3 questions : décider des parenthèses avant d'écrire, savoir où regarder pour nommer."),
 dict(p=P1, g='Écrire un calcul en une ligne', r="écriture d'une expression", t='Applications', m=[('c7fc49c4', 3), ('091c2784', 3), ('78feafed', 2)], ecrire=[],
  note="8 questions : une succession d'opérations (ajoute… puis multiplie…), un programme de calcul, une phrase « la somme du produit de… » (78feafed, de 4e : voir question 2)."),
 dict(p=P1, g='Écrire un calcul en une ligne', r="écriture d'une expression", t='Problèmes', m=[('d9811133', 4)], ecrire=[],
  note="4 questions, toutes les variations : traduire un achat, un marché, ce qui reste, des pages par jour en une seule expression, sans l'effectuer."),
 dict(p=P1, g=None, r='Entiers : priorités opératoires', t='Bilan', m=[('8e571049', 1), ('5007877e', 1), ('2250fe9f', 1), ('7d004582', 1), ('e5cf940b', 1), ('2f1657b0', 1), ('8df8ba2b', 1), ('c7fc49c4', 1), ('091c2784', 1), ('78feafed', 1), ('d9811133', 2)], ecrire=[
  ('A1', 1, ''), ('C2', 1, ''), ('M1', 1, ''), ('M2', 1, ''), ('M3', 1, ''), ('M4', 1, '')],
  note="12 de l'existant + 6 neufs évaluables (A1, C2, M1, M2, M3, M4) → 18. Aucun programme."),
 # ── Partie 2 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Distributivité', r='distributivité', t='Cours', m=[], ecrire=[
  ('C4', 1, "Carte « La distributivité » : k × (a + b) = k × a + k × b et k × (a − b) = k × a − k × b, dans les deux sens (développer, factoriser) ; 7 × 102 = 7 × 100 + 7 × 2 = 714 ; 23 × 7 + 23 × 3 = 23 × 10 = 230 — 5-008"),
  ('C5', 3, "Vrai ou faux, 4 var. : « 5 × (4 + 3) = 5 × 4 + 3 » (faux) ; « 6 × 7 + 6 × 3 = 6 × 10 » (vrai) ; « 8 × 99 = 8 × 100 − 8 » (vrai) ; « 4 × 3 + 4 × 5 = 4 × 15 » (faux), nombres tirés — 5-008")],
  note="1 carte + 3 questions : l'oubli du second produit, et les deux sens."),
 dict(p=P2, g='Distributivité', r='distributivité', t='Méthodes', m=[], ecrire=[
  ('M5', 1, "« Calculer 37 × 8 + 37 × 2 astucieusement : que faire ? » choix simple : 37 × (8 + 2) = 37 × 10 (pièges : 37 × 8 × 2 ; (37 + 37) × (8 + 2) ; 37 × 8 + 2), 2 var. (+ et −) — 5-008"),
  ('M6', 2, "« Calculer 15 × 102 de tête : que faire ? » choix simple : 15 × 100 + 15 × 2 (pièges : 15 × 100 + 2 ; 15 × 10 × 2 ; 15 × 100 × 2), 2 var. (× 102 ; × 99 → 15 × 100 − 15) — 5-008")],
  note="3 questions : factoriser pour faire apparaître 10 ou 100, développer pour calculer de tête."),
 dict(p=P2, g='Distributivité', r='distributivité', t='Applications', m=[('053391dc', 2), ('98c41bde', 1), ('a869c2c1', 1), ('2de1b93d', 2), ('294c4316', 1)], ecrire=[
  ('A2', 2, "Calculer en développant, 3 var. : k × (10 + c) ; k × 101 ou k × 102 ; k × 99 ou k × 98, entiers — 5-008")],
  note="9 questions : factoriser pour obtenir 10 ou 100 (entiers, décimaux), factoriser, trouver un facteur commun, puis développer pour calculer (A2, qui manque : les modèles de 5e ne vont que dans le sens factoriser)."),
 dict(p=P2, g=None, r='distributivité', t='Bilan', m=[('053391dc', 1), ('98c41bde', 1), ('a869c2c1', 1), ('2de1b93d', 1), ('294c4316', 1)], ecrire=[
  ('A2', 2, ''), ('C5', 1, ''), ('M5', 1, ''), ('M6', 1, '')],
  note="5 de l'existant + 5 neufs (A2 ×2, C5, M5, M6) → 10."),
 # ── Partie 3 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P3, g='Diviser par un décimal', r='division', t='Cours', m=[], ecrire=[
  ('C6', 1, "Carte « Diviser par un nombre décimal » : on multiplie le dividende et le diviseur par 10, 100… pour que le diviseur soit entier, le quotient ne change pas ; 4,5 ÷ 0,3 = 45 ÷ 3 = 15 ; diviser par 0,1, c'est multiplier par 10 — 5-003"),
  ('C7', 2, "Vrai ou faux, 3 var. : « 7,2 ÷ 0,9 = 72 ÷ 9 » (vrai) ; « diviser par 0,5 donne un nombre plus petit » (faux) ; « 6 ÷ 0,1 = 0,6 » (faux, 60), nombres tirés — 5-003")],
  note="1 carte + 2 questions : le quotient qui ne change pas, et « diviser, ce n'est pas toujours rapetisser »."),
 dict(p=P3, g='Diviser par un décimal', r='division', t='Méthodes', m=[], ecrire=[
  ('M7', 2, "« Pour calculer 5,6 ÷ 0,07, par quoi multiplier les deux nombres ? » choix simple : 100 (pièges : 10 ; 1 000 ; on ne multiplie que 0,07), 2 var. (diviseur à 1 et à 2 décimales) — 5-003")],
  note="2 questions."),
 dict(p=P3, g='Diviser par un décimal', r='division', t='Applications', m=[('49e31496', 1), ('9c7978da', 2)], ecrire=[
  ('A3', 3, "Diviser par un décimal, 3 var. : entier ÷ décimal (12 ÷ 0,4) ; décimal ÷ 0,5 ou 0,25 ; en contexte (6 L en bouteilles de 0,75 L : combien de bouteilles ?) — 5-003")],
  note="6 questions : les deux modèles de 5e n'ont que 3 variations (deux décimaux, ÷ 0,1 ; 0,01 ; 0,001) ; A3 ajoute l'entier divisé par un décimal et un contexte."),
 dict(p=P3, g='Choisir et contrôler', r='Décimaux : calculs', t='Méthodes', m=[('ab4cf356', 3), ('eb5ecee6', 2), ('60ad8893', 2)], ecrire=[],
  note="7 questions sans calcul : choisir l'opération (partage, groupement, écart, prix × quantité), le résultat vraisemblable, les informations qui servent (60ad8893, 6e et 5e)."),
 dict(p=P3, g='Choisir et contrôler', r='Décimaux : calculs', t='Problèmes', m=[('c241cf63', 4), ('2aae946c', 2)], ecrire=[],
  note="6 questions : problèmes à deux opérations avec des décimaux (achat, monnaie rendue, partage du reste, ruban), et avec des données inutiles (2aae946c, 6e et 5e)."),
 dict(p=P3, g=None, r='Décimaux : calculs', t='Bilan', m=[('49e31496', 1), ('9c7978da', 1), ('ab4cf356', 2), ('eb5ecee6', 1), ('60ad8893', 1), ('c241cf63', 2), ('2aae946c', 1)], ecrire=[
  ('A3', 2, ''), ('C7', 1, ''), ('M7', 1, '')],
  note="9 de l'existant + 4 neufs (A3 ×2, C7, M7) → 13."),
 # ── Partie 4 ─────────────────────────────────────────────────────────────────────────────
 dict(p=P4, g='Programmes', r='Variables et instructions', t='Algorithmes', m=[('55615796', 3), ('5768bed7', 2)], ecrire=[],
  note="5 questions : prévoir ce que dit le lutin (priorités dans les blocs, 5-104), faire tracer une lettre à la tortue (séquencer, 5-100). Pas de bilan (un bilan ne contient pas de programme). d01396e6 (diviseurs et multiples avec un programme, 5-011) : au ch. 5, voir question 3."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["6"]).
PREPARATION = [
 dict(titre='Calculer avec des parenthèses en 6e', m=[('e0f6b04e', 2), ('6ca011c9', 1), ('26d4c7c5', 1), ('bf774c82', 1), ('571ca739', 1), ('26aceb03', 1)],
  note="7 questions de 6e (et CM) : une paire de parenthèses, deux paires, factoriser pour faire 10, 99 fois plus 1 fois, un produit déduit d'un autre, diviser un décimal par un entier."),
]

ECARTES = {
 'd01396e6': "diviseurs et multiples avec un programme (5-011, relié à ce chapitre) : sujet du ch. 5 (multiples et diviseurs)",
 '108b97fa / d793de49': "distributivité et produit décomposé de CM2-6e : 26d4c7c5 et bf774c82 suffisent en Préparation",
 '7f0fbff0, 590169c4': "quotients de 6e et CM2 : 26aceb03 suffit en Préparation",
}
