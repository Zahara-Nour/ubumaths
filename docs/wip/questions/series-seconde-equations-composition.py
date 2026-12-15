# Découpage et composition des séries de « Trouver toutes les solutions : équations et inéquations » (2de)
# m = (id8, quantité[, variations retenues, depuis 0]) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre) ; g = nom de groupe.
# « compléter » = modèle publié retenu sans erreur prévue sur une case d'écriture (complété dans le lot).
P1, P2 = 'Équations', 'Inégalités et inéquations'
S = [
 # ── Partie 1 : équations ──────────────────────────────────────────────────────────────────
 dict(p=P1, g='Équations du premier degré', r='Équations : premier degré', t='Cours', m=[], ecrire=[
  "C1 Carte « Équations du premier degré » : une solution = un nombre qui rend l'égalité vraie ; on obtient une équation équivalente (mêmes solutions) en ajoutant un même nombre aux deux membres, en les multipliant par un même nombre NON NUL ; ax = b avec a ≠ 0 : S = {b/a} ; ax + b = cx + d : regrouper les x d'un côté ; 0x = b : aucune solution (b ≠ 0) ou tout ℝ (b = 0) — 2-265",
  "C2 Vrai ou faux : « 3 est solution de 2x + 1 = 7 » (vrai) ; « multiplier les deux membres par 0 donne une équation équivalente » (faux) ; « l'équation 5x = 0 n'a pas de solution » (faux, S = {0}) ; « l'équation 2x + 3 = 2x + 5 a pour ensemble de solutions ℝ » (faux, ∅) ; « résoudre une équation, c'est trouver toutes ses solutions » (vrai) (vrai/faux, 5 var.) ×2 — 2-265"],
  note="3 questions, toutes neuves : aucun Cours d'équations publié (2de ni collège)."),
 dict(p=P1, g='Équations du premier degré', r='Équations : premier degré', t='Méthodes', m=[], ecrire=[
  "M1 « Quelle première étape ? » : x + 7 = 3 → soustraire 7 ; −4x = 12 → diviser par −4 ; 5x − 2 = 3x + 8 → soustraire 3x (regrouper les x) ; 3(x − 1) = 2x → développer ; x/5 = 2 → multiplier par 5 (pièges : diviser par 4 au lieu de −4, ajouter 7, diviser par 5 avant de regrouper) (choix simple, 5 var.) ×2 — 2-279"],
  note="2 questions, sans calcul : choisir l'opération qui isole x."),
 dict(p=P1, g='Équations du premier degré', r='Équations : premier degré', t='Applications',
  m=[('58984eff', 1), ('4563f7c5', 2), ('e8ce1278', 2), ('834c734f', 3, [0, 1, 2, 3, 5]), ('7560468d', 1, [0]), ('206a24c4', 1), ('911fab6d', 1, [0])], ecrire=[],
  note="11 questions, dans l'ordre du BO : a + x = b (2-430), ax = b (2-429), ax + b = 0 (2-265), ax + b = cx + d (2-279 : entiers, parenthèses, k − (…), x² qui s'élimine ; v4 fraction et v6 « ligne par ligne » écartées, la série est déjà longue) ; vérifier qu'un nombre est solution (7560468d v0) ; trouver l'erreur dans une résolution ; « 3x + 2 = 5, combien vaut 6x + 4 ? » (911fab6d v0, l'équivalence sans résoudre). À compléter : 58984eff, 4563f7c5, e8ce1278, 834c734f (v0, v1, v2, v3, v5)."),
 dict(p=P1, g='Équations du premier degré', r='Équations : premier degré', t='Problèmes',
  m=[('c178b28c', 3), ('bf8a9d2d', 2, [2, 3])], ecrire=[],
  note="5 questions : deux salles de sport, aire d'un carré agrandi, périmètre d'un rectangle (c178b28c, 2-279) ; paniers à 2 et 3 points, deux-roues et voitures (bf8a9d2d v2, v3, 4e-3e : une inconnue, deux contraintes, avant les systèmes du ch. 11). Tous ont leurs erreurs prévues."),
 dict(p=P1, g='Implication et équivalence', r='Implication et équivalence', t='Cours', m=[], ecrire=[
  "C3 Carte « Implication et équivalence » : « si P, alors Q » (P ⟹ Q) : quand P est vraie, Q l'est ; P ⟺ Q : P ⟹ Q et Q ⟹ P ; résoudre une équation = enchaîner des équivalences, pour ne perdre ni ajouter aucune solution ; x = 3 ⟹ x² = 9, mais pas l'inverse (x = −3) ; un contre-exemple suffit à montrer qu'une implication est fausse — 2-213, 2-409",
  "C4 Vrai ou faux : « x = 2 ⟹ x² = 4 » (vrai) ; « x² = 4 ⟹ x = 2 » (faux, contre-exemple −2) ; « 2x = 6 ⟺ x = 3 » (vrai) ; « x > 3 ⟹ x > 5 » (faux) ; « P ⟺ Q signifie que P et Q sont vraies » (faux : vraies ou fausses ensemble) (vrai/faux, 5 var.) ×2 — 2-410"],
  note="3 questions, toutes neuves. Le Cours « réciproque et contraposée » (9aec6ec0, 83bf3884) est déjà au ch. 3 ; celui-ci est l'équivalence au service de la résolution."),
 dict(p=P1, g='Implication et équivalence', r='Implication et équivalence', t='Applications',
  m=[('214f7500', 2), ('75d0fc89', 1), ('e05203b0', 1)], ecrire=[],
  note="4 questions, toutes à choix : écrire une propriété en « si…, alors… », reconnaître une implication vraie (2-213) ; implication ou équivalence ? (2-409) ; « si x > a, alors x > b » vraie ? (2-410)."),
 dict(p=P1, g='Produit nul et équation x² = a', r='Équations : produit et quotient', t='Cours', m=[], ecrire=[
  "C5 Carte « Produit nul et x² = a » : un produit est nul si et seulement si l'un de ses facteurs est nul : A(x)B(x) = 0 ⟺ A(x) = 0 ou B(x) = 0 ; pour s'en servir, il faut un produit égal à 0 (factoriser, tout passer d'un côté) ; x² = a : deux solutions √a et −√a si a > 0, une seule (0) si a = 0, aucune si a < 0 — 2-267, 2-281",
  "C6 Vrai ou faux : « (x − 2)(x + 5) = 0 a pour solutions 2 et −5 » (vrai) ; « x² = 9 a pour seule solution 3 » (faux) ; « x² = −4 n'a pas de solution » (vrai) ; « (x − 1)(x + 2) = 3 ⟺ x − 1 = 3 ou x + 2 = 3 » (faux) ; « x² = 5x : on divise par x et x = 5 est la seule solution » (faux, 0 aussi) (vrai/faux, 5 var.) ×2 — 2-267"],
  note="3 questions, toutes neuves."),
 dict(p=P1, g='Produit nul et équation x² = a', r='Équations : produit et quotient', t='Méthodes', m=[], ecrire=[
  "M2 « Comment résoudre ? » : (2x − 1)(x + 3) = 0 → produit nul ; x² = 7 → x = √7 ou x = −√7 ; 4x − 3 = 2x + 1 → premier degré, isoler x ; x² = 3x → tout passer à gauche et factoriser x(x − 3) = 0 ; (x + 1)² − 4 = 0 → factoriser par a² − b² ; (x − 1)(x + 2) = 5 → ni produit nul ni premier degré : développer et réduire d'abord (pièges : « diviser par x », « x = √7 seul », produit nul sur un produit égal à 5) (choix simple, 6 var.) ×3 — 2-267"],
  note="3 questions, sans calcul : reconnaître la forme et choisir la démarche. « Choisir la forme adaptée » (ch. 4) sert ici."),
 dict(p=P1, g='Produit nul et équation x² = a', r='Équations : produit et quotient', t='Applications',
  m=[('bb3b8e76', 4), ('ac9579d6', 4)], ecrire=[],
  note="8 questions : produit nul, déjà factorisé ou à factoriser (facteur commun, a² − b², ax² = bx) (2-267) ; x² = a avec a carré parfait, quelconque, négatif, k²m, ax² ± b = 0, (x − c)² = k (2-281). À compléter : bb3b8e76 v0 à v6, ac9579d6 v0 à v6."),
 dict(p=P1, g=None, r='Algèbre', t='Bilan',
  m=[('58984eff', 1), ('4563f7c5', 1), ('e8ce1278', 1), ('834c734f', 2, [0, 1, 2, 3, 5]), ('206a24c4', 1), ('c178b28c', 1),
     ('214f7500', 1), ('75d0fc89', 1), ('bb3b8e76', 2), ('ac9579d6', 2)], ecrire=[],
  note="13 de l'existant + 5 neufs évaluables (C2, M1, C4, C6, M2) → 18. Rangé sous « Algèbre », nœud commun lu en base aux deux groupes d'équations ; le groupe « Implication et équivalence » est sous la branche « Logique », sans ancêtre commun (comme « Et, ou et intervalles » au ch. 1)."),
 # ── Partie 2 : inégalités et inéquations ─────────────────────────────────────────────────
 dict(p=P2, g='Règles de calcul sur les inégalités', r='règles de calcul', t='Cours', m=[], ecrire=[
  "C7 Carte « Règles de calcul sur les inégalités » : ajouter (ou soustraire) un même nombre aux deux membres garde le sens ; multiplier (ou diviser) par un nombre strictement positif garde le sens, par un nombre strictement négatif change le sens ; on peut ajouter membre à membre deux inégalités de même sens, pas les soustraire ; lien : f(x) = mx + p croissante si m > 0, décroissante si m < 0 — 2-263, 2-424",
  "C8 Vrai ou faux : « si a < b, alors −3a < −3b » (faux) ; « si a < b, alors a − 5 < b − 5 » (vrai) ; « si a < b et c < d, alors a + c < b + d » (vrai) ; « si a < b et c < d, alors a − c < b − d » (faux) ; « si a < b, alors a/2 < b/2 » (vrai) (vrai/faux, 5 var.) ×2 — 2-424"],
  note="3 questions, toutes neuves."),
 dict(p=P2, g='Règles de calcul sur les inégalités', r='règles de calcul', t='Méthodes', m=[], ecrire=[
  "M3 « Comment encadrer ? » : connaissant un encadrement de a et de b → a + b : ajouter les bornes ; a − b : ajouter l'encadrement de −b (bornes croisées) ; −2a : multiplier par −2 et retourner l'encadrement ; 3a + 1 : multiplier par 3 puis ajouter 1 ; f(x) = −x + 4 sur [1 ; 3] : f décroissante, les bornes s'échangent (pièges : soustraire les bornes dans l'ordre, garder le sens avec −2) (choix simple, 5 var.) ×2 — 2-424"],
  note="2 questions, sans calcul."),
 dict(p=P2, g='Règles de calcul sur les inégalités', r='règles de calcul', t='Applications',
  m=[('57585d68', 2), ('d15b096f', 3)], ecrire=[],
  note="5 questions : encadrer a + b et a − b (2-263) ; quel symbole après ×k, encadrer mx + p, m positif ou négatif (2-424, lien avec le sens de variation affine). À compléter : 57585d68 v0, v1, d15b096f v1, v2."),
 dict(p=P2, g='Inéquations du premier degré', r='Inéquations : premier degré', t='Cours', m=[], ecrire=[
  "C9 Carte « Inéquations du premier degré » : l'ensemble des solutions est un intervalle (ou ∅, ou ℝ) ; on résout comme une équation, mais le sens change quand on multiplie ou divise par un nombre négatif ; inégalité stricte → crochet ouvert, large → crochet fermé ; ax + b > 0 avec a > 0 : x > −b/a, S = ]−b/a ; +∞[ ; « au plus » → ⩽, « au moins » → ⩾ — 2-266, 2-280",
  "C10 Vrai ou faux : « −2x < 6 ⟺ x < −3 » (faux) ; « l'ensemble des solutions de x ⩾ 4 est [4 ; +∞[ » (vrai) ; « l'ensemble des solutions de 3x + 1 > 0 est ]−∞ ; −1/3[ » (faux) ; « une inéquation du premier degré a toujours une seule solution » (faux) ; « “au plus 20 €” se traduit par ⩽ 20 » (vrai) (vrai/faux, 5 var.) ×2 — 2-266"],
  note="3 questions, toutes neuves."),
 dict(p=P2, g='Inéquations du premier degré', r='Inéquations : premier degré', t='Méthodes', m=[], ecrire=[
  "M4 « Quelle étape, et le sens change-t-il ? » : −3x + 5 > 11 → soustraire 5, le sens ne change pas ; −3x > 6 → diviser par −3, le sens change ; 2x − 1 ⩽ 5x + 8 → soustraire 5x des deux côtés ; x/4 ⩾ −2 → multiplier par 4, le sens ne change pas ; −x < 7 → multiplier par −1, le sens change (pièges : changer le sens en soustrayant un nombre négatif, le garder en divisant par −3) (choix simple, 5 var.) ×2 — 2-280"],
  note="2 questions, sans calcul."),
 dict(p=P2, g='Inéquations du premier degré', r='Inéquations : premier degré', t='Applications',
  m=[('29d74cf6', 1), ('cf796fab', 2), ('75439740', 2), ('bb5fa6ef', 3), ('2a98fb0b', 1), ('7560468d', 1, [1])], ecrire=[],
  note="10 questions : a + x ⩾ b (2-432), ax ⩾ b (2-431), ax + b > 0 avec a positif puis négatif (2-266), ax + b ⩾ cx + d (2-280 : entiers, parenthèses, quotient) ; position relative de deux droites (2-280 en graphique) ; ces nombres sont-ils solutions d'une inéquation (7560468d v1). À compléter : 29d74cf6, cf796fab, 75439740, bb5fa6ef (v0 à v4)."),
 dict(p=P2, g='Inéquations du premier degré', r='Inéquations : premier degré', t='Problèmes',
  m=[('ab668c94', 4), ('911fab6d', 1, [1])], ecrire=[],
  note="5 questions : mettre en inéquation et résoudre (taxi, billets, deux tarifs, périmètre) (2-278) ; plus petit entier n tel que an − b > c (911fab6d v1). À compléter : ab668c94 v0, v1 (case 2)."),
 dict(p=P2, g=None, r='Algèbre', t='Bilan',
  m=[('57585d68', 1), ('d15b096f', 1), ('29d74cf6', 1), ('cf796fab', 1), ('75439740', 1), ('bb5fa6ef', 2), ('2a98fb0b', 1), ('ab668c94', 1)], ecrire=[],
  note="9 de l'existant + 4 neufs évaluables (C8, M3, C10, M4) → 13. Rangé sous « Algèbre », nœud commun lu en base (« Inégalités » et « Inéquations : premier degré »)."),
 dict(p=P2, g='Pour aller plus loin', r='Inégalités', t='Problèmes',
  m=[('ea999fe0', 4)], ecrire=[],
  note="Approfondissement du BO (2-286), hors bilan, 4 questions : moyennes géométrique et arithmétique, de l'identité (√a − √b)² à l'inégalité, un exemple chiffré, les étapes à ranger. À compléter : ea999fe0 v0, v2."),
]

# Préparation (section « Préparation » du modèle de chapitre ; niveauxPreparation : ["4", "3"]) : modèles publiés du collège.
PREPARATION = [
 dict(titre='Équations du premier degré (4e, 3e)', m=[('c81c5852', 2, [2, 3]), ('779ee55a', 2, [1, 2]), ('bf8a9d2d', 2, [0, 1])],
  note="6 questions, variations choisies pour leurs erreurs prévues : x/u = v, ax/b = c (4e) ; k(ax + b) = cx + d, k − (ax + b) = cx + d (4e) ; âge du père et du fils, trois entiers consécutifs (4e-3e). Aucun Cours d'équations du collège."),
]

QUESTIONS = [
 "Emprunter bf8a9d2d (« Résoudre un problème par une équation », 4e-3e) : v2, v3 en Problèmes du premier degré, v0, v1 en Préparation ; niveauxAcceptes: [\"3\"] ? Recommandation : oui.",
 "Groupe « Implication et équivalence » dans la partie Équations (les trois points de logique répartis au ch. 7), bilan de la partie sous « Algèbre » bien que ce groupe soit sous « Logique » ? Recommandation : oui (même choix qu'au ch. 1).",
 "Préparation : une série, niveauxPreparation: [\"4\", \"3\"] ? Recommandation : oui.",
]
