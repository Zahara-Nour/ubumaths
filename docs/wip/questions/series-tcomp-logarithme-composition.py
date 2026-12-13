# Découpage et composition des séries de « Résoudre quand l'inconnue est en exposant : le logarithme » (Tle comp.)
# m = (id8, quantité) ou (id8, quantité, [variations retenues, numérotées depuis 0]) ;
# « ecrire » = modèles à écrire (N1…N15, phase 0 du lot) ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# t = 'Bilan' : un exemplaire de chaque modèle évaluable des séries de la partie (ni carte, ni algorithme,
# ni démonstration), plus une question de chaque neuf évaluable. t = 'Préparation' : section « Préparation ».
P1, P2, P3 = 'La fonction logarithme', 'Calculer avec ln', 'Dériver et étudier'
S = [
 # --- Partie 1 : La fonction logarithme --------------------------------------------------------------------
 dict(p=P1, g='Définition de ln', r="réciproque de l'exponentielle", t='Cours',
  m=[('b52763c5', 1, [2])], ecrire=[
  "N1 Carte : ln réciproque de exp ; pour x > 0, ln x = y ⟺ x = eʸ ; e^(ln x) = x, ln(eʸ) = y ; ln 1 = 0, ln e = 1 ; ln défini sur ]0 ; +∞[ seulement — TCOMP-224",
  "N2 Cours : définition de ln (choix simple, 4 var. : ln x = a ⟺ ?, ln 1, ln e, ensemble de définition) ×3 — TCOMP-224"],
  note="5 questions. Aucune carte ni question de cours de Tle comp. sur la définition ; b52763c5 (ch. 2) nomme ln comme réciproque de exp."),
 dict(p=P1, g='Définition de ln', r="réciproque de l'exponentielle", t='Applications',
  m=[('1a57c0a4', 5), ('66f033c1', 1, [0])], ecrire=[],
  note="6 questions : ln(eᵏ), e^(ln k), e^(n ln b), ln(1/eᵏ), e^(−ln k), puis eˣ = b donne x = ln b (renvoyé ici par le ch. 2)."),
 dict(p=P1, g='Courbe de ln', r='courbe', t='Cours',
  m=[('9ad36217', 2), ('74b103a8', 1), ('86c59a05', 2, [0, 3])], ecrire=[
  "N3 Carte : courbe de ln — strictement croissante sur ]0 ; +∞[, passe par (1 ; 0) et (e ; 1), ln x < 0 sur ]0 ; 1[ et > 0 sur ]1 ; +∞[, symétrique de celle de exp par rapport à y = x — TCOMP-225"],
  note="6 questions : symétrie avec exp, reconnaître la courbe, sens de variation, 0 < a < b ⟹ ln a < ln b (86c59a05, Tle spé)."),
 dict(p=P1, g='Courbe de ln', r='courbe', t='Applications',
  m=[('86c59a05', 2, [1, 2]), ('04f3fc54', 1, [1])], ecrire=[],
  note="3 questions : comparer ln a et ln b, signe de ln a, nombre de solutions de ln x = k sur la courbe (la variation de ln que le ch. 2 n'a pas prise). Courte, rien d'autre à y vérifier."),
 dict(p=P1, g='Limites de ln', r='limites usuelles', t='Cours',
  m=[('e49adb14', 4, [0, 1, 2, 3])], ecrire=[
  "N4 Carte : limites de ln — +∞ en +∞, −∞ en 0 (x > 0) ; asymptote verticale x = 0 ; pas de limite en −∞ (ln n'y est pas définie) — TCOMP-338"],
  note="5 questions : les limites en +∞ et en 0, « en −∞ n'a pas de sens », asymptote lue sur la courbe (renvoyé ici par le ch. 2)."),
 dict(p=P1, g='Limites de ln', r='limites usuelles', t='Applications',
  m=[('e49adb14', 1, [4]), ('a6b6db45', 1), ('99326dee', 4, [0, 1, 2, 3])], ecrire=[],
  note="6 questions : a + b ln x en +∞ et en 0, ln x + axⁿ, axⁿ ln x en +∞, a ln x / xⁿ en 0 — opérations sur les limites, jamais de forme indéterminée (99326dee, Tle spé ; ses variations 4 et 5, par composition, écartées)."),
 dict(p=P1, g=None, r='Fonctions', t='Bilan', m='BILAN', ecrire=[]),

 # --- Partie 2 : Calculer avec ln --------------------------------------------------------------------------
 dict(p=P2, g='Propriétés de ln', r='propriétés algébriques', t='Cours',
  m=[('7c8b341b', 5)], ecrire=[
  "N5 Carte : équation fonctionnelle ln(ab) = ln a + ln b ; conséquences ln(1/a) = −ln a, ln(a/b) = ln a − ln b, ln(aⁿ) = n ln a, ln √a = ½ ln a ; et l'erreur ln(a + b) ≠ ln a + ln b — TCOMP-226"],
  note="6 questions : les cinq formules, parmi les erreurs typiques."),
 dict(p=P2, g='Propriétés de ln', r='propriétés algébriques', t='Méthodes', m=[], ecrire=[
  "N6 Méthode : quelle propriété pour transformer cette écriture ? (ln 12 en ln 2 et ln 3 → produit et puissance ; ln a + ln b − ln c → produit et quotient ; ln(1/a²) → inverse et puissance ; ln √a → racine) (choix simple, 4 var.) ×3 — TCOMP-236"],
  note="3 questions. Aucune méthode aujourd'hui."),
 dict(p=P2, g='Propriétés de ln', r='propriétés algébriques', t='Applications',
  m=[('ffd5c051', 7)], ecrire=[],
  note="7 questions : écrire en fonction de ln 2 et ln 3, regrouper en ln n, ln(1/aⁿ), ln √a, quotient de logarithmes, k ln x."),
 dict(p=P2, g='Propriétés de ln', r='propriétés algébriques', t='Démonstrations',
  m=[('8d478fb8', 4), ('2fdb4844', 4)], ecrire=[],
  note="8 questions : les deux démonstrations du BO (ln(ab), ln(1/a)), à trous puis à ranger."),
 dict(p=P2, g='Équations et inéquations avec ln', r='équations et inéquations', t='Méthodes', m=[], ecrire=[
  "N7 Méthode : résoudre ln(u) = ln(v) ou e^(ax + b) = k — étapes à ranger (conditions d'existence, appliquer exp ou ln, résoudre, garder les solutions du domaine) (2 var.) ×2 — TCOMP-238",
  "N8 Méthode : inéquation avec ln ou exp — appliquer ln ou exp ? le sens change-t-il ? (ln x < a, e^(−x) ⩾ k, ln(ax + b) ⩽ 0, diviser par ln q < 0) (choix simple, 4 var.) ×3 — TCOMP-345"],
  note="5 questions. Aucune méthode aujourd'hui."),
 dict(p=P2, g='Équations et inéquations avec ln', r='équations et inéquations', t='Applications',
  m=[('d3301f2d', 5, [0, 1, 2, 3, 5]), ('66f033c1', 1, [1]), ('14036c68', 5)], ecrire=[],
  note="11 questions, un peu plus d'une dizaine parce que la série porte deux points du BO (équations, inéquations) : ln x = a, ln(ax + b) = c, 2 ln x = ln a, e^(ax) = b, ln u = ln v (avec ∅), e^(ax + b) = k ; ln x < a, ln x ⩾ a, ln(ax + b) ⩽ 0, e^(±ax) < b. d3301f2d v4 ((eˣ)ᵘ = eᵛ, sans ln) écartée ; f0a6ec4e (eˣ > b) doublon de 14036c68 v3."),
 dict(p=P2, g='Équations et inéquations avec ln', r='équations et inéquations', t='Problèmes',
  m=[('28ede1b8', 3)], ecrire=[
  "N9 Problème : durée avant de passer un seuil — concentration d'un médicament C₀e^(−kt) < s, refroidissement T(t) = 20 + a e^(−kt) < s, population N₀e^(kt) > s ; valeur exacte puis arrondie (case, 3 var.) ×3 — TCOMP-345"],
  note="6 questions : demi-vie, doublement (28ede1b8, Tle spé) et durée avant un seuil."),
 dict(p=P2, g='Seuils', r='seuil', t='Méthodes', m=[], ecrire=[
  "N10 Méthode : plus petit n tel que qⁿ < s — étapes à ranger (appliquer ln, ln qⁿ = n ln q, diviser par ln q < 0 donc le sens change, plus petit entier au-dessus) (2 var. : 0 < q < 1, q > 1) ×2 — TCOMP-239"],
  note="2 questions. Aucune méthode aujourd'hui."),
 dict(p=P2, g='Seuils', r='seuil', t='Applications',
  m=[('f1963ef2', 4)], ecrire=[],
  note="4 questions : qⁿ < 10⁻ᵗ, capital qui double, seuil d'une suite arithmético-géométrique (renvoyé ici par le ch. 1)."),
 dict(p=P2, g='Seuils', r='seuil', t='Problèmes',
  m=[('4ee9a359', 3, [0, 1, 3])], ecrire=[
  "N11 Problème : seuil d'une évolution à taux fixe — dépréciation d'une voiture (valeur sous un montant), population qui baisse de t % par an, dose de médicament restante après n prises (case, 3 var.) ×3 — TCOMP-239"],
  note="6 questions : « au moins un succès » avec probabilité ⩾ s, 1 − (1 − p)ⁿ (Tle spé, renvoyé ici par le ch. 3 ; v2 compare deux jeux, v4 est en Python : écartées), et seuils d'évolutions à taux fixe."),
 dict(p=P2, g='Calculer un logarithme', r='propriétés algébriques', t='Algorithmes',
  m=[('f455700a', 3), ('a1d2cb60', 3), ('baf6dc34', 3), ('4f95bcc7', 1, [0])], ecrire=[],
  note="10 questions, les deux exemples d'algorithme du BO (thème « Approche historique ») : Briggs (faire tourner, compléter, la propriété utilisée, puis écrire) et Brouncker pour ln 2 (faire tourner, compléter, reconnaître ln 2, écrire). f455700a, baf6dc34 et 4f95bcc7 sont de Tle spé."),
 dict(p=P2, g=None, r='Logarithmes', t='Bilan', m='BILAN', ecrire=[]),

 # --- Partie 3 : Dériver et étudier ------------------------------------------------------------------------
 dict(p=P3, g='Dérivée de ln', r='dérivée', t='Cours',
  m=[('9de80159', 2)], ecrire=[
  "N12 Carte : ln′(x) = 1/x sur ]0 ; +∞[, donc ln strictement croissante ; (ln u)′ = u′/u pour u > 0 dérivable ; exemple ln(x² + 1) — TCOMP-227"],
  note="3 questions : ln′(x) = 1/x dans les deux sens."),
 dict(p=P3, g='Dérivée de ln', r='dérivée', t='Applications',
  m=[('723779c8', 4)], ecrire=[],
  note="4 questions : a ln x + bx + c, x ln x, ln x / x, (ln x)² (renvoyé ici par le ch. 2)."),
 dict(p=P3, g='Dérivée de ln', r='dérivée', t='Démonstrations',
  m=[('2d8d1efd', 4)], ecrire=[],
  note="4 questions : la démonstration du BO (dérivée de ln, dérivabilité admise)."),
 dict(p=P3, g='Dérivée de ln u', r='fonctions composées', t='Méthodes', m=[], ecrire=[
  "N13 Méthode : quelle formule pour dériver cette fonction ? (ln(x² + 1) → (ln u)′ = u′/u ; x ln x → produit ; ln x / x → quotient ; (ln x)² → (u²)′ = 2u′u) (choix simple, 4 var.) ×3 — TCOMP-342"],
  note="3 questions. Aucune méthode aujourd'hui."),
 dict(p=P3, g='Dérivée de ln u', r='fonctions composées', t='Applications',
  m=[('ae42147e', 5), ('50feeefd', 3, [1, 2, 7, 8])], ecrire=[],
  note="8 questions : ln(ax + b), ln(x² + c), ln(x² + bx + c), ln(eˣ + a), domaine de ln(ax + b) ; et ln(xⁿ) (50feeefd, variations en ln seulement)."),
 dict(p=P3, g='Dérivée de ln u', r='fonctions composées', t='Démonstrations',
  m=[('9b1aab7c', 4)], ecrire=[],
  note="4 questions : la démonstration du BO (dérivée de ln u)."),
 dict(p=P3, g='Étudier une fonction avec ln', r='Logarithmes', t='Méthodes', m=[], ecrire=[
  "N14 Méthode : variations d'une fonction avec ln — étapes à ranger (domaine ]0 ; +∞[, dériver, réduire au même dénominateur x, signe du numérateur car x > 0, tableau de variations) (2 var. : x − a ln x, a ln x − bx) ×2 — TCOMP-227"],
  note="2 questions. Aucune méthode aujourd'hui."),
 dict(p=P3, g='Étudier une fonction avec ln', r='Logarithmes', t='Applications',
  m=[('7f13ca89', 5), ('2491dd75', 1, [3])], ecrire=[],
  note="6 questions : intervalle de croissance de x − a ln x, a ln x − bx, x ln x − ax, tableau complet (renvoyé ici par le ch. 2), nombre de solutions de x − a ln x = k."),
 dict(p=P3, g='Étudier une fonction avec ln', r='Logarithmes', t='Problèmes', m=[], ecrire=[
  "N15 Problème : optimiser avec ln — bénéfice B(x) = ax − b − c ln x (ou coût moyen), x quantité produite : dériver, trouver le maximum ou le minimum, l'interpréter (cases, 3 var.) ×3 — TCOMP-227"],
  note="3 questions. Aucun problème d'étude de fonction avec ln en Tle comp. aujourd'hui."),
 dict(p=P3, g=None, r='Fonctions', t='Bilan', m='BILAN', ecrire=[]),

 # --- Préparation -------------------------------------------------------------------------------------
 dict(p='Préparation', g='La fonction exponentielle (rappels de 1re)', r=None, t='Préparation',
  m=[('c24d21e1', 1), ('e36e6b45', 1), ('e6b429b4', 1), ('6137a555', 1), ('49e4a5eb', 1), ('d4c6df76', 1),
     ('3eb2a96c', 1), ('6fe11613', 1), ('7179a3b5', 1), ('6a5e58da', 1)], ecrire=[],
  note="10 questions de 1re spé : propriétés algébriques de exp, sens de variation, courbe, eᵘ = eᵛ et eᵘ < eᶜ. C'est ce que ln « renverse » : chaque propriété de ln se démontre par celle de exp."),
]

ECARTES = {
    'f0a6ec4e': 'eˣ > b, e⁻ˣ ⩾ k : doublon de 14036c68 v3 et v4',
    'd3301f2d#4': '(eˣ)ᵘ = eᵛ : sans ln',
    '99326dee#4': 'limite par composition ln(axⁿ + k) : Tle spé',
    '99326dee#5': 'limite par composition ln(k + a/xⁿ) : Tle spé',
    '50feeefd#0': 'eᵘ : ch. 2',
    '50feeefd#3': 'u² : ch. 2',
    '50feeefd#4': 'u² : ch. 2',
    '50feeefd#5': 'eᵘ : ch. 2',
    '50feeefd#6': '(ax + b)eᵐˣ : ch. 2',
    '4ee9a359#2': 'compare deux jeux, sans seuil',
    '4ee9a359#4': 'Python : pas dans un problème',
    '4f95bcc7#1': 'seuil de précision de Brouncker : une écriture suffit',
    '4f95bcc7#2': 'liste des sommes de Brouncker : une écriture suffit',
    'a6e58402': "ensemble de définition de ln(u) : Tle spé (ae42147e v4 suffit pour ln(ax + b))",
    '2cef3442': 'croissances comparées : Tle spé, hors BO de Tle comp.',
    '97309b20': 'fonction x ↦ xᵃ : Tle spé',
    '04f3fc54': 'autres variations au ch. 2 (allure des courbes de référence)',
    '2491dd75': 'autres variations au ch. 2 (TVI)',
    '17f35a67': 'ajustement par z = ln y : ch. 5',
    '4c1a5c19': 'valeurs approchées de ln 2 en Python : ch. 1',
    'f8d3aff1': 'Newton : ch. 2 (écarté pour la même raison)',
    'b52763c5': 'autres variations au ch. 2',
    'a5446ab7': 'carte de la réciproque : ch. 2',
    '52b884ee': 'logarithme décimal : Tle techno',
    '10bd7075': 'logarithme décimal : Tle techno',
    'becf24bc': 'logarithme décimal : Tle techno (f1963ef2 en ln)',
    '9834f4cd': 'logarithme décimal : Tle techno',
    'ceeba3f8': 'logarithme décimal : Tle techno',
    '22bbd82a': 'logarithme décimal : Tle techno',
    'dc269779': 'logarithme décimal : Tle techno',
    'af24839d': 'logarithme décimal : Tle techno',
}
CARTES = set()
