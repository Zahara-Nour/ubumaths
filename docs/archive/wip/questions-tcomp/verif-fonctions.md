# T_COMP — rubrique « Fonctions : continuité, dérivation, logarithme, convexité » : existant et classement

Lecture seule, prod, 2026-12-11. 43 points (TCOMP-222 à 244, 259 à 265, 339 à 349, 352, 353, 379).
Méthode : SQL (tags, nœuds, plages des variables, `conditions`) ; un tirage par variation via
`generateInstance` (script de lecture dans le scratchpad, `parvar.mts`), énoncé + réponse + corrigé lus
contre `tcomp.json` / `tcomp.md`. Règle du tag (nœud du modèle ou sa notion) vérifiée pour chaque candidat.

État de départ : 16 points ont au moins un modèle publié tagué TCOMP (21 modèles), 27 points n'en ont aucun.
Aucun brouillon T_COMP dans le périmètre.

## 1. Modèles publiés déjà au niveau T_COMP (23)

Tous `grades = [T_SPE, T_COMP]` : tirés aussi contre les bornes de la Tle spé, sans problème de ce côté.

### OK (15)

| Modèle                                   | Point | Remarque                                                      |
| ---------------------------------------- | ----- | ------------------------------------------------------------- |
| 1a57c0a4 ln/exp réciproques, calcul      | 224   | `e^{n ln b}` passe par ln(qⁿ) = n ln q : dans la borne        |
| 9ad36217 courbes ln/exp, symétrie y = x  | 225   |                                                               |
| 74b103a8 reconnaître la courbe de ln     | 225   | leurre `ln(x+1)` = f(ax+b), dans la borne                     |
| 723779c8 dérivée avec ln                 | 229   | var. 4 `(ln x)²` = u², permis                                 |
| d3ae0f61 encadrer par tableau de valeurs | 235   | x³+x, eˣ+x                                                    |
| 66f033c1 équation avec exp               | 237   |                                                               |
| a3fa892a dérivée seconde                 | 259   | polynôme, (ax+b)eˣ, ax²+b ln x, k e^{ax}                      |
| e3e19d28 convexité sur la courbe de f′   | 264   |                                                               |
| 225c8682 convexité sur la courbe de f″   | 264   |                                                               |
| 08f9ad7b abscisse d'un point d'inflexion | 265   | var. 3 (ax+b)e^{−x} : f(ax+b), permis                         |
| c4775a3a convexité par le signe de f″    | 265   |                                                               |
| f0a6ec4e inéquation avec exp             | 344   |                                                               |
| 7f13ca89 croissance avec ln              | 231   | var. 5 : `ln x / x → 0` donné par l'énoncé (ltc-1 « donnee ») |
| 2491dd75 TVI, nombre de solutions        | 233   | limites lues dans le tableau, approche intuitive              |
| ffd5c051 propriétés algébriques de ln    | 236   | ln√a et ln(a/b) déduits de ln(ab), ln(1/a) dans le corrigé    |

### Sans tag TCOMP, dans la borne : point à choisir (2)

- **50feeefd** « Dérivée de eᵘ, ln u et u² » (nœud « fonctions composées », TSPE-413) : 9 variations toutes
  dans la borne (e^{ax²+b}, e^{ax²+bx}, ln(ax+b), ln(x²+c), ln(x²+bx+c) à Δ < 0, ln(xⁿ), (ax+b)², (x²+b)²,
  (ax+b)e^{−x}). Points admis sur son nœud : 228 (eᵘ), 341, 342 (ln u), 343 (u²). Il mélange 228, 342 et 343 :
  un seul peut être posé (question Q1).
- **a80a780f** « Caractérisations de la convexité et du point d'inflexion » (nœud « caractérisations »,
  TSPE-586) : 5 QCM dans la borne. Points admis : 260, 261, 262, 352. Var. 1 et 5 = f″ ⩾ 0 / ⩽ 0 → **352**
  proposé (262, 261, 260 ont chacun un candidat propre plus net, § 2). Var. 4 (point d'inflexion) relève de
  263, qui n'est pas sur son nœud : à garder, la variation reste dans la borne.

### Avec réserve (4)

- **b4096cd8** (231) « où chercher les limites » : une question de cours sans case ; ne « dresse » pas de
  tableau. Dans la borne, rattachement faible.
- **37ce7759** (264), var. 3, et **98f9d4b2** (353), var. 2 : courbe tracée par `sin` (l'expression n'est
  pas montrée, seule la courbe l'est). La borne exclut cos et sin comme fonctions étudiées ; ici l'élève ne
  voit qu'une courbe « ondulée ». Probablement acceptable (Q4).
- **f1963ef2** (239), var. 2 : corrigé « n ⩾ ln 2 / ln 1,08 ≈ 9 », puis « n = 10 » (le quotient vaut 9,006,
  arrondi à l'unité) : juste, mais l'élève lit ≈ 9 → 10. Écart de rédaction, pas de borne.

### Partiel : variations hors borne (2)

- **d3301f2d** (238), var. 4 (`2ˣ = 49`) et var. 5 (`8ˣ = 16`, x = 4/3) ; **14036c68** (345), var. 4
  (`2ˣ ⩾ 49`) et var. 5 (`0,2ˣ ⩾ 20`). L'exposant est un **réel** : aˣ n'est pas défini en T_COMP, et le BO
  n'écrit ln qⁿ = n ln q qu'avec n entier (TCOMP-239 : « n entier naturel »). Les autres variations sont
  dans la borne. → Q2.
- Écart de rendu, d3301f2d var. 6 : `\ln(4x+0)` quand b ou d tiré à 0 (plage −9..9).

Hors périmètre vu en passant : **a6b6db45** « Limite de b + a ln x en 0 » porte T_COMP sans tag TCOMP
(nœud « courbe » du logarithme) — à donner à la rubrique « limites ».

## 2. Points sans modèle publié T_COMP (27) : candidats d'autres niveaux

Tous les candidats ci-dessous respectent la règle du nœud, sauf mention. Tag = ajouter T_COMP à `grades`.

### Taguables tels quels

| Point                                         | Candidat(s)                                                                                                 | Origine      |
| --------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ------------ |
| 222 TVI (admis)                               | **c10096eb**, 3207b0f8, a476f893 (serre, contexte) ; a1795515 (var. 2 = 339), a3184052 (énoncer, sans case) | T_SPE        |
| 339 TVI strictement monotone                  | **fe7f5218**, f3957863                                                                                      | T_SPE        |
| 226 équation fonctionnelle de ln              | **7c8b341b** (5 QCM de propriétés, n entier)                                                                | T_SPE        |
| 227 dérivée de ln                             | **9de80159**                                                                                                | T_SPE        |
| 241 démontrer ln′ = 1/x (dérivabilité admise) | **2d8d1efd** (e^{ln x} = x dérivée, puis ordre des étapes) — exactement la démonstration du BO              | T_SPE        |
| 341 dérivée de f(ax+b)                        | **8b599a53** ((ax+b)ⁿ par f(ax+b), √(ax+b) : u affine, permis)                                              | T_SPE        |
| 260 sécantes                                  | **12ed13ec**                                                                                                | T_SPE        |
| 262 f′ croissante                             | **cfd13223**                                                                                                | T_SPE        |
| 263 point d'inflexion                         | **9102bbb0** (sur f′), **5ffe398a** (sur f″)                                                                | T_SPE        |
| 348 dichotomie                                | **641e5a83**, **a48f550e** (Python), 2874ad8b (une étape), 857e8a44 (nombre d'étapes)                       | T_SPE        |
| 349 Newton                                    | **f8d3aff1** (Python, eˣ − 2, ln x + x − 2)                                                                 | T_SPE        |
| 244 Briggs                                    | **a1d2cb60** (Python, racines successives)                                                                  | T_SPE        |
| 379 transformer une écriture exp              | **560effd0** (T_SPE) ; a4272b10, e6b429b4, a540eb67, 6137a555, bd45ed7f (1re spé)                           | T_SPE, 1_SPE |
| 228 / 342 / 343                               | **50feeefd** (§ 1), un seul des trois                                                                       | T_SPE        |
| 352 f″ ⩾ 0                                    | **a80a780f** (§ 1)                                                                                          | T_SPE        |

Écart de rendu, 560effd0 var. 2 : `\dfrac{1-1e^{…}}{1+9e^{…}}` (coefficient 1 écrit).

### Avec réserve

- 261 tangentes : **eeb72d3a** — var. 1-3 exactes ; var. 4 (traverse la tangente = inflexion) et var. 5
  (courbe en sinus cachée) restent dans la borne mais débordent du point.
- 339 : 1cebdc08 (intervalle ouvert ou infini, « limite non atteinte » : approche intuitive, admise).
- 222 : 928de202 (contre-exemple d'une fonction définie par morceaux, discontinue) — la continuité reste
  intuitive en T_COMP ; un « vrai / faux » sur la continuité est à la limite.
- 349 : 85a3aec6 — Newton pour x³ − c, réponse « ∛2 » : notation ∛ jamais vue en T_COMP (réciproque de
  cube admise par ltc-8, mais pas la notation).
- 244 : f455700a — var. 2 et 3 écrivent x^{1/2ⁿ} (exposant rationnel, hors T_COMP) ; var. 1 OK.
- 379 : c24d21e1, 56ec6a7c (QCM « exp(x+y) = ? », « exp(−x) = ? ») : propriétés, pas une transformation.
- 232 allure des courbes : **d86c9577** et **2a249385** (2de : résoudre f(x) < k / = k avec carré, inverse,
  racine, cube ; d86c9577 trace la courbe) ; 1be27ddc (reconnaître la famille). Dans la borne, mais sans exp
  ni ln et sans « résolution de problème ».
- 243 balayage : d5252b76 (encadrement au pas 0,01 lu dans un tableau) — c'est 235, pas la méthode.

### Partiels

- 228 : da157de6 (tangente d'une composée) — var. 2 (e^{x²+bx+c}) seule dans la borne ; var. 1 (uⁿ,
  n jusqu'à 4) et var. 3 (√u, u non affine) hors borne (TCOMP-229 « exclus »).
- 352 : 91841156 — var. 2 (signe de f″(c) lu sur la courbe) seule ; var. 1 = signe de f′.
- 232 : 5eec6d7d (2de, sans aucun tag) — var. 2 contient |x| (hors des six fonctions) ; 0cecc7f2 — var. 3 |x|.

### Hors borne

- f52b93c4 (√u non affine, uⁿ n ⩾ 3, cos u, sin u) ; 3c6d8ed7 (démonstration du TVI par suites adjacentes,
  passage à la limite : TCOMP-222 « admis ») ; 97309b20 (x ↦ xᵃ) ; f310b803, 3bc7b3c9 (méthode de la
  sécante, absente du BO T_COMP) ; T_TECHNO 22bbd82a, ceeba3f8, 9834f4cd (logarithme décimal, pas ln).

### Ne correspondent pas

bc1807a1 (calculer v∘u : aucune notion « composée » au BO T_COMP) ; 86c59a05 (sens de variation de ln :
pas de point, 227 de loin) ; fdbc6cb0 (Lorenz-Gini, intégrales ; seule la var. 1 touche 352) ;
852e04db, 9e35f8ba, 4f887f53 (comparer, lire un tableau : pas « résoudre f(x) ⩽ k ») pour 234 ;
2de 66cd841d et 1re techno 3263f8f6 (balayage Python) : leur nœud n'est pas celui de 243 → **tag interdit**.

## 3. Points qui restent sans modèle

Si les taguables du § 2 sont retenus (eeb72d3a compris pour 261, 50feeefd pour un des trois points
228 / 342 / 343, a80a780f pour 352), 16 points sur 27 sont couverts ; il reste **11 points** : les 9
ci-dessous (232 et 243 n'ayant que des candidats avec réserve) et deux des trois 228 / 342 / 343 (Q1).

| Point                                                       | Classe | Format proposé                                                                                                                                                     |
| ----------------------------------------------------------- | ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 223 réciproque d'une fonction continue strictement monotone | B      | ` ```courbe ` + choix : « laquelle est la courbe de la réciproque ? », point (a ; b) → (b ; a) ; toute fonction du programme (ltc-8)                               |
| 340 représentation graphique de la réciproque               | B      | ` ```courbe ` en choix de courbes (comme 74b103a8) ; ou `tracer: courbe … avec N points` (outil n° 60, livré) pour tracer la symétrique de √ ou de x² sur [0 ; +∞[ |
| 234 résoudre f(x) ⩽ k par le tableau de variation           | B      | ` ```variation ` + case `answerKind: intervalles` (comme c4775a3a)                                                                                                 |
| 232 allure des courbes en résolution de problème            | B      | ` ```courbe ` avec exp et ln (ex. « eˣ = 3 : combien de solutions ? » lu sur l'allure) ; ou les 2de avec réserve                                                   |
| 243 balayage                                                | B      | Python à écrire (`python-attendu`, comme a48f550e) ou programme à compléter (choix de ligne)                                                                       |
| 240 démontrer ln(ab) = ln a + ln b                          | A      | « Démontrer… » à étapes : cases (e^{ln a + ln b} = ab), QCM, remettre dans l'ordre — format de 2d8d1efd et 98acee83                                                |
| 346 démontrer ln(1/a) = −ln a                               | A      | idem (ln(1/a) + ln a = ln 1 = 0)                                                                                                                                   |
| 242 démontrer (ln u)′ = u′/u                                | A      | idem (dérivée de e^{ln u} = u, ou composée par 228)                                                                                                                |
| 347 démontrer (e^u)′ = u′e^u                                | A      | idem ; attention, pas de formule générale (v∘u)′ en T_COMP : passer par f(ax+b) ou admettre                                                                        |
| 228 / 342 / 343 (deux sur trois)                            | A      | variation scindée de 50feeefd ou modèles neufs, cases MathLive                                                                                                     |

Aucune classe C ni D : tous les gestes existent (choix de courbes, tableau de variations, intervalles,
Python à écrire, remettre dans l'ordre, tracer une courbe point par point). Vérifié dans le catalogue et
`docs/wip/outils-manquants.md` (outil n° 60 « tracer une courbe point par point » livré, #3513).

**Démonstrations et algorithmes (format Tle spé).** Les démonstrations y sont des modèles « Démontrer… »
à 3-4 variations : une case par étape clé, un QCM sur l'étape piège, une variation « remets les étapes dans
l'ordre » (2d8d1efd, 98acee83, 3c6d8ed7). Les algorithmes sont des « Programmer … en Python » (code à écrire,
juge `python-attendu`, essais) doublés d'un modèle « lire / compléter un programme » (641e5a83, 85a3aec6).
Le même format convient en T_COMP : la borne d'algorithmique (Python ou langage naturel, rien de neuf)
est tenue par ces modèles ; seule réserve, aucun ne propose le langage naturel avec ←.

## 4. Questions pour David

- **Q1. Un modèle, trois formules.** « Dérivée de eᵘ, ln u et u² » (50feeefd) couvre trois points du
  programme (dériver e^{u}, dériver ln u, dériver u²), mais un modèle ne porte qu'un point. Exemple : sa
  variation « dériver ln(x² + 1) » est du point « ln u », sa variation « dériver (x² − 8)² » du point « u² ».
  On le **scinde** en trois modèles (un par formule, les variations déjà écrites réparties), ou on lui donne
  un seul point (lequel ?) et on écrit deux modèles neufs pour les deux autres ?
- **Q2. 2ˣ = 49 en maths complémentaires ?** Dans « Résoudre une équation avec ln » et « … une inéquation
  avec ln », deux variations demandent de résoudre 2ˣ = 49 ou 8ˣ = 16, avec x réel (réponse 4/3). Le
  programme de T_COMP n'écrit ln qⁿ = n ln q qu'avec n entier, et ne définit pas 2ˣ pour x non entier. On
  accepte quand même (c'est le même calcul), ou on retire T_COMP de ces deux modèles (ils perdraient leur
  point T_COMP, il faudrait un modèle T_COMP sans ces variations), ou on enlève ces variations ?
- **Q3. Modèles de 1re spécialité pour la Terminale.** Le point « transformer une écriture avec
  l'exponentielle » (ex. écrire e^{3x}·e^{x−1} sous la forme e^{4x−1}) est couvert par cinq modèles de 1re
  spé et un de Tle spé. Comme pour la 1re générale, on leur ajoute le niveau T_COMP (ils resteraient aussi
  en 1re spé), ou on ne tague que celui de Tle spé (560effd0) ?
- **Q4. Courbe en sinus sans le dire.** Deux modèles déjà en T_COMP montrent une courbe « ondulée » tracée
  avec un sinus (l'élève ne voit que le dessin, jamais la formule) pour lire convexité ou points d'inflexion.
  Le sinus n'est pas au programme de T_COMP : ça reste admis puisque seule la courbe compte ?
- **Q5. Seconde pour l'allure des courbes.** Pour « utiliser l'allure des courbes (carré, inverse, racine,
  cube, exp, ln) en résolution de problème », les seuls candidats sont des modèles de 2de (ex. « résoudre
  2x² + 9 > 27 en s'aidant de la parabole »), sans exp ni ln. On les tague, ou on écrit un modèle T_COMP avec
  exp et ln (ex. « combien de solutions a eˣ = −x + 3 ? », lu sur les deux courbes) ?
- **Q6. Le TVI à la limite.** « Cours : le TVI sans continuité » (928de202) montre une fonction qui saute
  de −1 à 1 en 0. Le programme dit « approche intuitive de la continuité ». On le tague en T_COMP, ou on
  s'en tient aux modèles où la fonction est dite continue ?
- **Q7. Méthode de Newton et ∛2.** Le modèle Newton « racine cubique » (85a3aec6) attend « ∛2 », notation
  jamais vue en T_COMP. On le tague quand même (f8d3aff1 couvre déjà le point sans cette notation) ?
