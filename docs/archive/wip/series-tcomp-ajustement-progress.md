# Chantier `series-tcomp-ajustement` — séries « Je vérifie que j'ai compris », Ajustement (Tle comp.)

## Reprendre ici

_Mis à jour le 2026-12-14, après #4046._

- **État** : chantier clos — 29 séries en prod, rattachées au modèle de chapitre (#4046), fichier
  `scripts/series/chapitres/T_COMP-ajustement.json` · **Prochaine action** : aucune (chapitre suivant :
  `/series-chapitre T_COMP`, Convexité) · **En attente de David** : rien · **Pièges en cours** : N16 tagué TCOMP-323
  (et non 328) ; 0 chapitre de classe lié, les séries ne sont publiées nulle part tant qu'une classe n'est pas liée ·
  **Worktree / branche** : aucun.

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Chercher une loi dans un nuage de points : l'ajustement »**,
  `032b7a56-c274-4140-8dec-555f481c11e1`, grades `T_COMP`, `draft`. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court du niveau : « Term Comp ».
- 13 points reliés : TCOMP-202 (déciles), 331 (rapport interdécile), 319 et 325 (nuage), 320 et 326 (point moyen),
  321, 324, 327, 328 (ajustement affine, interpoler, extrapoler), 322 (corrélation), 323 (changement de variable),
  329 (démonstration de la droite des moindres carrés).
- Arbre : Statistiques > Statistique à deux variables (`492d0ee4`) > nuage de points, point moyen, ajustement affine,
  coefficient de corrélation, changement de variable ; Statistiques > Indicateurs > déciles et rapport interdécile.
- BO : aucun exemple d'algorithme dans la rubrique ; thèmes d'étude « Corrélation et causalité » (loi d'Ohm,
  désintégration, médicament, climat, loi de Moore) et « Répartition des richesses, inégalités » (déciles).

## Inventaire (prod, publiés, 2026-12-13)

21 modèles publiés sous les nœuds du chapitre (tous niveaux), exportés dans le scratchpad et lus variation par
variation ; recherche par titre hors de ces nœuds : rien d'autre (suites sur un nuage de 1re, Lorenz et Gini de Tle
spé). **20 retenus** pour les séries (6 de Tle techno), 10 de 2de pour la Préparation. Écartés : `3fec6b41` (droite
de Mayer, ajustement au jugé : hors BO), log décimal, programmes Python et formules de tableur des modèles de Tle
techno, `fdbc6cb0` (Lorenz et Gini, ch. 9) — liste dans `ECARTES`.

Manquent : toutes les cartes et les questions de cours (nuage, point moyen, corrélation, moindres carrés,
interpoler, changement de variable, déciles), toutes les Méthodes, corrélation et causalité, des problèmes
d'extrapolation et d'ajustement exponentiel en contexte, la comparaison de deux répartitions.

**Erreurs prévues** : presque aucun modèle retenu n'en a (cases d'écriture mathématique de 1c65d58e, e65efb64,
a573d517, 17f35a67, 80850db7, 68ee10e5, 007822c5, f88cc70d, 43f1fd84 v1, 4f328c8c v1, 337d4c9f, d0970fef v1 en
partie, et la Préparation). Le compte exact par `question:specs --file` au lot.

## Découpage et composition (validations 1 et 2, proposés le 2026-12-13)

Données : [`questions/series-tcomp-ajustement-composition.py`](../../wip/questions/series-tcomp-ajustement-composition.py).
Page à cocher, une fiche par modèle rangée par série : https://claude.ai/artifact/HmCavSJ5Br8Z3iiqbK5ujG (capacité
`db`).

| Partie                            | Groupes (rangement) · types                                                                                                                                  | Séries | À écrire |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ | -------- |
| 1. Nuage de points et corrélation | Nuage de points (nuage de points) C A · Point moyen (point moyen) C A · Corrélation (coefficient de corrélation) C A P · Bilan (9)                           | 8      | 6        |
| 2. Ajuster un nuage               | Droite des moindres carrés (ajustement affine) C M A Démo · Interpoler, extrapoler (ajustement affine) C M A P · Changement de variable C M A P · Bilan (19) | 13     | 10       |
| 3. Mesurer les inégalités         | Déciles C M A · Rapport interdécile C A P (déciles et rapport interdécile) · Bilan (8)                                                                       | 7      | 4        |
| Préparation                       | Droites et indicateurs (rappels de 2de) : pente, équation réduite, fonction affine, moyenne, quartile (10)                                                   | 1      | 0        |

29 séries, 147 questions, **20 modèles à écrire** : cartes N1, N2, N4, N7, N10, N13, N17, N19 ; cours N3, N5, N8,
N14 ; méthodes N9, N11, N15, N18 ; problèmes N6 (corrélation et causalité), N12 (extrapoler), N16 (ajustement
exponentiel), N20 (comparer deux répartitions). Aucune série au-delà de la dizaine (la plus longue : Applications
des moindres carrés, 9). Pas de série Algorithmes (aucun exemple d'algorithme dans la rubrique).

### Questions posées à David

1. Partie 3 « Mesurer les inégalités » (déciles, rapport interdécile) en fin de chapitre, avec deux groupes et son
   bilan. Recommandation : oui (elle vient du thème « Répartition des richesses », à part des deux variables).
2. `niveauxAcceptes: ["T_TECHNO"]` pour 6 modèles (43f1fd84, f88cc70d : sens de « moindres carrés » ; 80850db7,
   68ee10e5, 007822c5, 50bf587d : changements de variable z = 1/y, t = x²). Recommandation : oui.
3. Préparation « Droites et indicateurs (rappels de 2de) », `niveauxPreparation: ["2"]`. Recommandation : oui.
4. Notion des bilans : parties 1 et 2 → « Statistique à deux variables » ; partie 3 → « déciles et rapport
   interdécile ». Recommandation : oui.
5. Changements de variable autres que z = ln y (t = x², z = 1/y) : le BO dit « changement de variable » sans le
   restreindre. Recommandation : les garder en Applications et Méthodes, pas dans les problèmes.

### Réponse de David (2026-12-13)

« oui » : composition validée ; **1. oui** (partie 3 « Mesurer les inégalités ») ; **2. oui**
(`niveauxAcceptes: ["T_TECHNO"]`) ; **3. oui** (Préparation, `niveauxPreparation: ["2"]`) ; **4. oui** (bilans :
Statistique à deux variables ×2, déciles et rapport interdécile) ; **5. oui** (t = x² et z = 1/y hors problèmes).

## Lot des modèles : phase 0 (proposée le 2026-12-13, validée par David : « oui »)

**20 modèles neufs**, brouillons, `grades: ['T_COMP']`, **un point par modèle** (tous de Tle comp.). Cartes =
`courseCard`, chacune un modèle à part, non évaluable ; Cours et Méthodes = choix simple ou étapes à ranger, sans
calcul ; chaque variation a un coup de pouce ; chaque case d'écriture mathématique, trois erreurs prévues (de vraies
erreurs d'élèves). Aucune variable `e` ; pas de log décimal ; réponses sous 10 000 ; tableaux de données verticaux
au-delà de 4 colonnes si `pnpm voir --petit` le demande. Titres distincts de la prod. Question d'accès : personne ne
lit rien de neuf (brouillons, visibles des seuls admin et prof).

**Partie 1 · Nuage de points et corrélation**

1. **N1** Carte « nuage de points : un point Mᵢ(xᵢ ; yᵢ) par individu ; forme allongée → liaison ; points presque
   alignés → ajustement affine envisageable ; forme courbe → non », un petit nuage dessiné — TCOMP-319
2. **N2** Carte « point moyen G(x̄ ; ȳ) : x̄ moyenne des xᵢ, ȳ moyenne des yᵢ ; G n'est pas forcément un point du
   nuage ; la droite des moindres carrés passe par G » — TCOMP-320
3. **N3** Cours, choix simple, 3 var. : coordonnées de G (x̄ ; ȳ) parmi (ȳ ; x̄), le point du milieu du tableau,
   (Σxᵢ ; Σyᵢ) ; G est-il un point du nuage ? (pas forcément ; toujours ; jamais ; seulement si n est impair) ; par
   quel point passe la droite des moindres carrés ? (G ; l'origine ; le premier point ; le point le plus haut) ×3 —
   TCOMP-320
4. **N4** Carte « coefficient de corrélation r : −1 ⩽ r ⩽ 1 ; signe = sens de la liaison ; |r| proche de 1 →
   points presque alignés, ajustement affine pertinent ; r proche de 0 → pas de liaison affine ; donné par la
   calculatrice ; corrélation n'est pas causalité » — TCOMP-322
5. **N5** Cours, choix simple, 3 var. : valeurs possibles de r ([−1 ; 1] ; [0 ; 1] ; ℝ ; [−100 ; 100]) ; r ≈ −0,98
   signifie… (liaison affine forte, y diminue quand x augmente ; pas de liaison ; liaison faible ; y augmente) ; une
   forte corrélation prouve-t-elle que x cause y ? (non : un troisième facteur peut agir sur les deux ; oui ; oui
   si r > 0,9 ; oui si r > 0) ×3 — TCOMP-322
6. **N6** Problème, choix simple, 3 var. : glaces vendues et noyades (r ≈ 0,9 ; la chaleur), pointure et score de
   lecture d'enfants (l'âge), nombre de pompiers et dégâts d'un incendie (la taille de l'incendie) : que peut-on
   conclure ? (liaison forte, sans preuve de cause : un facteur caché agit sur les deux ; x cause y ; y cause x ; pas
   de liaison) ×3 — TCOMP-322

**Partie 2 · Ajuster un nuage**

7. **N7** Carte « droite des moindres carrés : la droite y = ax + b qui rend minimale S = Σ(yᵢ − axᵢ − b)² (écarts
   verticaux) ; elle passe par G ; a = Σ(xᵢ − x̄)(yᵢ − ȳ) / Σ(xᵢ − x̄)², b = ȳ − a x̄ ; à la calculatrice ou au
   tableur », nuage et écarts verticaux dessinés — TCOMP-321
8. **N8** Cours, choix simple, 3 var. : que rend minimale la droite des moindres carrés ? (la somme des carrés des
   écarts verticaux ; des distances aux axes ; des écarts horizontaux ; le nombre de points hors de la droite) ;
   par quel point passe-t-elle ? (G ; …) ; b = ? (ȳ − a x̄ ; x̄ − a ȳ ; ȳ + a x̄ ; ȳ / x̄) ×3 — TCOMP-321
9. **N9** Méthode, étapes à ranger, 2 var. : par calcul (calculer x̄ et ȳ ; a par la formule ; b = ȳ − a x̄ ; écrire
   y = ax + b) ; avec a lu à la calculatrice (calculer x̄ et ȳ ; écrire ȳ = a x̄ + b, G est sur la droite ; en
   déduire b ; écrire y = ax + b) ×2 — TCOMP-327
10. **N10** Carte « interpoler : estimer dans l'intervalle des valeurs observées ; extrapoler : au-delà, la tendance
    peut ne pas durer ; y pour x donné : remplacer x ; x pour y donné : résoudre ax + b = y ; une année → son rang
    d'abord » — TCOMP-324
11. **N11** Méthode, choix simple, 3 var. : quelle démarche ? estimer y en une année donnée (calculer le rang de
    l'année, puis remplacer x) ; estimer l'année où y atteint y₀ (résoudre ax + b = y₀, puis revenir à l'année) ;
    estimer y avec un ajustement z = ln y (calculer z, puis y = eᶻ) ×3 — TCOMP-328
12. **N12** Problème, deux cases, 3 var. : tableau (rang de l'année, valeur), droite de la calculatrice y = ax + b ;
    estimer la valeur d'une année future, puis la première année où elle dépasse un seuil — émissions de CO₂,
    loyer moyen, nombre d'abonnés. Erreurs case 1 : rang décalé de 1 (année − année de départ, sans + 1) ; l'année
    mise à la place du rang ; a et b échangés. Case 2 : rang donné au lieu de l'année ; arrondi au-dessous au lieu
    du premier entier au-dessus ; rang décalé de 1 — TCOMP-328
13. **N13** Carte « nuage à allure exponentielle → z = ln y ; si z ≈ ax + b, alors y ≈ eᵇ·eᵃˣ ; vérifier que le
    nuage (x ; z) est presque aligné ; d'autres changements existent (t = x², z = 1/y) » — TCOMP-323
14. **N14** Cours, choix simple, 2 var. : z = ln y et z = ax + b, alors y = ? (eᵇ·eᵃˣ ; eᵃˣ + eᵇ ; ln(ax + b) ;
    a·eˣ + b) ; quel changement pour un nuage à allure exponentielle ? (z = ln y ; z = eʸ ; t = x² ; z = 1/y) ×2 —
    TCOMP-323
15. **N15** Méthode, étapes à ranger, 2 var. (estimer y ; trouver un seuil) : calculer zᵢ = ln yᵢ ; vérifier que le
    nuage (xᵢ ; zᵢ) est presque aligné ; ajustement affine z = ax + b à la calculatrice ; revenir à y = eᵇ·eᵃˣ ;
    puis estimer y (ou résoudre y > s) ×2 — TCOMP-323
16. **N16** Problème, deux cases, 3 var. : désintégration radioactive, concentration d'un médicament, loi de Moore —
    tableau, ajustement z = ax + b de z = ln y fourni ; k de y = k·eᵃˣ arrondi au dixième, puis une estimation
    arrondie à l'unité. Erreurs case 1 : k = b ; k = ln b ; k = eᵃ. Case 2 : z donné au lieu de y (ax + b) ;
    eᵃˣ sans k ; a et b échangés dans l'exposant — TCOMP-328

**Partie 3 · Mesurer les inégalités**

17. **N17** Carte « D₁ : plus petite valeur telle qu'au moins 10 % des valeurs lui soient inférieures ou égales ;
    D₉ : de même pour 90 % ; série rangée de n valeurs : D₁ est la valeur de rang n/10 arrondi à l'entier au-dessus ;
    comme Q₁ pour 25 % » — TCOMP-202
18. **N18** Méthode, étapes à ranger, 2 var. : D₁ d'une série de n valeurs (ranger dans l'ordre croissant ; calculer
    n/10 ; prendre l'entier égal ou juste au-dessus ; lire la valeur de ce rang) ; D₉ sur les fréquences cumulées
    (tracer le polygone ; repérer 0,9 en ordonnée ; lire l'abscisse du point de la courbe) ×2 — TCOMP-202
19. **N19** Carte « rapport interdécile D₉ / D₁ : combien de fois le seuil des 10 % les plus aisés dépasse celui des
    10 % les plus modestes ; plus il est grand, plus la répartition est inégale ; sans unité » — TCOMP-331
20. **N20** Problème, trois cases (rapport A, rapport B au dixième, puis choix de la plus inégale), 3 var. : salaires
    de deux entreprises, revenus d'un pays à deux dates, deux régions ; D₁, médiane et D₉ donnés. Erreurs (cases 1
    et 2) : D₁ / D₉ ; D₉ − D₁ ; D₉ / médiane — TCOMP-331

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → N3, N5, N6 ; partie 2 → N8, N9, N11,
N12, N14, N15, N16 ; partie 3 → N18, N20.

**Erreurs prévues des publiés.** `question:specs --file` (100 tirages, export de la prod du 2026-12-13), variations
retenues seulement : **18 modèles** à compléter (export → `update-published-questions.ts`, lancé par David ; trois
erreurs par case sans erreur, rien d'autre ne change). Les 10 autres (2d014bcb, 337d4c9f, 49fac266, 50bf587d,
582f94b1, 860f59fc, 8725107f, a6cc7712, ef8ade24, f3cb0c7a) n'ont rien à compléter.

- Partie 1 : `1c65d58e` v1–v3, deux cases (x̄ et ȳ échangés ; somme non divisée ; divisé par n − 1) · `7461bb44` v1
  (valeur lue sur l'abscisse voisine ; abscisse rendue au lieu de l'ordonnée).
- Partie 2 : `e65efb64` v1 case 2, v3, v4 (b de signe changé ; arrondi par troncature ; b = x̄ − a ȳ ; b = ȳ + a x̄) ·
  `4f328c8c` v2 (b = gy + a gx ; b = gx − a gy ; b = gy − a) · `43f1fd84` v2 (carré des écarts oublié : somme des
  écarts ; écart pris en valeur de x) · `f88cc70d` v1 (idem) · `a573d517` v1–v3 (a et b échangés ; x et y
  échangés : (y − b)/a pour une valeur de y ; rang décalé) · `17f35a67` v1–v4 (ln y arrondi par troncature, log
  décimal ; z au lieu de y, e^(ax₀) sans eᵇ ; k = b, k = ln b ; partie entière sans + 1) · `80850db7` v1–v2 (z au
  lieu de y ; 1/z oublié, x₀ au lieu de x₀²) · `68ee10e5` v1–v2 (k = y/x au lieu de y/t ; a et b échangés) ·
  `007822c5` v2, quatre cases (y au lieu de 1/y ; arrondi trop tôt).
- Partie 3 : `d0970fef` v5 case 2 (D₉ lu à 0,1 ; abscisse et ordonnée confondues).
- Préparation (2de) : `7d6cf480` v1 (Δx / Δy ; signe ; yB − yA sur xA − xB) · `7f308eb4` v2–v4 · `82ba1365` v2
  (25 % pris pour 75 % ; n/4 sans arrondi) · `a4de4154` v1 · `ba0925ce` v1 · `f5585668` v1–v2 (pente inversée,
  ordonnée à l'origine lue à x = 1, signe) — erreurs relevées au lot, une case à la fois.

Une erreur prévue n'est gardée que si elle ne peut égaler la bonne réponse sur aucun tirage ; une case qui en garde
moins de trois est dite au journal, avec la raison.

## Lot écrit (2026-12-13)

- Générateur `docs/wip/questions/series-tcomp-ajustement.py` → `scripts/questions/tcomp-series-ajustement/` (20
  modèles). Ordre affiché des étapes à ranger (N9, N18 : `3, 0, 1, 2` ; N15 : `4, 0, 1, 2, 3`) relu par
  `ranger-attendus.ts`.
- **Écart à la phase 0** : N16 est tagué **TCOMP-323** (changement de variable), pas TCOMP-328 : un point doit être
  sur le nœud du modèle ou sur sa notion, et TCOMP-328 est sous « ajustement affine » (`migration-rangement.ts`).
  N7 : la carte dessine le nuage, la droite et G (bloc `nuage`), les écarts verticaux sont dits, pas dessinés (le
  bloc ne les trace pas).
- `question:specs` 20/20 importables, sans avertissement ; chacune des 20 erreurs prévues des problèmes (N12, N16,
  N20) sondée : elle se déclenche avec son message. Titres absents de la prod (MCP) ; `create-questions` en
  simulation : 20 à créer.
- Essai local : 20 brouillons en base locale (copie dans le scratchpad) ; aperçus admin (`pnpm voir --chrome`, port 5177) de N1, N12, N16, N20, verso des cartes N1 et N7 retourné par un script Playwright (nuage, droite, G) :
  0 erreur de console. Retouches après l'aperçu : N20 (en-têtes « Entreprise A », valeurs rondes, revenus mensuels en
  euros), N7 (données du nuage, ȳ = 7,5).
- Erreurs prévues des 18 publiés : instantané `scripts/questions/tcomp-series-ajustement-publies/`, générateurs
  `docs/wip/questions/series-tcomp-ajustement-erreurs-p2.py` (partie 2) et `…-erreurs-p13.py` (parties 1 et 3,
  Préparation) → `scripts/questions/tcomp-series-ajustement-erreurs/`, lot `ajustement-erreurs-tcomp` ajouté à
  `update-published-questions.ts`. **113 erreurs**, une spec chacune ; `question:specs` 18/18 sans avertissement sur
  les variations retenues ; contrôle par script : seuls `expectedErrors` et les specs ajoutées changent ; simulation
  contre la prod : 18 cibles, 113 specs neuves rouges sur le contenu actuel (preuves), aucun arrêt.
- Pistes de la phase 0 écartées parce qu'elles égalent la bonne réponse sur un tirage permis (raison en commentaire
  dans les générateurs) : `1c65d58e` v2 x̄/ȳ échangés ; `7461bb44` v1 note voisine, abscisse rendue ; `7d6cf480` v1
  Δx/Δy ; `f5585668` v1 pente inversée, signe de p, m et p échangés ; `82ba1365` v2 n/4 sans arrondi (n multiple
  de 4) ; `e65efb64` v1 troncature ; `43f1fd84` v2 sans carré, écart en x ; `a573d517` v1 x et y échangés, v2 a et b
  échangés ; `80850db7` v1 z au lieu de y ; `68ee10e5` v2 a et b échangés ; `007822c5` v2 arrondi trop tôt ; `17f35a67`
  v1 troncature. Remplacées par d'autres erreurs quand il y en avait.
- Cases à moins de trois erreurs : `1c65d58e` v2 (deux par case), `7461bb44` v1, `7d6cf480` v1, `f5585668` v1,
  `82ba1365` v2, `17f35a67` v1 (deux chacune).

Écritures en prod, par David, **après le merge de la PR du lot**, depuis le worktree de rangement (chemins absolus) :

```bash
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-tcomp-ajustement-rangement/scripts/create-questions.ts --dir /Users/david/Coding/js/ubumaths-wt-series-tcomp-ajustement-rangement/scripts/questions/tcomp-series-ajustement --publier
pnpm tsx /Users/david/Coding/js/ubumaths-wt-series-tcomp-ajustement-rangement/scripts/update-published-questions.ts --lot ajustement-erreurs-tcomp --publier
```

## Brouillons en prod et migration de rangement (2026-12-13)

- David a lancé `create-questions --publier` : 20 brouillons créés (vérifiés en prod : 20 `draft`, aucun rangé) ;
  ids commités sur la branche `feat/series-tcomp-ajustement-rangement`.
- David a lancé `update-published-questions --lot ajustement-erreurs-tcomp --publier` : 18 cibles, 18 modifiées, toutes
  relues conformes (statut `published` gardé).
- `migration-rangement.ts` : 20 « rangé », aucun refus → `20261213212032_questions_tcomp_series_ajustement_rangement_tags.sql`.
  `migrations-rangement-tags.test.ts` : vert avec (620 réussis), rouge sans (`select 1` : 4 échecs, tous sur cette
  migration). Une copie en double (`…212040…`, créée par une relance du script) faussait la première preuve : supprimée
  avec l'accord de David, preuves refaites. Question d'accès :
  personne ne lit rien de neuf (brouillons rangés et tagués, visibles des seuls admin et prof).
- `security-auditor` : aucun finding bloquant ; structure identique à la migration sœur du Logarithme hors données
  (compte attendu 20) ; en prod, 20 brouillons sans nœud ni tag, chemins et points résolus ; aucune autre migration en
  attente. Avant `db:migrate` : `migration list --linked`, seule 20261213212032 en attente.

## Fichier des séries (2026-12-14)

- 20 modèles neufs publiés par David (`publier-lot --publier` : 20/20, statut relu en base).
- Générateur `docs/wip/questions/series-tcomp-ajustement-fichier.py` (ids, titres, nombres de variations et nœuds lus
  en prod, MCP lecture seule) → `scripts/series/chapitres/T_COMP-ajustement.json` : 29 séries, 147 questions, comme
  la composition (bilans 9, 19, 8 ; deux questions par modèle dans le bilan de la partie 3).
- Simulation contre la prod : 29 séries prêtes, 0 refus ; 0 chapitre de classe lié.
- Essai local (copie dans le scratchpad, `--modeles-par-titre`) : 20 neufs et 5 emprunts publiés en local par SQL,
  T_COMP ajouté en local à 4 emprunts (niveaux en retard sur la prod), `2d014bcb` absent en local ôté de la copie ;
  modèle « (essai) » `c0c0…c101` lié au chapitre `c0c0…c102`. 29 enregistrées, rattachées, publiées ; relance :
  0 écriture. `pnpm voir` côté prof : Préparation dans sa section, trois parties, groupes, bilans en fin de partie,
  0 erreur de console.

- Écriture en prod par David (`creer-series-chapitre --publier`, sur le fichier du worktree) : 29 enregistrées,
  29 rattachées, 0 publication (aucun chapitre lié). Vérifié en prod : 29 séries, 29 rattachements, 1 en Préparation,
  aucune série typée sans notion ni partie, 88 lignes et 147 questions (comme le fichier), 41 lignes à variations
  retenues. Fichier commité avec ses ids, #4046 mergée.

## Journal

- 2026-12-13 : chapitre pris (premier non coché du journal d'année), inventaire, découpage, composition et page à cocher.
- 2026-12-13 : composition et questions 1 à 5 validées (« oui ») ; phase 0 du lot proposée (20 neufs, erreurs prévues de 18 publiés).
- 2026-12-13 : phase 0 du lot validée (« oui ») ; worktree `series-tcomp-ajustement` ouvert.
- 2026-12-13 : lot écrit (20 neufs, 113 erreurs prévues sur 18 publiés), vérifié, PR ouverte.
- 2026-12-13 : #4031 mergée ; worktree `series-tcomp-ajustement-rangement` ouvert.
- 2026-12-13 : 20 brouillons créés en prod par David ; migration de rangement écrite, test rouge sans, vert avec.
- 2026-12-13 : erreurs prévues écrites en prod par David (18 publiés modifiés, relus conformes).
- 2026-12-13 : #4038 mergée ; `migration list --linked` : seule 20261213212032 en attente.
- 2026-12-14 : `db:migrate` lancé par David ; en prod, les 20 brouillons ont leur nœud et leur point (seuls brouillons
  T_COMP) ; relecture demandée.
- 2026-12-14 : relecture validée par David (validation 4, « je valide ») ; `publier-lot` simulé : 20 brouillons passent le
  contrôle ; publication demandée.
- 2026-12-14 : 20 neufs publiés par David ; fichier des 29 séries écrit, simulé, essayé en local ; écriture en prod
  demandée.
- 2026-12-14 : 29 séries écrites en prod par David, vérifiées ; #4046 mergée ; chantier clos, journal archivé.
