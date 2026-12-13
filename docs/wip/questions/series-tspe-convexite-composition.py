# Découpage et composition des séries de « Décrire la courbure d'une courbe : la convexité » (Tle spé)
# m = (id8, quantité) ou (id8, quantité, [variations retenues, depuis 0]) ; « ecrire » = modèles à écrire ;
# « note » = recommandation. r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# Variations écartées : ln (ch. 7), cos et sin dérivés (ch. 11), intégrales (ch. 13).
P1, P2 = 'Dériver une composée', 'Convexité'
S = [
 # ── Partie 1 ───────────────────────────────────────────────────────────────────────────────────────────────
 dict(p=P1, g='Composée de deux fonctions', r='fonctions composées', t='Cours', m=[('48a87e2f', 2)], ecrire=[
  "Carte : composée v∘u (on applique u, puis v), (v∘u)′ = (v′∘u) × u′, et les cas usuels : g(ax + b), eᵘ, uⁿ, √u — TSPE-408",
  "Choix : écrire f comme une composée (f(x) = e^(x² + 1) : u et v ? ; (v∘u)(x) ou (u∘v)(x) ? ; pièges : u et v échangés, produit au lieu de composée) (3 var.) ×2 — TSPE-407"],
  note="~5 questions. 48a87e2f (vrai ou faux : dériver e^(3x), (2x + 1)², e^(x²)) est de Tle comp. : niveau T_COMP accepté, comme aux chapitres 1, 3 et 6."),
 dict(p=P1, g='Composée de deux fonctions', r='fonctions composées', t='Méthodes', m=[], ecrire=[
  "Quelle formule pour dériver f ? (produit, quotient, composée v∘u, somme : (x² + 1)e^x, e^(x² + 1), √(3x − 1), x/(x² + 1)) (choix simple, 4 var.) ×2 — TSPE-413",
  "Dériver une composée : ranger les étapes (repérer u et v ; calculer u′ ; calculer v′ ; composer v′∘u ; multiplier par u′) (étapes à ranger, 2 var.) ×1 — TSPE-408"],
  note="~3 questions, choisir la démarche sans calculer."),
 dict(p=P1, g='Composée de deux fonctions', r='fonctions composées', t='Applications', m=[('bc1807a1', 2, [0, 1]), ('8b599a53', 3), ('50feeefd', 3, [0, 3, 4, 5, 6]), ('f52b93c4', 2, [0, 1, 4, 5]), ('da157de6', 2)], ecrire=[],
  note="12 questions : calculer (v∘u)(k) et (u∘v)(k) ; dériver g(ax + b) ; eᵘ, u² ; √u, uⁿ ; tangente à une composée. Écartées : ln (bc1807a1 v3, 50feeefd v2, v3, v8, v9), cos et sin (f52b93c4 v3, v4). Chaque modèle est un geste différent : je garderais tout."),
 dict(p=P1, g='Étude de fonctions', r='variations et extremums', t='Méthodes', m=[('b4096cd8', 1)], ecrire=[
  "Variations de eᵘ, uⁿ ou √u : de quoi dépend le signe de f′ ? (du signe de u′, car eᵘ > 0 ; de u′ et de uⁿ⁻¹ ; de u′, car √u > 0) (choix simple, 3 var.) ×2 — TSPE-416"],
  note="~3 questions. Groupe nommé « Étude de fonctions » : il réunit dérivée, limites et variations (TSPE-414 à 416)."),
 dict(p=P1, g='Étude de fonctions', r='variations et extremums', t='Applications', m=[('1a82084b', 3), ('74d73d4e', 2), ('806c10f4', 2, [1, 4, 5, 6]), ('d6eaa761', 1)], ecrire=[],
  note="8 questions : variations de uⁿ, eᵘ, √u (3 var.) ; fonction auxiliaire eˣ − ax − b, homographique ; limites avec l'exponentielle (rangées sous « Limites de fonctions ») ; limites d'une homographique dans son tableau. Écartés : 723779c8 et 7f13ca89 (ln, ch. 7)."),
 dict(p=P1, g=None, r='Dérivation', t='Bilan', m=[('48a87e2f', 1), ('bc1807a1', 1, [0, 1]), ('8b599a53', 1), ('50feeefd', 1, [0, 3, 4, 5, 6]), ('f52b93c4', 1, [0, 1, 4, 5]), ('da157de6', 1), ('b4096cd8', 1), ('1a82084b', 1), ('74d73d4e', 1), ('806c10f4', 1, [1, 4, 5, 6])], ecrire=[],
  note="10 de l'existant + les 4 neufs évaluables de la partie (sans la carte) → ~14. Ni démonstration, ni programme."),
 # ── Partie 2 ───────────────────────────────────────────────────────────────────────────────────────────────
 dict(p=P2, g='Dérivée seconde', r='dérivée seconde', t='Cours', m=[], ecrire=[
  "Carte : dérivée seconde f″ = (f′)′, notation, exemples (x³ → 6x, e^(kx) → k²e^(kx)) — TSPE-409",
  "Choix : f″ de x ↦ x³, de x ↦ e^(kx), de x ↦ ax² + bx + c ; pièges : (f′)² au lieu de (f′)′, f′ recopiée, k au lieu de k² (3 var.) ×2 — TSPE-409"],
  note="~3 questions. Aucun modèle de cours sur la dérivée seconde."),
 dict(p=P2, g='Dérivée seconde', r='dérivée seconde', t='Applications', m=[('a3fa892a', 3, [0, 1, 3]), ('c4775a3a', 4)], ecrire=[],
  note="7 questions : calculer f″ (polynôme, (ax + b)eˣ, ke^(ax)) ; plus grand intervalle de convexité ou de concavité par le signe de f″ (5 var.). Écartée : a3fa892a v3 (ln)."),
 dict(p=P2, g='Définition et caractérisations', r='caractérisations', t='Cours', m=[('12ed13ec', 2), ('eeb72d3a', 2, [0, 1, 2]), ('cfd13223', 2, [0, 1, 2]), ('a80a780f', 2, [0, 1, 2, 4])], ecrire=[
  "Carte : f convexe sur I = courbe en dessous de ses sécantes ; pour f deux fois dérivable, équivalences admises : au-dessus de ses tangentes, f′ croissante, f″ ≥ 0 ; concave = le contraire — TSPE-410"],
  note="~9 questions : sécantes, tangentes, croissance de f′, signe de f″ (2 de chaque). Un peu plus que la dizaine : chaque caractérisation du BO a sa paire."),
 dict(p=P2, g='Définition et caractérisations', r='caractérisations', t='Méthodes', m=[], ecrire=[
  "Que regarder pour la convexité de f ? on connaît l'expression de f (signe de f″) ; la courbe de f′ (sens de variation de f′) ; la courbe de f″ (signe de f″) ; le tableau de variations de f′ (choix simple, 4 var.) ×2 — TSPE-586",
  "Étudier la convexité de f : ranger les étapes (calculer f′ ; calculer f″ ; étudier le signe de f″ ; conclure sur chaque intervalle ; repérer les points d'inflexion) (étapes à ranger, 2 var.) ×1 — TSPE-420"],
  note="~3 questions. Aucune Méthode aujourd'hui."),
 dict(p=P2, g="Point d'inflexion", r="point d'inflexion", t='Cours', m=[('a80a780f', 1, [3])], ecrire=[
  "Carte : point d'inflexion = la courbe traverse sa tangente ; la convexité change ; f″ s'annule en changeant de signe ; f′ change de sens de variation — TSPE-412",
  "Vrai ou faux : f″(a) = 0 suffit (faux, x ↦ x⁴) ; en un point d'inflexion la courbe traverse sa tangente (vrai) ; en un point d'inflexion f′ admet un extremum (vrai) ; un point d'inflexion est un extremum de f (faux) (4 var.) ×2 — TSPE-412"],
  note="~3 questions."),
 dict(p=P2, g="Point d'inflexion", r="point d'inflexion", t='Applications', m=[('08f9ad7b', 3), ('98f9d4b2', 2), ('9102bbb0', 2), ('5ffe398a', 2)], ecrire=[],
  note="9 questions : abscisse (ou ordonnée) par le calcul (4 var.) ; lu sur la courbe de f, de f′, de f″. Rien à écrire."),
 dict(p=P2, g='Lectures graphiques', r='Convexité', t='Applications', m=[('37ce7759', 2), ('e3e19d28', 2), ('225c8682', 2), ('91841156', 1), ('02253f0a', 1), ('21840f6c', 2), ('eeb72d3a', 1, [3, 4]), ('cfd13223', 1, [3])], ecrire=[],
  note="12 questions : convexité lue sur la courbe de f, de f′, de f″ ; signe de f′(a) ou f″(a) ; reconnaître f à partir de f″ ; allure à partir de tableaux (TSPE-418) ; tangente et position ; tableau de f′. Un peu plus que la dizaine : chaque courbe (f, f′, f″, tableaux) est un point distinct du BO."),
 dict(p=P2, g='Inégalités de convexité', r='inégalités de convexité', t='Méthodes', m=[], ecrire=[
  "Pour montrer eˣ ≥ x + 1 (ou x² ≥ 2ax − a², √x ≤ (x + 1)/2) : quelle tangente et quelle propriété ? (choix simple, 3 var.) ×1 — TSPE-417",
  "Démontrer une inégalité par la convexité : ranger les étapes (f″ ≥ 0 donc f convexe ; équation de la tangente en a ; la courbe est au-dessus de ses tangentes ; conclure) (étapes à ranger, 2 var.) ×1 — TSPE-417"],
  note="~2 questions."),
 dict(p=P2, g='Inégalités de convexité', r='inégalités de convexité', t='Applications', m=[('e814175b', 4, [0, 2, 3, 4, 5])], ecrire=[],
  note="4 questions : déduire une inégalité de la convexité et d'une tangente (exp, carré, racine, polynôme). Écartées : v2 et v7 (ln). Courte, mais tout ce qui compte."),
 dict(p=P2, g='Inégalités de convexité', r='inégalités de convexité', t='Démonstrations', m=[('aa8e1716', 4)], ecrire=[],
  note="4 questions : la démonstration du BO (TSPE-421), courbe au-dessus de ses tangentes si f″ ≥ 0, ses 4 variations."),
 dict(p=P2, g='Convexité en situation', r='Convexité', t='Problèmes', m=[], ecrire=[
  "Épidémie : nombre de malades f(t) donné (logistique ou polynôme) ; calculer f″, trouver le point d'inflexion, interpréter (« la propagation commence à ralentir ») (cases puis choix, 2 var.) ×2 — TSPE-420",
  "Coût de production C(q) convexe : coût marginal croissant, coût moyen ; lire la convexité, interpréter (cases puis choix, 2 var.) ×2 — TSPE-420"],
  note="~4 questions. TSPE-420 n'a que c4775a3a, qui est un calcul sans contexte."),
 dict(p=P2, g=None, r='Convexité', t='Bilan', m=[('a3fa892a', 1, [0, 1, 3]), ('c4775a3a', 1), ('12ed13ec', 1), ('eeb72d3a', 1, [0, 1, 2]), ('cfd13223', 1, [0, 1, 2]), ('a80a780f', 1, [0, 1, 2, 4]), ('08f9ad7b', 1), ('98f9d4b2', 1), ('9102bbb0', 1), ('5ffe398a', 1), ('37ce7759', 1), ('e3e19d28', 1), ('225c8682', 1), ('21840f6c', 1), ('e814175b', 1, [0, 2, 3, 4, 5])], ecrire=[],
  note="15 de l'existant + les 8 neufs évaluables de la partie (sans les cartes) → ~23. Sans aa8e1716 (démonstration)."),
 dict(p=P2, g='Pour aller plus loin', r='Convexité', t='Problèmes', m=[('9a8bf09c', 3, [0, 1, 2]), ('fdbc6cb0', 2, [0, 3]), ('8ce83078', 1, [2])], ecrire=[],
  note="6 questions, hors bilan : dérivée n-ième (TSPE-423, rangée sous « Dérivation ») ; courbe de Lorenz (TSPE-422) ; inégalité arithmético-géométrique appliquée (TSPE-424). Écartées : 9a8bf09c v4 (sin), fdbc6cb0 v2, v3 (intégrales, ch. 13), 8ce83078 v1, v2, v4 (ln)."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["1_SPE"]) : modèles publiés de 1re spé.
PREPARATION = [
 dict(titre='Dériver avec les formules de 1re', m=[('74d77343', 2), ('8997f7c6', 2), ('f1440b52', 2)],
  note="6 questions de 1re spé : dérivées usuelles et opérations, produit, quotient : ce qu'on compose dans ce chapitre."),
 dict(titre='Tangente et sens de variation', m=[('05387201', 2), ('17f64f63', 2), ('782bf7f8', 2)],
  note="6 questions de 1re spé : équation de tangente, signe de f′ et variations de f, variations lues sur la courbe de f′ : la convexité se lit avec les mêmes objets."),
]

# Modèles retenus sans erreur prévue (question:specs), à compléter dans le lot.
SANS_ERREUR = ['05387201', '08f9ad7b', '50feeefd', '5ffe398a', '74d77343', '806c10f4', '8997f7c6', '8b599a53',
 '8ce83078', '9102bbb0', '9a8bf09c', 'a3fa892a', 'aa8e1716', 'bc1807a1', 'c4775a3a', 'f1440b52', 'f52b93c4', 'fdbc6cb0']
