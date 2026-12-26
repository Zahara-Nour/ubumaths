# Découpage et composition des 21 séries de « Récurrence et limites de suites » (Tle spé)
# m = (id8, quantité) ; « ecrire » = modèles à écrire ; « note » = recommandation.
# Rangement : r = notion de la série (nom de l'arbre, None = aucune) ; g = nom de groupe (None = pas de groupe).
P1, P2 = 'Raisonnement par récurrence', 'Limites de suites'
S = [
 dict(p=P1, g='Principe de récurrence', r="structure d'une récurrence", t='Cours', m=[('618d795c', 3)], ecrire=[
  "Carte : énonce le principe de récurrence (initialisation, hérédité, conclusion) — TSPE-304",
  "Initialiser au bon rang : propriété « pour tout n ⩾ 3 » → on vérifie P(3) ; « pour tout n ⩾ 1 » → P(1) (choix, 3 var.) — TSPE-304",
  "Vrai ou faux : « l'hérédité seule suffit », « vérifier P(0), P(1), P(2) suffit », « dans l'hérédité, on suppose P(n) vraie pour tout n » (3 var.) — TSPE-304"],
  note="618d795c (4 var. : hypothèse de l'hérédité, rédaction, implication à démontrer, récurrence sans initialisation) ×3 ; 3 neufs → ~7 questions."),
 dict(p=P1, g='Principe de récurrence', r="structure d'une récurrence", t='Méthodes', m=[], ecrire=[
  "Récurrence ou pas ? Propriété pour tout n d'une suite définie par récurrence → récurrence ; uₙ donné en fonction de n → calcul direct ; « il existe un n » → un exemple suffit (choix, 3 var.) — TSPE-304",
  "Ranger les étapes d'une démonstration par récurrence : énoncer P(n), initialisation, hérédité, conclusion (2 var. : rang 0, rang n₀) — TSPE-304",
  "Hérédité d'une inégalité uₖ₊₁ = f(uₖ) : par où commencer ? partir de l'hypothèse et appliquer f croissante (ou les règles des inégalités), jamais partir de la conclusion (choix, 3 var.) — TSPE-386"],
  note="Aucun modèle aujourd'hui : 3 à écrire, ×2 chacun → 6 questions."),
 dict(p=P1, g='Récurrence et suites', r="structure d'une récurrence", t='Applications', m=[('535f9f8e', 2), ('d1aee0b9', 3)], ecrire=[
  "Divisibilité : 4ⁿ − 1 multiple de 3 ; compléter 4ᵏ⁺¹ − 1 = 4(4ᵏ − 1) + … (case, 3 var. : 4ⁿ − 1, 7ⁿ − 1, 5ⁿ − 1) — TSPE-304",
  "Somme : 1 + 3 + … + (2n − 1) = n², 1 + 2 + … + n = n(n + 1)/2 ; écrire la somme au rang k + 1 à partir de l'hypothèse (case, 2 var.) — TSPE-304"],
  note="~7 questions. 535f9f8e : hérédité d'une forme explicite ; d1aee0b9 : encadrement et monotonie quand f est croissante (prépare la convergence monotone). Les deux points du BO (304 hors des suites, 386 sur les suites) : les neufs prennent 304."),
 dict(p=P1, g=None, r="structure d'une récurrence", t='Bilan', m=[('618d795c', 1), ('535f9f8e', 1), ('d1aee0b9', 2)], ecrire=[],
  note="4 questions de l'existant + 1 de chaque neuf évaluable de la partie (sans la carte) → ~11. Aucune démonstration du BO, aucun programme."),
 dict(p=P2, g="Définition d'une limite", r='définition', t='Cours', m=[('5063e393', 2)], ecrire=[
  "Carte : définition de « (uₙ) tend vers +∞ » (et vers −∞) — TSPE-378",
  "Carte : définition de « (uₙ) converge vers ℓ » — TSPE-380",
  "Reconnaître la définition de « tend vers +∞ » / « tend vers −∞ » parmi des pièges : « un terme », « à partir du rang 0 », « certains termes » (choix, 2 var.) — TSPE-378",
  "Reconnaître la définition de « converge vers ℓ » parmi des pièges : intervalle fermé fixé, « un terme », « tous les termes dès le début » (choix, 2 var.) — TSPE-380",
  "Négation : « (uₙ) ne tend pas vers +∞ » signifie « il existe A tel que, pour tout rang N, un terme d'indice n ⩾ N est sous A » (choix, 2 var.) — TSPE-302"],
  note="~7 questions. 5063e393 (croissante non majorée → +∞ ; non majorée seule ne suffit pas) ×2. La négation (TSPE-302) est vérifiée sur la définition de la limite, là où le BO la place."),
 dict(p=P2, g="Définition d'une limite", r='définition', t='Applications', m=[('c0f49b76', 1), ('ddaa7529', 1), ('edb636bf', 1)], ecrire=[],
  note="3 questions : donner un rang à partir duquel tous les termes sont dans l'intervalle (+∞, ℓ, −∞). Pas de minimum : rien à écrire."),
 dict(p=P2, g='Opérations', r='opérations', t='Cours', m=[('07bce646', 5)], ecrire=[
  "Carte : les quatre formes indéterminées (∞ − ∞, 0 × ∞, ∞/∞, 0/0) — TSPE-382"],
  note="6 questions. 07bce646 a 42 variations (somme, produit, quotient, formes indéterminées) : ×5 tire 5 règles différentes."),
 dict(p=P2, g='Opérations', r='opérations', t='Applications', m=[('94e4d691', 3), ('3d7d1d25', 2), ('c611f92b', 3)], ecrire=[],
  note="8 questions : limites usuelles → opérations sans forme indéterminée → lever une forme indéterminée. ⚠ Ces trois modèles portent des points du ch. 3 (TSPE-402, 577, 579) : voir la question 1."),
 dict(p=P2, g='Suites géométriques', r='suites géométriques', t='Cours', m=[('22d00398', 2), ('9105f61f', 1)], ecrire=[
  "Carte : comportement de (qⁿ) selon q (q > 1, q = 1, −1 < q < 1, q ⩽ −1) — TSPE-383",
  "Pour quelles valeurs de q la suite (qⁿ) converge-t-elle ? tend-elle vers 0 ? n'a-t-elle pas de limite ? (choix, 3 var., q réel quelconque) — TSPE-383"],
  note="~5 questions. 22d00398 et 9105f61f sont de Tle complémentaire : voir la question 2. La complémentaire s'arrête à q ⩾ 0 : le neuf couvre les q négatifs."),
 dict(p=P2, g='Suites géométriques', r='suites géométriques', t='Applications', m=[('1ebd1c86', 3), ('ea9d2de8', 3), ('708f8a08', 2), ('df02afc2', 1)], ecrire=[],
  note="9 questions : a·qⁿ + b (q > 0), raison négative, somme 1 + q + … + qⁿ (0 < q < 1, puis q ⩾ 2 ou q ⩽ −1)."),
 dict(p=P2, g='Comparaison et encadrement', r='comparaison et encadrement', t='Cours', m=[('747d627a', 2), ('2b29942c', 2), ('f8b8ca36', 2)], ecrire=[
  "Carte : théorèmes de comparaison (+∞, −∞) et théorème des gendarmes — TSPE-381"],
  note="7 questions. f8b8ca36 (passage à la limite dans une inégalité, une inégalité stricte devient large) est de Tle complémentaire : question 2."),
 dict(p=P2, g='Comparaison et encadrement', r='comparaison et encadrement', t='Applications', m=[('7063979e', 3), ('98ba277c', 2), ('ab0f98c4', 2)], ecrire=[],
  note="7 questions : minoration, majoration (6 var.), encadrement donné ou à construire avec (−1)ⁿ, cos n, sin n. 98ba277c et ab0f98c4 portent TSPE-578 (ch. 3) : question 1."),
 dict(p=P2, g='Convergence monotone', r='convergence monotone', t='Cours', m=[('2bf6edc7', 3), ('b59fe450', 2)], ecrire=[
  "Carte : toute suite croissante majorée (décroissante minorée) converge ; croissante non majorée → +∞ — TSPE-384"],
  note="6 questions. 2bf6edc7 : croissante majorée → converge vers ℓ ⩽ M (pas forcément M) ; b59fe450 : majorée, minorée, bornée sur des suites usuelles."),
 dict(p=P2, g='Convergence monotone', r='convergence monotone', t='Applications', m=[('7830c983', 2), ('d1aee0b9', 2)], ecrire=[
  "Encadrer la limite : (uₙ) croissante, u₀ = a, majorée par M → elle converge vers ℓ avec a ⩽ ℓ ⩽ M (deux cases ; 3 var. : croissante majorée, décroissante minorée, encadrement donné par récurrence) — TSPE-384"],
  note="~5 questions. d1aee0b9 revient de la partie Récurrence (sa maîtrise compte dans les deux) : démontrer uₙ ⩽ uₙ₊₁ ⩽ L par récurrence, puis conclure ici."),
 dict(p=P2, g='Choisir une méthode', r='Limites de suites', t='Méthodes', m=[('b408ace2', 3)], ecrire=[
  "Quelle méthode pour cette limite ? opérations directes ; forme indéterminée → factoriser le terme prépondérant ; (−1)ⁿ, cos n → encadrer ; minoration → comparaison ; a·qⁿ + b → limite de qⁿ ; suite récurrente sans forme explicite → monotone et bornée (choix, 6 var.) ×3 — TSPE-385",
  "Montrer qu'une suite récurrente converge : ranger les étapes (bornée par récurrence, monotone, théorème de convergence monotone, conclusion) — TSPE-385",
  "Montrer qu'une suite tend vers +∞ : que chercher ? une minoration par une suite qui tend vers +∞, croissante non majorée, qⁿ avec q > 1 (choix, 3 var.) ×2 — TSPE-385"],
  note="~9 questions. b408ace2 (vrai ou faux justifié : bornée ⇏ convergente, croissante ⇏ +∞, quel théorème s'applique) va ici : il fait choisir le bon théorème."),
 dict(p=P2, g='Limites de suites', r='Limites de suites', t='Démonstrations', m=[('1b7b322a', 4), ('9ca26a84', 4), ('0a9babf6', 4)], ecrire=[],
  note="12 questions : les trois démonstrations du BO (croissante non majorée → +∞ ; qⁿ par l'inégalité de Bernoulli, démontrée par récurrence ; minorée par une suite → +∞), chacune entière (3 étapes + étapes à ranger). Plus d'une dizaine : les couper ferait une série d'une démonstration et demie."),
 dict(p=P2, g='Seuils et valeurs approchées', r=None, t='Algorithmes', m=[('aa3cb8e7', 2), ('4981126a', 2), ('b7fd4743', 2), ('96b59ee9', 2)], ecrire=[],
  note="8 questions, deux paires « faire tourner → écrire » : seuils (aa3cb8e7 puis 4981126a), valeurs approchées de √2, φ, e, ln 2 (b7fd4743 puis 96b59ee9). Notion : aucune (seuil est sous Modèles d'évolution, valeurs approchées sous Limites de suites)."),
 dict(p=P2, g="Phénomènes d'évolution", r=None, t='Problèmes', m=[('651907b3', 3), ('9f14d672', 1), ('81ff485d', 2)], ecrire=[
  "Interpréter une limite : population uₙ = u₀·qⁿ (+ apport) : l'espèce disparaît-elle, se stabilise-t-elle, explose-t-elle ? (choix + case, 3 var.) — TSPE-387",
  "Somme géométrique en situation : distance totale parcourue par une balle qui rebondit, total d'un placement dont les versements diminuent : limite de la somme (case, 2 var.) — TSPE-387"],
  note="~8 questions. 651907b3 : pourcentage + apport constant (4 situations) ; 9f14d672, 81ff485d : suite arithmético-géométrique (forme explicite, limite). Notion : aucune (Modèles d'évolution + Suites arithmético-géométriques)."),
 dict(p=P2, g=None, r=None, t='Bilan 1', m=[('5063e393', 1), ('c0f49b76', 1), ('ddaa7529', 1), ('07bce646', 1), ('94e4d691', 1), ('3d7d1d25', 1), ('c611f92b', 1), ('22d00398', 1), ('1ebd1c86', 1), ('ea9d2de8', 1), ('708f8a08', 1)], ecrire=[],
  note="Définition, opérations, suites géométriques : 11 + les neufs évaluables (définitions, négation, qⁿ : 4) → ~15."),
 dict(p=P2, g=None, r=None, t='Bilan 2', m=[('747d627a', 1), ('2b29942c', 1), ('f8b8ca36', 1), ('7063979e', 1), ('98ba277c', 1), ('ab0f98c4', 1), ('2bf6edc7', 1), ('b59fe450', 1), ('7830c983', 1), ('b408ace2', 1), ('651907b3', 1), ('81ff485d', 1), ('9f14d672', 1)], ecrire=[],
  note="Comparaison, convergence monotone, méthodes, évolution : 13 + les neufs évaluables (encadrer la limite, 3 méthodes, 2 problèmes : 6) → ~19. Ni démonstration, ni programme, ni carte."),
 dict(p=P2, g='Pour aller plus loin', r=None, t='Problèmes', m=[('5dea92fa', 2), ('261a1341', 2), ('f64ab8f3', 2), ('87044276', 2)], ecrire=[],
  note="8 questions, hors bilan : suites adjacentes, récurrence linéaire d'ordre 2, méthode de Newton, convergence de la méthode de Héron (les approfondissements du BO). Rien à écrire."),
]
