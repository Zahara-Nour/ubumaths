# Chantier `lois-post-bac` — lois, tests et graphiques statistiques post-bac dans l'Atelier

## Reprendre ici

_Mis à jour le 2026-12-09, PR « somme face à R » ouverte._

- **État** : lots 1 à 4 mergés ; comparaison avec R faite (#3795) ; la somme S = X + Y a sa référence R (`somme-reference.test.ts`, PR ouverte, cf. section en bas).
- **Prochaine action** : merger la PR de la somme, puis **clôture** du chantier : versement du durable dans `docs/systeme/`, archivage du journal et des quatre phases 0 (`docs/archive/`), mesures de l'étude Rust/WASM (machine au repos, une série à la fois, cf. mémoire `project_etude-rust-wasm`).
- **En attente de David** : rien.
- **Pièges en cours** : R est sur le Mac mini (`/opt/homebrew/bin/Rscript`, installé le 2026-12-09) ; R écrit `"two.sided"` ; `n` est un nom réservé (prendre `t`) ; le JSON écrit par les scripts `scripts/lois/` est reformaté par prettier au commit ; serveur de dev par `env -u PUBLIC_SUPABASE_URL -u SUPABASE_URL -u SUPABASE_SERVICE_ROLE_KEY -u PUBLIC_SUPABASE_ANON_KEY pnpm dev --port <port> --strictPort`.
- **Worktree / branche** : `ubumaths-wt-lois-post-bac-somme-r`, `test/lois-post-bac-somme-r`.

## Décisions de cadrage (David, 2026-12-06)

D6 remplace la liste des graphiques de D4 là où elles diffèrent (D4 reste pour l'historique).

- **D1 — Variance** : on propose les deux, σ (division par n, celle du programme, décision du 2026-09-16) **et** s (division par n − 1, l'écart type d'échantillon), comme les calculatrices.
- **D2 — Tests et « l'Atelier ne valide pas »** :
  - sans seuil donné, la p-valeur et sa lecture, sans conclusion (« si H₀ était vraie, un écart au moins aussi grand arriverait dans 1,2 % des cas environ ») ;
  - avec un seuil donné par l'élève (`au seuil 5 %`), la règle de décision appliquée : « p ≈ 0,012 < 0,05 : au seuil de 5 %, on rejette H₀ » ;
  - jamais de phrase sur le monde réel (« donc le traitement est efficace ») ; jamais « on accepte H₀ », toujours « on ne rejette pas H₀ ».
- **D3 — Ordre** : lot 1 = lois de Poisson, Student, khi-deux, avec les quantiles de toutes les lois, et l'aire coloriée sous la courbe ; lot 2 = tests (proportion, Student à un et deux échantillons et apparié, khi-deux d'adéquation et d'indépendance branché sur `.croiser`), intervalles de confiance. Ensuite : hypergéométrique, Fisher, gamma, bêta.
- **D4 — Graphiques** : à faire, dans l'ordre : aire coloriée sous la courbe ; histogramme d'une liste avec choix des classes ; boîtes à moustaches côte à côte ; théorème central limite en simulation. Plus tard si besoin : diagramme quantile-quantile, fonction de répartition observée. Écartée : la courbe de densité lissée (réglage de largeur, confusion avec la densité d'une loi).
- **D6 — Représentations graphiques** (page à cocher https://claude.ai/artifact/9gGAhooTwtW1HnUDqNwuaa, 28 fiches, réponses relues le 2026-12-06 ; reprend et complète D4) :
  - **Garder (16)** :
    - lot 1, lois : aire coloriée aux bornes qu'on fait glisser ; densité et fonction de répartition côte à côte, reliées par un curseur ; paramètres de la loi au curseur ; deux lois superposées (approximations) ; quantile lu à l'envers ;
    - lot 2, tests : dessin d'un test (loi sous H₀, zone de rejet, valeur observée, p-valeur) ; tableau observé / attendu / contributions au khi-deux ; diagramme en mosaïque d'un tableau croisé ; cent intervalles de confiance (ceux qui ratent en rouge) ;
    - données et simulation : histogramme d'une liste, classes réglables ; boîtes à moustaches côte à côte ; diagramme en points ; nuage aux points qu'on déplace (droite et r en direct) ; carrés des écarts dessinés ; théorème central limite en simulation ; loi des grands nombres (existe déjà, à garder telle quelle).
  - **Plus tard (10)** : loi construite en tirant les barres ; univers qui rétrécit (probabilité conditionnelle) ; Bayes et le test médical ; estimation de π au hasard ; rééchantillonnage ; test par permutation ; les deux risques et la puissance ; boîte avec valeurs aberrantes ; courbe des fréquences cumulées dans l'Atelier ; diagramme quantile-quantile.
  - **Non (2)** : courbe de densité lissée ; matrice de corrélations.
- **D7 — Lot 3** (David, 2026-12-06) : les graphiques de données et de simulation de D6 forment un lot 3, après les tests.
- **D8 — Ressources hors graphiques** (page à cocher https://claude.ai/artifact/FeuerbyxEw8bcBgJeAiWjR, 37 fiches, réponses relues le 2026-12-06) :
  - **Garder (17)** :
    - lois et calculs : loi d'une somme de deux variables ; approximations annoncées (valeur exacte et écart à côté) ; calculs précis loin du centre et pour n > 1000 ; valeurs de référence calculées par SciPy pour nos tests automatiques ;
    - indicateurs : centrer-réduire une liste (score z) ; regrouper une liste en classes ; coefficient de variation ; mode ; covariance affichée ;
    - quartiles : garder **en plus** la convention des calculatrices, pour la comparer aux quartiles du programme (commentaire de David ; la convention du programme reste celle de l'Atelier). **Tranché (David, 2026-12-06)** : la méthode des deux moitiés (Q1 = médiane de la moitié basse, Q3 = médiane de la moitié haute, médiane exclue si n impair), nommée par la méthode et non par une marque, affichée après celle du programme : « Q1 = 7, Q3 = 14 (méthode des deux moitiés, celle de certaines calculatrices : Q1 = 6, Q3 = 16) ». Vérifié dans `extern/numworks-epsilon` : NumWorks suit la convention du programme en France (`country_preferences.csv`, `CumulatedFrequency`), les deux moitiés ailleurs ; TI et Casio (réglage « Std ») à vérifier sur la doc des constructeurs en phase 0.
    - tests (lot 2) : comparer deux proportions ; test z d'une moyenne (σ connu) ;
    - présentation des réponses : réponse de test toujours bâtie pareil ; hypothèses en clair, unilatéral ou bilatéral ; valeur critique et région de rejet ; erreur-type et marge d'erreur ; conditions d'application rappelées ;
    - simulation : tirer au hasard dans une liste, avec ou sans remise.
  - **Plus tard (18)** : loi d'un couple ; lois de Pascal, Weibull et log-normale, Cauchy, et les autres lois de R ; asymétrie et aplatissement ; ajustements non affines directs ; corrélation de rang ; test F ; test sur la pente ; **ANOVA** (D5 assoupli : plus tard, plus hors champ) ; tests sans hypothèse de normalité ; tests de normalité ; test exact de Fisher, McNemar, Poisson ; puissance et taille d'échantillon ; taille d'effet ; répéter une expérience décrite par l'élève ; jeux de données d'exemple.
  - **Non (1)** : corrections pour tests multiples.
- **D5 — Hors champ** : modèles linéaires complets, ANOVA, séries temporelles, classification.

## Découpage du lot 1 (2026-12-06)

1. **L1a — Calcul** (`src/lib/statistics/`, tests seuls) : fonctions spéciales (log-gamma, gamma et bêta incomplètes régularisées), lois de Poisson, Student, khi-deux (densité, répartition, queues, quantiles), quantiles des lois existantes, binomiale approchée au-delà de n = 1000 ; valeurs de référence SciPy dans `tests/fixtures/`.
2. **L1b — Les trois lois** au registre et dans ` ```loi ` (`.poisson`, `.student`, `.khideux`), moments, refus ; petites probabilités et « ≈ 1 » (Q-L1-4) ; binomiale jusqu'à n = 1 000 000.
3. **L1c — Quantiles** `P(X ⩽ ?) = 0,95` : registre, bloc, dessin de l'aire et de la flèche.
4. **L1d — Approximations** `.approcher X par N | P | Y`, deux lois superposées, correction de continuité (Q-L1-5).
5. **L1e — Somme** `S = X + Y`.
6. **L1f — Densité et répartition côte à côte**, curseur, quantile lu sur F.
7. **L1g — Poignées** de l'aire (Atelier seulement, Q-L1-6).
8. **L1h — Paramètres au curseur** (loi refaite en direct).

## PR L1a — calcul (2026-12-06, #3708 mergée)

- Modules : `special-functions.ts` (ln Γ par l'erreur de Stirling, gamma et bêta incomplètes, point-selle de Loader), `tails.ts` (queues, encadrements, quantiles), `poisson.ts`, `student.ts`, `chi-squared.ts`, `binomial-float.ts` ; `normalQuantileOf`, `exponentialQuantile` dans `density.ts`.
- Φ⁻¹ : le pas de Halley était sauté au-delà de |z| = 37 (N(100 ; 15²), p = 10⁻³⁰⁰ : écart 1,2 × 10⁻¹⁰) ; il ne l'est plus que si la densité sous-déborde.
- **SciPy n'est pas une référence à 1e-10** (mesuré) : P(X = k) de Poisson et densité du khi-deux par différence de ln Γ (~ 10⁻⁹ à 10⁶), queues de Poisson et du khi-deux à 10⁶ fausses à ~ 10⁻⁸ (P(X > 1 008 000) pour P(10⁶) : 6,7450852681 × 10⁻¹⁶ au lieu de 6,7450853567 × 10⁻¹⁶, vérifié par somme directe), quantiles de T(0,5) faux aux queues extrêmes. Référence : mpmath à 50 chiffres (même venv), SciPy en départ et contre-vérification.

## PR L1b — les trois lois au registre et dans ```loi (2026-12-06, #3713 mergée)

Worktree `ubumaths-wt-lois-post-bac-l1b`, branche `feat/lois-post-bac-l1b`.

- Bloc : `X ~ P(λ)` / `Poisson(λ)`, `T ~ T(ν)` / `Student(ν)`, `K ~ χ²(ν)` / `khi2(ν)` / `khideux(ν)` ;
  commandes `.poisson`, `.student`, `.khideux` (noms moteur `poisson`, `student`, `chisquared`).
- Calcul des événements : `statistics/law-events.ts` (événement ET contraire, chacun par ses queues) ;
  écriture : `statistics/probability-text.ts`.
- **Choix faits en codant, VALIDÉS par David le 2026-12-06** (rien d'écrit dans la phase 0) :
  1. Binomiale n > 1000 : **ni tableau ni bâtons**. La phase 0 disait « le tableau seulement autour de
     l'espérance » ; or, relevé dans le code, au-delà de 30 valeurs (n ⩾ 30) la binomiale n'a déjà ni
     tableau ni bâtons : B(1001) en aurait eu, B(1000) non. Choix qui ne change rien (même règle
     qu'aujourd'hui).
  2. Binomiale n > 1000 : `intervalle:` et `seuil:` refusés, le message le dit (les quantiles, L1c).
  3. Poisson : tableau de 0 à max(10, ⌈λ + 4√λ⌉) (au-delà, P(X = k) < 10⁻⁴ ; λ = 3 → 10 comme la
     phase 0), caché au-delà de k = 30 comme la binomiale ; `jusqu'à:` comme la géométrique.
  4. Q-L1-4 appliquée aux lois que nomme la phase 0 (normale, Student, khi-deux, Poisson,
     binomiale) ; géométrique, exponentielle et uniforme inchangées (« P(X ⩽ 1000) ≈ 1,000 » reste
     pour G(p)). Les cases du tableau gardent « 0,000 ».
  5. σ arrondi à 2 décimales (« σ(X) ≈ 1,73 »), la règle de toutes les lois ; la phase 0 écrivait 1,732.
  6. Après la revue (Opus) : `diagramme: oui` refusé pour χ²(ν) quand le quantile 99,9 % est
     sous 1 (ν ≲ 0,003 : toute la masse collée à 0 ; sans ce refus, l'axe tournait sans fin pour
     ν = 10⁻⁵). Le calcul reste. Pas de plancher sur ν lui-même (Q-L1-2 : « ν réel > 0 »).
  7. P(A | B) dont P(B) < 10⁻³⁰⁰ (P(X = 0 | X ⩽ 1) pour P(10⁶)) : « non calculée (la condition a
     une probabilité < 10⁻³⁰⁰) » au lieu d'une valeur fausse.

## PR L1c — quantiles (2026-12-06)

Worktree `ubumaths-wt-lois-post-bac-l1c`, branche `feat/lois-post-bac-l1c`.

- Moteur : `statistics/law-quantile.ts` (lois discrètes, flottants pour chercher, fractions pour
  trancher), `statistics/quantile-text.ts` (lignes) ; adaptateurs par loi et dessin :
  `ubumark/utils/law-quantile-scene.ts`. Atelier : `isEventProbability` accepte le quantile,
  grandeurs `quantile` / `quantileHigh`. `intervalle:` / `seuil:` rétablis au-delà de n = 1000.
- Vérifié face à SciPy : z₀,₉₅, t₁₀;₀,₉₇₅, χ²(4), B(2000 ; 0,3) (q = 634, I = [560 ; 640]),
  B(10⁶ ; 0,5), G(0,2), P(10⁵). Rendu vu à l'écran (Chrome, `test:verifs`) et PDF compilé par
  typst.ts (aire, flèches, bâtons).
- **Choix faits en codant, VALIDÉS par David le 2026-12-06** (« je suis tes recos ») :
  1. Écriture des réponses : « P(Y ⩽ a) = 0,95 pour a ≈ 1,645 » (densité) ; « plus petit k tel
     que P(X ⩽ k) ⩾ 0,95 : k = 8 (P(X ⩽ 7) ≈ 0,949 < 0,95 et P(X ⩽ 8) ≈ 0,979 ⩾ 0,95) »
     (discrète, les deux cumuls voisins pour justifier) ; « P(X ⩽ k) = 0,5 pour k = 1 » quand la
     valeur est atteinte pile ; deux « ? » : « P(a ⩽ T ⩽ b) = 0,95 pour a ≈ −2,228 et b ≈ 2,228 »
     - « autant de probabilité de chaque côté : P(T < a) = P(T > b) = 0,025 ».
  2. Assez de décimales pour qu'aucun cumul voisin ne s'écrive comme p (« ≈ 0,9497 < 0,95 »),
     15 au plus.
  3. Forme exacte quand elle existe : μ pour p = ½ (normale, Student : 0), `ln(20)/0,5 ≈ 5,991`
     pour l'exponentielle, fraction pour l'uniforme.
  4. Loi donnée par un tableau : « plus petite valeur x telle que … » ; aucune valeur qui convient
     → « aucune valeur de X ne vérifie … ».
  5. Dessin : seulement le premier quantile, et seulement s'il ouvre `probabilités:` sans `aire:` ;
     `aire:` n'accepte pas de quantile. Densité : aire de p, flèche de « 0,95 » (écrit dans l'aire)
     vers a, « a ≈ 1,645 » au pied de l'axe ; bâtons : ceux de l'événement en couleur, les autres en
     gris, flèche « k = 8 » au-dessus du bâton.
  6. `P(Y = ?) = 0,2` refusé (« un quantile se cherche avec ⩽, <, ⩾ ou > »), un seul « ? » dans un
     encadrement refusé (le message donne la forme à écrire).
- **Revue Opus (2026-12-06), à corriger avant la PR** :
  1. **Bloquant** : `P(? < X < ?)` discret calculé avec la règle `⩽` puis écrit avec `<` —
     B(100 ; 0,5) rend « P(a < X < b) ≈ 0,965 ⩾ 0,95 pour a = 40 et b = 60 » alors que
     P(40 < X < 60) ≈ 0,943 ; bâtons coloriés faux aussi (`law-quantile-scene.ts` ~428,
     `quantile-text.ts` ~268). **Décision de David (2026-12-06) : décaler d'un cran** — `<` : a = point d'après la borne `⩽`… soit l'événement strict vrai, a − 1 et b + 1 en entier, point d'avant / d'après pour un tableau.
  2. Quantile `⩽` près de 1 (G(10⁻⁵), p = 1 − 10⁻¹⁴) décalé : comparer P(X > k) ⩽ 1 − p
     (`law-quantile.ts` ~147).
  3. Cumuls voisins écrits pareil (« ≈ 0,999999999999990 » des deux côtés, « ≈ 1,00000000000000 ») :
     forme « ≈ 1 (contraire …) » (`quantile-text.ts` ~70-129).
  4. p à plus de 15 chiffres refusé à tort (« strictement entre 0 et 1 ») dans `parseQuantile`.
  5. Hors du support : B(2 ; 0,5), `P(X ⩾ ?) = 0,2` rend k = 3 ; le tableau dit « aucune valeur ».
- **Revue corrigée (2026-12-06)**, chaque point par un test rouge d'abord (`quantiles.test.ts`,
  « revue de L1c ») : 1. `P(? < X < ?)` : a − 1 et b + 1 (point d'avant / d'après d'un tableau,
  une unité plus loin hors du tableau), règle écrite P(X ⩽ a), P(X ⩾ b), bâtons des valeurs
  retenues coloriés, flèches sur a et b ; 2. p > ½ en flottants comparé par le contraire
  (G(10⁻⁵), p = 1 − 10⁻¹⁴ : k = 3 223 604, mpmath) ; 3. au-delà de 15 décimales, écriture
  scientifique du côté petit à assez de chiffres (« ≈ 1 (contraire ≈ 1,0000001 × 10⁻¹⁴) ») —
  aussi pour p tout petit ; 4. refus « la probabilité a au plus 15 chiffres » ; 5. k hors du
  support → « aucune valeur de X ne vérifie … » (étiquettes des lois entières bornées au support).

## PR L1d — approximations (2026-12-06)

Worktree `ubumaths-wt-lois-post-bac-l1d`, branche `feat/lois-post-bac-l1d`.

- Calcul : `statistics/approximation.ts` (N et P choisies, queues des lois, correction de
  continuité) ; bloc : option `approximation:` (`ubumark/utils/law-approximation.ts`, parseur,
  scène, Typst, Svelte) ; commande `.approcher X par N | P | Z` (`law-commands.ts`, nom moteur
  `approximate`).
- Vérifié face à SciPy (B(100 ; 0,3) par N et par P, T(10) par N(0 ; 5/4) et N(0 ; 1),
  B(1000 ; 0,002) par P(2), conditionnelle, valeur absolue, près de 1). Rendu vu à l'écran
  (`test:verifs`, ordi-chrome, trois captures) ; fiche compilée par le compilateur de la
  production (`scripts/fiches/compile-prod.mjs`) et ses pages relues.
- **Choix faits en codant, à valider par David** (la phase 0 ne les tranche pas) :
  1. Le bloc d'une fiche s'écrit `approximation: N` / `P` (paramètres choisis), une loi
     (`N(30 ; 20)`, `P(λ)`, `T(ν)`, `χ²(ν)`), ou `Z ~ N(0 ; 1)` (ce qu'écrit `.approcher T par Z`).
     Lois qui approchent : normale, Poisson, Student, khi-deux seulement.
  2. Écriture : une ligne « Approximation : N(30 ; 21), même espérance et même variance que X »
     avant les probabilités ; sous chacune « avec N(30 ; 21) : ≈ 0,138, écart ≈ 0,026 », puis
     « avec N(30 ; 21) et la correction de continuité : P(X ⩽ 25,5) ≈ 0,163, écart ≈ 7,5 × 10⁻⁵ ».
     Pas de « (exacte) » derrière la ligne exacte (la phase 0 l'écrivait) : la ligne reste
     celle de la loi, inchangée. Écart à deux chiffres significatifs (0,026 : la phase 0
     arrondissait 0,0255 à 0,025 dans son exemple).
  3. « Sans correction » = l'événement relu en entiers, comme la loi exacte le lit : P(X < 25) →
     P(X ⩽ 24), écrit dans la ligne quand il diffère de l'écrit ; P(X = 30) sans correction
     « = 0 (loi à densité) ».
  4. Ni E, V, σ, ni les quantiles n'ont de valeur approchée ; un événement impossible ou certain
     n'a pas de ligne approchée.
  5. Loi donnée par un tableau : refusée (« pas encore »).
  6. Dessin : les bâtons de la loi exacte sur μ ± 4σ, même pour B(100 ; 0,3) qui n'en a pas
     seule ; plus de 60 valeurs → aucun dessin (les lignes restent) ; au-delà de 20 bâtons, une
     valeur écrite sur cinq. Par P : deux séries de bâtons, la seconde hachurée. Loi à densité :
     le cadre de la loi exacte, l'autre courbe en pointillés, l'axe vertical à la plus haute.
  7. `.approcher X par N` : N et P sont toujours les familles, jamais une variable de l'élève.
     Le décor de l'exemple du catalogue retient une loi (`law:X` dans `exampleSetup`).
- **Revue Opus (2026-12-06)** : rien de bloquant, valeurs justes partout où elle a sondé.
  Corrigés, test rouge d'abord (`approximations.test.ts`, « revue de L1d ») : condition qui
  couvre tout le support plus écrite (« P(X ⩽ 25 | X) ») ; quantile dessiné avec P : seuls les
  bâtons de la loi exacte marqués ; paramètre choisi écrit jusqu'à 40 décimales (tronqué à 12,
  il faussait le calcul) ; P(X = 30 | X ⩾ 25) sans correction écrit « = 0 (loi à densité) » ;
  G par P : le bâton de 0 dessiné ; `.approcher X par Poisson` → la liste des choix.
  **Question laissée à David** : au-delà de 60 valeurs (B(200 ; 0,3) par P : 63), ou une loi
  écrite loin de la loi exacte, le dessin disparaît sans mention ; et une loi dissymétrique est
  coupée à μ + 4σ (G(0,2) : jusqu'à 23, P(X > 23) ≈ 0,006) sans « valeurs suivantes non
  représentées ». Ajouter une mention ? (recommandation : oui, la mention des lois géométrique
  et de Poisson.)
- **Tranché par David (2026-12-06, « je suis tes recos »)** : les 7 choix ci-dessus sont gardés
  tels quels ; la mention est ajoutée, dans une petite PR L1d-bis avant L1e : dessin coupé →
  « valeurs au-delà de 23 non représentées (P(X > 23) ≈ 0,006) » ; aucun dessin → « trop de
  valeurs à dessiner (63) : seules les probabilités sont données » ; écran et PDF, ~2 tests.

## PR L1d-bis — mention sous le dessin (2026-12-06)

Worktree `ubumaths-wt-lois-post-bac-l1d-bis`, branche `feat/lois-post-bac-l1d-bis`.

- `approximationWindow` rend `{ drawn, first, last }` ou `{ drawn: false, count }` ;
  `approximationWindowNote` écrit la mention (`LawScene.chartNote`), qui remplace celle de la loi
  seule quand l'approximation est dessinée ; écran (`StatChart.svelte`, mention seule sans dessin)
  et PDF (`stat-chart-typst.ts`).
- **Choix fait en codant** : la mention vaut pour chaque côté coupé, gauche compris — B(100 ; 0,3)
  écrit « valeurs en deçà de 11 non représentées (P(X < 11) ≈ 1,6 × 10⁻⁶) ; valeurs au-delà de 49
  non représentées (P(X > 49) ≈ 2,2 × 10⁻⁵) » (comme les lois géométrique et de Poisson, qui le
  disent toujours). Queues à 3 décimales, deux chiffres significatifs en deçà (SciPy : 0,0059,
  1,56 × 10⁻⁶, 2,21 × 10⁻⁵).
- Vérifié : 7 tests (« L1d-bis »), `test:verifs` ordi-chrome (G(0,2) par N, B(200 ; 0,3) par P,
  captures vues), fiche compilée par `compile-prod.mjs` et sa page relue.

## PR L1e — somme S = X + Y (2026-12-06)

Worktree `ubumaths-wt-lois-post-bac-l1e`, branche `feat/lois-post-bac-l1e`.

- **Tranché par David (2026-12-06, « je suis tes recos »)** : jusqu'à 1 000 valeurs (phase 0) ;
  tableau affiché jusqu'à 12 valeurs, au-delà les bâtons seuls ; le bloc d'une fiche apprend
  `S = X + Y` suivi des deux lois. Constat qui a amené la question : la loi donnée par un tableau est
  plafonnée à 12 valeurs (`STAT_CHART_LIMITS.lawValues`) et ses nombres à 15 chiffres.
- Calcul : `statistics/law-sum.ts` (toutes les paires sur dénominateurs communs) ;
  `Fraction.sum` (une seule réduction) et `Fraction.parseComputed` (sans plafond, jamais pour une
  saisie) ; `randomVariable` passe par `Fraction.sum` (B(500 ; 0,3) + B(499 ; 0,5) : 2,2 s → 0,34 s).
- Bloc : `ubumark/utils/law-sum.ts` (lecture, familles, moments des refus) ; parseur
  `readLawSum` (les trois lignes vidées ; famille → `S ~ …` à la place ; loi finie posée comme un
  tableau après la lecture) ; `LawData.sum` ; scène `withSum` (titre, « E(S) = E(X) + E(Y) = 7 »).
- Atelier : `lawSum` (law-commands), `lawSumLine` (conduite/line.ts) ; la tête retenue est
  `S = X + Y` puis les deux lois (un tableau sur une ligne `X = 1 ; 2 : 0,5 ; 0,5`).
- Vérifié face à SciPy et aux fractions de Python : deux dés, B(10 ; 0,3) + B(5 ; 0,5)
  (P(S = 0) = 282475249/320000000000, P(S ⩽ 4) = 0,2987), B(15 ; 0,3), B(500 ; 0,3) +
  B(499 ; 0,5) (P(S ⩽ 400) = 0,5271).
- **Choix faits en codant, à signaler à David** :
  1. Titre « Loi de S = X + Y (X et Y supposées indépendantes) » (+ « : B(15 ; 0,3) » pour une
     famille) ; phrase de l'Atelier « S = X + Y, X et Y supposées indépendantes : S prend 11
     valeurs, de 2 à 12 » ou « … : S suit B(15 ; 0,3) ».
  2. Probabilités en fractions si tous les dénominateurs sont ⩽ 10 000 (deux dés), sinon arrondies
     à 3 décimales (comme une loi binomiale) ; E et V en décimal quand il tombe juste.
  3. Plus de 60 valeurs : aucun bâton, la mention de L1d-bis (« trop de valeurs à dessiner (71) »).
  4. Somme de trois variables (`T = S + Z`) refusée : « S est déjà une somme… pas encore ».
  5. Les lois de X et Y sont lues une fois : changer X ensuite ne refait pas S (comme les
     paramètres d'une loi).
- Revue a posteriori de #3720 (Sonnet) : rien à corriger ; branche inatteignable « trop de valeurs »
  sans nombre → plus de mention (corrigé ici). Test L1d-bis de `e2e/verifs` qui cherchait
  `rect.stat-baton` (classe inexistante, test vide) → `rect.stat-barre`.
- **Revue Opus (2026-12-06)**, reprise le jour même (e5926d9abc) — 1 : `small` limité aux sommes
  calculées ; 2 : `A = P(X ⩽ 3)`, `M = E(X)` refusés (« tape P(X ⩽ 3) seul » : sans ce refus, A
  retenait « P(X<=3) » non calculé, comme avant L1e), `C = B + X` dit « B est déjà une valeur, pas
  une variable aléatoire » ; 3 : laissé (une commande de loi remplace aussi sans rien dire) ; 4 :
  message propre à la somme. Détail de la revue :
  1. **À corriger** : `tableQueryLines` arrondit aussi les lois d'AUTEUR de dénominateur > 10 000
     (`P = 0,00001 ; 0,99999` : « ≈ 1,0 × 10⁻⁵ » au lieu de « = 1/100000 ») → limiter `small` aux
     sommes calculées, test rouge d'abord.
  2. `A = P(X <= 3)`, `M = E(X)`, `C = B + X` (B valeur) captés par `lawSumLine` avec un message de
     somme hors sujet → ne capter que les lignes où toutes les majuscules sont des lois, ou un
     message juste.
  3. `.uniforme S 1 4` puis `S = X + Y` remplace S sans rien dire (cohérent avec une commande de loi).
  4. `.approcher U par N` sur une somme calculée : « pas encore pour une loi donnée par un tableau »
     alors que l'élève n'a pas écrit de tableau → message propre à la somme.

## PR « ranger une probabilité » (2026-12-06, après #3724)

Worktree `ubumaths-wt-lois-post-bac-ranger`, branche `feat/lois-post-bac-ranger`. Validé par David
(« je valide », recommandation : ranger plutôt que refuser).

- Atelier : `lawValueLine` (conduite/line.ts) calcule chaque `P(…)`, `E(…)`, `V(…)` sur une loi
  retenue comme tapé seul (session `quiet`, `fullPrecision`), la remplace par sa valeur (fraction,
  sinon flottant entier, `storedFloat` pour 10⁻³⁰⁵) et relit la ligne comme une définition ; note
  « P(X ⩽ 1) ≈ 0,841, rangée sans arrondi ». Une fonction `P`/`E`/`V` de l'élève reste la sienne.
- Scène : les lois uniformes (discrète, continue), normale et exponentielle n'avaient pas
  d'`indicatorValues` → valeur arrondie (0,333, 0,841) ; ajoutées (`exponentialValue`). Effet de
  bord voulu : la calculatrice (K12a) a aussi ces valeurs entières.
- Revue Sonnet : `A = P(T <= 2) = 0,5` rangeait `false` → refus ; quantile `A = P(X <= ?) = 0,95`
  et `P(X <= (1+2))` → refus qui disent la raison ; note dédoublée. Point ouvert pour David :
  fractions géantes (binomiale).

## PR L1f-a — fonction de répartition dessinée (2026-12-06, #3732 mergée)

Worktree `ubumaths-wt-lois-post-bac-l1f`, branche `feat/lois-post-bac-l1f`. Phase 0 § 6b et § 6e.

- Constat du relevé : `répartition: oui` n'écrivait que la **formule** de F (U, E), aucun dessin ;
  les lois discrètes la refusaient, N, T et χ² aussi (« pas de formule pour F(x) »).
- Parseur : `répartition:` accepté pour toute loi qui se dessine ; `LawData.cdfDrawn` avec
  `diagramme: oui`. Scène : `LawScene.cdfChart` (`CdfScene`, genre `repartition`) — courbe de F
  sur le cadre de la densité (`cdfCurve`), ou escalier tiré des bâtons (`steps`) ; lecture du
  quantile (`readings`, hauteur `QuantileDrawing.marks[].level`). Écran : `.stat-cote-a-cote`
  (flex qui passe à la ligne) ; PDF : `cdfTypst`, `sideBySide`.
- Vérifié : 23 tests (`repartition.test.ts`), 4 tests de composant en navigateur
  (`StatChart-repartition.svelte.test.ts` : côte à côte à 1100 px, l'un sous l'autre à 360 px,
  12 paliers, points ouverts creux, lecture en pointillés), `test:verifs` ordi-chrome
  (`.uniforme`, `.exponentielle`, téléphone ; captures vues), PDF compilé par `compile-prod.mjs`
  (N avec quantile, T à deux « ? », U, B(10 ; 0,5) avec k = 8, G(0,2), χ²(4) ; pages vues).
- **Choix faits en codant, VALIDÉS par David le 2026-12-06** (« je valide ») :
  1. L1f en deux PR : L1f-a (les dessins, la lecture du quantile), L1f-b (le curseur, le bouton
     de l'Atelier pour afficher F).
  2. F se dessine avec `diagramme: oui` (comme la loi elle-même). Sans lui : U et E gardent leur
     seule ligne « F(x) = … », comme avant ; les autres lois refusent : « répartition : F se
     dessine à côté de la loi, avec diagramme: oui ».
  3. Loi discrète : l'escalier suit les bâtons dessinés (géométrique et Poisson coupées au même
     endroit ; pas de bâtons, comme B(100 ; 0,3) : pas d'escalier, sans refus). Une loi donnée
     par un tableau refuse `répartition:` (elle ne se dessine pas aujourd'hui).
  4. Quantile lu sur l'escalier : seulement pour `P(X ⩽ ?) = p` (le saut en k franchit p) ; les
     autres formes ne se lisent pas d'un seul trait. Lois à densité : toutes les formes.
  5. PDF : les deux dessins en taille `petite` côte à côte, quelle que soit `taille:` (deux
     grands ne tiennent pas dans une colonne).
  6. Atelier : `.uniforme` et `.exponentielle` écrivaient déjà `répartition: oui` ; elles
     montrent donc maintenant les deux dessins côte à côte. Les autres commandes, au bouton (L1f-b).

- **Revue traitée (2026-12-06)** : point 2, les bâtons (L1c, `quantileBars`) et la densité
  (`quantileOverlay`) ne marquent rien hors du cadre, sans mention, la réponse restant écrite →
  même règle pour F, fixée par un test (G(0,2), k = 14) ; filtre `series !== 1` testé (B(20 ; 0,1)
  approchée par P, vu rouge sans le filtre) ; écriture de a à gauche de a dans la moitié droite du
  cadre, écran et PDF (N(0 ; 1) à 0,999, testé en navigateur). Laissés : libellé de bâton illisible
  (aucune loi actuelle n'en produit), graduations serrées (lisibles dans le PDF), alignement
  bâtons / escalier (axes différents par nature).
- **Revue Sonnet (2026-12-06), aucun bloquant** :
  1. Typst : déjà compilé par `compile-prod.mjs` (pages vues) ; rien à faire, sinon un test qui compile.
  2. **Lecture perdue en silence** : G(0,2), `P(X ⩽ ?) = 0,95` → k = 14, hors du cadre de F (0 à 11) : aucune lecture, aucune mention (filtre `mark.x > frame.xMax` de `cdfChart`). Vérifier
     d'abord ce que font déjà les bâtons (L1c) dans ce cas, puis même règle pour F (mention ou rien).
  3. Escalier coupé (G(0,2)) : le dernier palier va de 10 à 11 = F(10), ce qui est JUSTE (saut
     suivant en 11) ; la mention « valeurs suivantes non représentées » est déjà dessous. Finding
     écarté, à dire dans la PR.
  - Mineurs : filtre `series !== 1` sans test ; libellé de bâton illisible par `Number()` → pas de F
    sans le dire ; 11 graduations serrées en taille `petite` (vu dans le PDF : lisible) ; étiquette
    de lecture près de `xMax` qui peut déborder ; bâtons et escalier non alignés horizontalement
    (axe par rang contre axe numérique).

## PR L1f-b — curseur et bouton « Répartition » (2026-12-06, #3735 mergée)

Worktree `ubumaths-wt-lois-post-bac-l1f-b`, branche `feat/lois-post-bac-l1f-b`. Phase 0 § 6f, validée.

- Conception : le curseur est calculé d'avance dans la scène (`CdfScene.cursor` : positions, hauteur
  F(x), texte « F(1,2) = P(Y ⩽ 1,2) ≈ 0,885 ») ; le composant réutilise les dessins existants
  (aire de la densité, lecture en pointillés de F, bâtons en couleur / gris).
- Q-F-1 : contexte `law-cursor` coupé dans les énoncés de question (QuestionCard, FlashCard) et les
  exercices de fiche de l'élève (ExerciseDisplay, ExerciseModal).
- Q-F-4 : une ligne rechargée n'a plus de dessin (vrai pour tous les dessins) : le choix vaut tant
  que la page est ouverte.
- Revue Sonnet (2026-12-06), aucun bloquant : curseur oublié dans `exercises/ExerciseDisplay`
  (page d'exercice de l'élève) → coupé ; `{#key}` autour de `LawCdfPair` (une autre loi : le
  curseur repart de la médiane) ; G(0,01), bâtons coupés avant 0,5 : départ au dernier bâton
  (testé). Laissé : l'aimantation aux entiers s'applique quel que soit le pas (sans effet faux).

## PR L1g — poignées de l'aire (2026-12-06, #3741 mergée)

Worktree `ubumaths-wt-lois-post-bac-l1g`, branche `feat/lois-post-bac-l1g`. Phase 0 § 6g, validée
(Q-G-1 (a) : le dessin seul change ; Q-G-2 (a) : bouton « Écrire »).

- Relevé qui a changé la phase 0 : l'historique de l'Atelier ne réécrit jamais une ligne passée
  (« glisser réécrit la ligne » du § 6a aurait demandé un mécanisme neuf), et `P(…)` tapé seul n'a
  pas de dessin : les poignées vivent sur la ligne de la loi.
- Conception : `LawScene.handles` posé par les commandes de loi seulement (`withHandles`) — aucun
  bloc de fiche n'en a, Q-L1-6 tenue par construction ; la probabilité recalculée avec la tête de la
  loi de SA ligne (`handleProbability`, même bloc que `lawEvent`) ; « Écrire » absent quand la
  variable a changé de loi depuis.
- Écarts à la phase 0, mesurés à l'écran : aimantation 0,4 % de la largeur (1,5 % avalait 1,96 vers 2) ; prise de la poignée en pixels d'écran (le dessin réduit du téléphone la rendait trop petite) ;
  état gardé par ligne (montrer F remettait les poignées au départ) ; le glisser sélectionnait le
  texte des graduations (`user-select: none`). Les « pointillés de F aux bornes » du § 6g
  n'existent pas (F ne lit que le quantile) : rien à faire suivre.
- Revue Sonnet (2026-12-07), aucun bloquant : nombre écrit avec un point (`P(Y ⩽ 1.5)`) sans
  poignée → accepté ; étiquette de bâton « 1 000 » mal lue au dessin → `barValue` partagé ;
  Début / Fin d'une valeur absolue → vers le centre ou vers le bord selon la poignée ; réglette du
  lecteur d'écran remise sur la valeur du dessin après un refus. Laissés : `String(1e-7)` (pas
  minuscule, exotique), glisser au-delà des bâtons sans effet (Début / Fin au clavier).

- Prévenir David qu'il est temps de refaire les mesures de
  [etude-moteur-rust-wasm.md](etude-moteur-rust-wasm.md) (§ 6 : quantiles, queues, n > 1000, loi
  d'une somme, aire à bornes glissantes, simulation du TCL, tests sur 10 000 valeurs), machine au
  repos (décision de David, 2026-12-06, § 10 du rapport).

À savoir (même rapport, § 3.3 et § 4.3, aucun chantier ouvert) : `simulateLawSamples` d'une loi
normale 1 000 × 1 000 = 126 ms, dont 69 % dans `normalQuantile` ; si le lot 3 anime cette simulation
en continu, accélérer d'abord le quantile (l'inversion reste). Lentes aussi aux bornes :
`binomialDistribution` n = 1000 avec p à 15 chiffres (BigInt), `bivariateFit` exact sur 10 000 points.

## PR L1h — paramètres de la loi au curseur (2026-12-07, #3748 mergée)

Worktree `ubumaths-wt-lois-post-bac-l1h`, branche `feat/lois-post-bac-l1h`. Phase 0 § 6h, validée
(« je suis tes recos » : Q-H-1 (a) le dessin seul suit ; Q-H-2 (a) la loi retenue est celle du
moment ; Q-H-3 (a) une approximation ne suit pas).

- Relevé qui a changé la phase 0 : aucune ligne de l'historique ne suivait un curseur ; une loi n'a
  pas de carte (le refus s'écrit sous la ligne, à la place du dessin).
- Conception : `followLaw` (conduite) refait la ligne par `runInput`, `rememberLaw` retenu au lieu
  d'écrire ; `LawFollower` (un calcul par `revision`, cadre élargi pendant `Atelier.sliding`, loi
  lourde > 50 ms au relâchement) ; le cadre passe par `LawData.frame` et `LawScene.block`
  (`lawChartFor`) ; poignées et curseur de F gardés par `LawScene.lineKey` ; la loi retenue refaite
  avant chaque saisie par le pupitre (`#lawLines`).
- Vu à l'écran : le signe moins de « Avec m = −5 » (trait d'union au départ, corrigé) ; cadre
  élargi pendant le glissé, resserré au relâchement ; refus en rouge à la place du dessin.
- **Revue Sonnet (2026-12-07), à corriger avant la PR** :
  1. **Bug** : `.normale Y m s` puis `.normale Y 5 2` (même tête) : `#noteLawLines` (`desk.svelte.ts`)
     compare les têtes, croit que rien n'a changé et garde la ligne suivie ; `m` glissé à 3, `P(Y ⩽ 5)`
     donne 0,841 au lieu de 0,500. Détecter la POSE par une commande de loi, pas un changement de
     tête ; test avec les mêmes nombres.
  2. **Performance** : `currentLawOf` (appelé par `canWrite`, un `$derived` de `LawHandlesControls`)
     refait `followLaw` à chaque cran, sans cache ni garde « loi lourde » : le passer par un cache de
     clé `revision|sliding` (dans `LawFollower` ou le pupitre).
  3. `LawFollower.keep` jamais appelé ; `#lawLines` et `#follower` survivent à « Repartir de zéro »
     et au chargement : les vider dans `clear()` / `loaded()`.
  4. Mineur : `lineStates` (`law-handle-state.svelte.ts`) et `lineCursors` (`LawCdfPair`) jamais
     purgées (clés par montage de `CalculView`) — purge au démontage, ou accepter.
  5. Mineur, à confirmer : une valeur qui bouge par un point de figure glissé ne passe pas par
     `sliding` (cadre qui saute) — vérifier qu'une valeur de loi peut dépendre d'un point.
  6. Mineur : `<p class="suivi" aria-live>` inséré avec son contenu, mal annoncé : le garder monté
     (vide quand rien à dire).
- **Décisions après la revue (David, 2026-12-07, « je valide » mes trois recos)** :
  - **Curseur d'office** : une ligne de loi qui cite des valeurs, tapée, affiche le curseur de
    chacune (`setSliderShown(name, true)`, comme cocher « Curseur » au menu ; retenu avec
    l'atelier, masquable par le même menu ; dans la même étape que la ligne).
  - **Finding 4** : vider `lineStates` et `lineCursors` des clés de la vue au démontage de `CalculView`.
  - **Finding 5** : un point de figure en plein glissé compte comme un curseur en plein glissé
    (`Atelier.sliding` vrai aussi pendant `dragPoint`, réactif) : cadre qui tient, loi lourde au
    relâchement.
- **Corrections après la revue (2026-12-07)** :
  - F1 : `Atelier.lawPosings()` compte les poses de loi ; `#noteLawLines` compare les poses, plus
    les têtes. Test « même tête » vérifié ROUGE sans le correctif (0,841 au lieu de 0,500).
  - F2 : `currentLawOf` en cache (`#currentLaws`, clé `revision|sliding|ligne`, loi lourde gardée
    pendant le glissé).
  - F3 : `clear()` et `loaded()` oublient les lois suivies (`#forgetFollowedLaws`, `keep` appelé).
  - F4 : `forgetLineStates` / `forgetLineCursors` au démontage de `CalculView` (préfixe `uid`).
  - F5 : `#draggedPoint` réactif ; `sliding` vrai pendant `dragPoint`.
  - F6 : `<p class="suivi" aria-live>` toujours monté pour une loi (classe `vide` sans marge).
  - Curseur d'office : `#showCitedSliders` dans l'étape de la ligne (Annuler le retire) ;
    `test:verifs` mis à jour (plus de clic au menu), capture `curseur-d-office.png` vue.

## PR L2a — calcul des tests et des intervalles (2026-12-07, #3752 mergée)

- Modules : `sample.ts` (n, x̄, s en deux passes corrigées, différences appariées), `hypothesis-tests.ts` (huit tests, `pValueOf`, `criticalValue`, p-valeur exacte binomiale), `confidence.ts` (intervalles). Rien n'est encore branché à l'Atelier.
- Références : `scripts/lois/valeurs-tests.py` → `tests/fixtures/lois/tests-reference.json` (mpmath à 50 chiffres, SciPy en contre-vérification : écart ⩽ 1,6 × 10⁻¹² sur nos cas). Piège : la référence doit partir des **flottants** que reçoit le code (`mp.mpf(x)`), pas de leur écriture décimale (`mp.mpf(str(x))`) : sinon s de 10⁹ + 0,1… diffère de 2,5 × 10⁻⁸.
- Revue (Opus) : aucun bloquant. Corrigés : ν de Welch en NaN pour s ≲ 10⁻⁸¹ ou ≳ 10¹⁵⁵ (réécrit sur des rapports) ; résumé non fini ou s < 0 qui passait, ou rendait « s = 0 » ; `pValueOf` acceptait le khi-deux à gauche ; le script n'échouait pas sur un désaccord avec SciPy (arrêt au-delà de 10⁻⁸) ; références de la p-valeur exacte jusqu'à n = 10⁶ ajoutées. **Tranché (David, 2026-12-07, « je te suis »)** : la p-valeur exacte bilatérale garde la structure qui ressemble à celle de SciPy (tolérance 10⁻⁷, dichotomie du côté opposé) : définition de manuel écrite sans lire leur code, et mêmes p-valeurs que R et SciPy ; pas de « double de la plus petite queue », qui s'en écarte pour p₀ ≠ 0,5.
- Convention : paramètre impossible → `RangeError` (l'appelant l'aura refusé à l'élève, L2b) ; données qui rendent la statistique indéfinie → `Outcome` en échec, message en français.

## PR L2b — `.test` pour les proportions et la moyenne z, s dans `.stats` (2026-12-07)

- `src/lib/atelier/test-command.ts` : lit le seuil (n'importe où, `au seuil 5 %`, `0,05`, `au risque`), H₁ (`≠ > <`, `!=`, `<>`, `mu`, `p₁`, `p_1` ; `⩾` refusé), les données (`58 sur 100`, liste, résumé `moyenne … ; n … ; σ = …`) ; écrit la réponse bâtie pareil (D8). Servie par `SIMULATIONS` (conduite), hors `SCREEN_COMMANDS` : même texte dans `pnpm math`.
- Arrondis : statistique 2 décimales (`formatApproxValue`), grandeurs 3 chiffres significatifs (au moins 2 décimales), p-valeur 3 décimales (2 chiffres significatifs sous 0,01, `< 10⁻³⁰⁰` si nulle, `≈ 1` au-dessus de 0,9995), valeurs critiques 3 décimales.
- Q-L2-3 : p-valeur exacte écrite seulement quand une condition manque (avec l'avertissement en tête).
- Student, deux moyennes, khi-deux : refus « pas encore dans l'Atelier » (L2c, L2e les remplaceront).
- `.stats` : « Écart type σ ≈ … (division par n) » puis « Écart type d'échantillon s ≈ … (division par n − 1) » ; golden `statistics-commands.golden.json` recapturé (changement voulu).
- Revue (Sonnet) : corrigés — `RangeError` non attrapée (σ minuscule → statistique infinie : refus, `try/catch` dans `testCommand`) ; nombres bornés (|x| ⩽ 10¹², 10⁹ tirages) ; décision z contredite par l'exacte → ligne « Avec la p-valeur exacte, … on (ne) rejetterait (pas) H₀ » quand les conditions manquent ; « p ≈ 0,05 < 0,05 » → assez de chiffres pour que la comparaison écrite soit vraie (`comparedPValueText`) ; deux seuils ou deux σ refusés.

## PR L2c — Student dans `.test` (2026-12-07)

- `test-command.ts` : Student à un échantillon (liste ; résumé `moyenne ; s ; n`, s et σ ensemble refusés, σ écrit → test z), deux échantillons (Welch par défaut, « ν ≈ 14,6 (Welch) » à une décimale ; `variances égales` → T(n₁ + n₂ − 2), écart type commun écrit), apparié (`apparié`, d = L − M arrondies aux décimales des valeurs, 20 au plus écrites, `droppedNote`). Loi de la ligne « sous H₀ », lettres z/Z ou t/T et région de rejet suivent la loi. Refus `STUDENT_LATER` / `TWO_MEANS_LATER` retirés.
- Références des tests : `tests/fixtures/lois/tests-reference.json` (mpmath, L2a), mêmes jeux de données.
- Revue (Sonnet) : aucun bloquant. Corrigés : s minuscule affiché « s = 0 » et t écrit « 2,7e+22 » → écriture scientifique (`scientificNumberText`, `probability-text.ts`) ; `appariées`, `variance égale` acceptés. Laissés : ν de Welch exactement entier écrit T(ν) sans « (Welch) » (le titre le dit) ; seuil minuscule affiché « 0 % » et n de résumé jusqu'à 10¹² (préexistants).

## PR L2d — le dessin d'un test (2026-12-08)

- `ubumark/utils/test-scene.ts` (`buildTestScene`) : une scène `densite` avec `test` (`TestOverlay`, `stat-chart-scene.ts`) : loi sous H₀, valeur observée (trait plein, couleur d'accent), aire de la p-valeur (accent, 35 %), avec un seuil la région de rejet hachurée légèrement (couleur du texte) et ses bornes en pointillé ; légende sous le dessin (« p-valeur ≈ … », « Région de rejet au seuil … »).
- Cadre : celui de la loi au lot 1, étiré jusqu'à 1,5 fois pour montrer la valeur observée ou une borne ; au-delà, rien n'étire et la valeur s'écrit au bord avec une flèche (« t = 40 → »). χ²(ν), ν < 2 : courbe coupée en haut comme au lot 1 (pour L2e).
- `test-command.ts` : `answerOf` rend le texte (inchangé) et le dessin ; seul l'Atelier le montre (`pnpm math` : texte seul, vérifié). « Ouvrir la loi » (`CalculView`, `desk.write`) écrit `.student T 29 P(|T| ⩾ 2,2)` ; ν de Welch à deux décimales ; statistique en écriture scientifique : la loi seule.
- Vérifié : 12 tests de la scène (aire dessinée = p-valeur par la formule du lacet), 6 de `.test`, `test:verifs` (`lois-post-bac.spec.ts`, « le dessin d'un test »), captures regardées : ordinateur, téléphone 390 px, t = 40, « Ouvrir la loi » avec ses poignées.
- Revue (Sonnet) : aucun bloquant. Corrigés : hachure du motif décalée (trait coupé au bord de la tuile), description « p-valeur …, hors du dessin » quand l'aire est hors du cadre. Laissés : ν à une décimale pour le lecteur d'écran, deux dans « Ouvrir la loi » (voulu) ; `shown.slice(2)` comme dans `answerText`.
- **Q-L2d-1 — tranchée (David, 2026-12-08, « je valide » ma reco (b))** : bâtons de B(n ; p₀) en L2d-bis. Question d'origine : une proportion aux conditions non remplies, où la p-valeur exacte décide seule (#3755), n'a **pas de dessin** : celui de z montrerait la p-valeur dite peu fiable. (a) pas de dessin (fait) ; (b) les bâtons de B(n ; p₀) avec ceux de la p-valeur exacte en couleur (plus tard).

## PR L2d-bis — les bâtons du test exact d'une proportion (2026-12-08)

Worktree `ubumaths-wt-lois-post-bac-l2d-bis`, branche `feat/lois-l2d-bis` (Q-L2d-1 (b)).

- Vérifié d'abord : le dessin binomial du lot 1 colorie n'importe quels bâtons (`SceneBar.highlighted` par bâton) : deux morceaux non symétriques sans rien ajouter.
- `hypothesis-tests.ts` : `exactBinomialRegion` (X ⩽ `below` ou X ⩾ `above`) extrait de `exactBinomialPValue`, qui en fait la somme ; mêmes p-valeurs (références mpmath de L2a vertes), somme des P(X = j) de la région vérifiée sur 15 cas.
- `test-scene.ts` : `buildExactBinomialTestScene`, scène `barres` (`probabilityBars`, exporté) avec `test` (`BarTestOverlay`) : bâtons de la région en couleur, les autres gris (comme `intervalle:`), flèche « k = 3 », légende « p-valeur exacte ≈ 0,445 : P(X ⩽ 0) + P(X ⩾ 3) ». Fenêtre comme L1d-bis : E ± 4σ, étendue jusqu'à k si ⩽ 60 bâtons ; côtés coupés et k hors du dessin dits dans la mention. Pas de région de rejet (la p-valeur exacte décide).
- « Ouvrir la loi » : `.binomiale X 20 0,1 P(X ⩾ 3) ; P(X ⩽ 0)`, **le morceau de la valeur observée d'abord** : la loi ouverte ne colorie que le premier événement (limite du lot 1), sa poignée part ainsi de k. Trouvé en regardant la capture (ordre inverse : X = 0 seul colorié).
- Revue (Sonnet) : aucun bloquant. Corrigés : commentaires de `highlighted` / `mark` (servent aussi au test exact). Laissé : `barsSpec` écrite à la main (aucune spec par défaut exportée, comme `simulation-scene.ts`).
- Vérifié : tests (région, scène, `.test`), `test:verifs` ordi-chrome (« le test exact d'une proportion »), captures regardées : ordinateur, téléphone 390 px, « Ouvrir la loi ».

## PR L2e — le khi-deux dans `.test` (2026-12-08)

Worktree `ubumaths-wt-lois-post-bac-l2e`, branche `feat/lois-post-bac-l2e` (phase 0 § 1 et § 4, Q-L2-4).

- `atelier/chi-squared-test.ts` : `.test adéquation ; O ; 1/4 ; 1/2 ; 1/4` (effectifs observés, probabilités en fraction, décimal ou `25 %`, somme 1 à 10⁻⁹), `.test adéquation ; L ; X` (valeurs de L rangées dans la loi retenue de X, lue par `parseStatChartContent('loi', lawOf(X))` : tableau, uniforme, binomiale, géométrique, Poisson ; dernière classe « k et plus » pour une loi qui continue ; loi à densité et somme refusées), `.test indépendance ; L ; M` (`crossCounts`, extrait de `cross.ts`). Le premier `;` oublié (`adéquation O ; …`) se lit pareil.
- Réponse D8 sans côté dans le titre (le khi-deux est à droite) ; lettres χ² / K ; « Plus grande contribution : … » dans le texte (même texte dans `pnpm math`, sans tableau).
- Tableau observé / attendu / contributions : `TestOverlay.chiTable`, rendu par `components/atelier/ChiSquaredTable.svelte` avant le dessin ; deux chiffres après la virgule **sans zéros ajoutés** (`25`, `0,08`, comme partout ailleurs) ; astérisque (lu « inférieur à 5 ») ; plus grande contribution en gras.
- « Tester l'indépendance » sous `.croiser` : `CrossTableScene.independenceLine`, `desk.write`.
- Vérifié : 21 tests (`test-khi-deux.test.ts`, références mpmath de L2a), `test:verifs` ordi-chrome (13 du chantier), captures regardées : indépendance 2 × 2, adéquation au seuil 5 %, téléphone 390 px. Titre du tableau 2 × 2 coupé en deux : `nowrap`.
- Revue (Sonnet) : aucun bloquant. Corrigés : uniforme bornée à 100 classes avant de lister ses valeurs ; classe de probabilité nulle non observée retirée **et dite** ; indépendance avec une seule liste de nombres : plus de piste « deux moyennes » ; plus grande contribution annoncée au lecteur d'écran. Laissés : `RangeError` → message « hors de portée » (comme L2b) ; bouton « Tester l'indépendance » même pour une liste d'une modalité (le refus le dit). Vérifié : le bloc `.loi` refuse une somme ≠ 1, la loi n'est pas retenue.

## PR L2f — le diagramme en mosaïque (2026-12-08)

Worktree `ubumaths-wt-lois-post-bac-l2f`, branche `feat/lois-post-bac-l2f` (phase 0 § 5, Q-L2-7 (a)).

- `ubumark/utils/mosaic-scene.ts` : `buildMosaicScene` rend une scène `barres` à couches (outil 114) à 100 % et **à largeurs inégales** (une colonne par modalité de M, largeur ∝ effectif ; l'axe va toujours de 0 au nombre de colonnes, `sx` inchangé) : aucun type neuf dans l'union, `StatChart` la dessine tel quel. Couche k : teinte k mod 5, motif k mod 4 (vingt paires distinctes, la borne de `.croiser`). Fréquence écrite dans un morceau s'il tient (décidé sur un cadre de 300 px : la scène n'a pas de spec, `fitBarScene` la réduit sans la refaire). Phrase de lecture et modalités sans individu sous le dessin (`MosaicChart.svelte`) ; tableau sans individu : pas de mosaïque.
- `CrossTableScene.mosaic` : bouton « Mosaïque » (`aria-pressed`, replié au départ, non persisté, comme « Répartition ») ; `TestOverlay.mosaic` : d'office sous le dessin de χ²(ν) d'une indépendance, jamais sous une adéquation.
- `stat-chart-fit.ts` : la marge gauche d'un nom incliné part du milieu **réel** de la première colonne (`firstCenter`, ≤ 1/2), sans effet sur les bandes égales.
- Vérifié : 12 tests (`mosaique.test.ts`, dont le nom incliné d'une première colonne étroite, vu rouge sans le correctif), 4 dans `test-khi-deux.test.ts` ; `test:verifs` ordi-chrome (14 du chantier), captures regardées : `.croiser` + Mosaïque, test d'indépendance, téléphone 390 px.
- Revue (Sonnet) : aucun bloquant. Corrigés : marge d'un nom incliné (ci-dessus), décisions prises pour 400 px seulement, tableau vide. Laissés : pourcentages arrondis dont la somme peut faire 99 ou 101 dans la description ; écarts entre colonnes proportionnels au nombre de colonnes.

## PR L2g — `.confiance` (2026-12-08)

Worktree `ubumaths-wt-lois-post-bac-l2g`, branche `feat/lois-post-bac-l2g` (phase 0 § 2, Q-L2-5 (a)).

- `atelier/confidence-command.ts` : `.confiance p ; 58 sur 100`, `.confiance μ ; L` (Student, t écrit avec T(n − 1)), `… ; σ = 1,2` (z), résumé `moyenne ; s ; n`. Données lues par les helpers de `test-command.ts`, exportés (`meanData` et `numericList` prennent la formulation des refus en paramètre, `.test` inchangé). Niveau : n'importe quelle partie, `95 %`, `niveau 99 %`, `0,9` ; un nombre seul n'est un niveau qu'entre 0 et 1. Texte seul (servi aussi par `pnpm math`) ; les cent intervalles dessinés : L2h.
- **Choix pris sans question (à signaler à David)** : bornes arrondies **vers l'extérieur** à deux chiffres significatifs de la marge, zéros gardés (`[12,10 ; 12,42]`) ; `0 sur 50` et `50 sur 50` **refusés** (la formule rend un point), cas que la phase 0 ne prévoyait pas.
- Revue (Sonnet) : aucun bloquant, `.test` inchangé. Corrigés : niveau qui s'écrirait 0 % ou 100 % refusé ; moyenne trop grande devant la marge (10¹² ± 0,4 rendait un point) refusée ; `MEAN_USAGE` dit comment écrire le niveau ; décimales bornées à 20. Laissés (voulus) : un nombre seul de ]0 ; 1[ est toujours un niveau (`.confiance μ ; 0,5 ; L` = 50 %, dit dans le titre) ; 0 et 1 sans décimales seulement pour une borne ramenée.
- Vérifié : 23 tests (`intervalle-confiance.test.ts`), suites atelier / conduite / math-terminal vertes, `test:verifs` ordi-chrome (`.confiance`), captures regardées (ordinateur, téléphone 390 px).

## PR L2h — cent intervalles (2026-12-08)

Worktree `ubumaths-wt-lois-post-bac-l2h`, branche `feat/lois-post-bac-l2h` (phase 0 § 6).

- `statistics/confidence-simulation.ts` : `drawProportionIntervals` (n épreuves de Bernoulli par intervalle, un tirage du hasard chacune) et `drawMeanIntervals` (Student) ; valeur critique calculée une fois ; « contient » avec une tolérance de 10⁻¹² relative.
- `atelier/law-draw.ts` : la loi retenue de X tirée par inversion (tableau ; binomiale et Poisson par cumul sur E ± 12σ, dichotomie ; géométrique, uniforme, uniforme à densité, exponentielle, normale par formule). Student, khi-deux, somme : refusés.
- `.confiance` : la vraie valeur à la place des données passe en mode tirages. `p = 0,3` (ou `30 %`) ; `X` (une majuscule autre que P). `n 50` / `n = 50` obligatoire, `100 fois` facultatif (100), niveau comme L2g. Graine dans l'en-tête, comme `.échantillons`.
- **Choix pris sans question (à signaler à David)** : conditions de la proportion lues sur la VRAIE valeur (n ⩾ 30, n p ⩾ 5, n(1 − p) ⩾ 5), refus si l'une manque ; moyenne : n ⩾ 30 exigé sauf pour une loi normale ; n ⩽ 1000 ; « Retirer » écrit une NOUVELLE ligne (l'historique ne réécrit jamais une ligne passée, Q-G-1) ; `.confiance p ; n 50` et `.confiance μ = 3 ; …` refusés avec l'écriture attendue.
- Dessin : scène `intervalles` (union `StatChartScene`), `ConfidenceIntervalsChart.svelte` (pas `StatChart`). Ratés rouges, plus épais, dessinés par-dessus (≥ 1,5 px : à 1000 traits, ils disparaissaient — vu sur la capture) ; tracé à la largeur de la console, échelle 1 (au téléphone, le dessin de 600 px réduit rendait les graduations illisibles — vu sur la capture), étiquettes espacées de 44 px. Typst : la phrase seule.
- Revue (Sonnet) : aucun bloquant ; coûts mesurés au pire (1000 × n 1000, B(10⁶ ; 0,001), P(10⁶) : < 60 ms). Corrigés : nombres longs d'une loi calculée lus (`parseComputed` en repli) ; refus d'une somme de lois qui la nomme. Laissé : lecture de `readDrawSettings` un peu lourde.
- Vérifié : 31 tests (`cent-intervalles.test.ts`), suites atelier / conduite / statistiques / stat-chart vertes, `test:verifs` ordi-chrome (« cent intervalles »), captures regardées : 100 intervalles, 1000, téléphone 390 px.

## PR L3a — indicateurs de D8 dans `.stats` et `.ajustement` (2026-12-08)

Worktree `ubumaths-wt-lois-post-bac-l3a`, branche `feat/lois-post-bac-l3a` (phase 0 du lot 3 § 1, § 2, Q-L3-2, Q-L3-3).

- `statistics/more-indicators.ts` : `modeOf`, `halvesQuartiles` (rangs comptés sur les lignes fusionnées, jamais de série dépliée), `variationCoefficient` (null si moyenne ⩽ 0). `bivariate.ts` : `covariance` (division par n).
- `.stats` (`withMoreIndicators`, `web-repl-engine.ts`) : mode après la médiane, deux moitiés après Q3 si elles diffèrent, coefficient de variation en dernier ; `.ajustement` : covariance après r (sans changement de variable). Golden de `.stats` / `.linreg` recapturé (changement voulu, seules les lignes neuves diffèrent).
- Séparateurs « ; » dans les listes du mode et des deux moitiés : la virgule est décimale (« 9, 12 et 15 » se lisait mal). « % » orphelin sur téléphone (vu sur la capture) : ligne réécrite « Coefficient de variation ≈ 26,67 % (σ / moyenne) », espace insécable avant %.
- Doc : `docs/systeme/statistiques.md` mise à jour (texte de `.stats` et `.ajustement`) ; `atelier.md` et `mathast/README.md` ne décrivent pas ces lignes.
- Revue (Sonnet) : un finding corrigé — moyenne nulle à l'arrondi flottant près (`.stats 0,1 ; 0,2 ; −0,3` : « Moyenne = 0 » et un coefficient de 10¹⁸ %) : `variationCoefficient` compare la moyenne à la plus grande valeur absolue (10⁻⁹ près). Laissé : « Modes : 1 ; 2 et 3 (effectif 1 chacune) » pour des effectifs tous à 1 (cohérent).
- Vérifié : 15 tests (`indicateurs-l3a.test.ts`), 12 (`web-repl-engine-indicateurs.test.ts`), suites mathAST/cli, atelier, conduite, math-terminal, statistiques vertes ; `test:verifs` ordi-chrome (« mode, deux moitiés… »), captures regardées : ordinateur, téléphone 390 px, `.ajustement`.

## PR L3b — `.classes` et histogramme réglable (2026-12-08)

Worktree `ubumaths-wt-lois-post-bac-l3b`, branche `feat/lois-post-bac-l3b` (phase 0 du lot 3 § 3, Q-L3-1 (a)).

- `statistics/grouping.ts` : `groupIntoClasses` (pas + début, ou bornes ; valeur sur une borne → classe qui commence là ; dernière classe fermée si le maximum tombe sur sa borne ; refus au-delà de 50 classes), `defaultClassWidth` (plus petite largeur 1, 2 ou 5 × 10ᵏ qui donne au plus 12 classes).
- `atelier/classes-command.ts` : `.classes L pas 5`, `pas 5 de 0`, `: 0 ; 5 ; 10 ; 20`, et `.classes L` seule (les classes de départ de la carte : ajout hors phase 0, gardé par David le 2026-12-08). Tableau classe / effectif / fréquence (densité si les largeurs diffèrent), même texte dans `pnpm math` ; histogramme par le parseur du bloc. Le bloc s'arrête à 20 classes : au-delà, des classes de même largeur gardent leur dessin (données substituées), étiquettes de bornes espacées (`boundTicks`, 11 au plus) ; classes inégales au-delà de 20 : le tableau et « Histogramme impossible : … ».
- Carte : action « Histogramme » (liste de nombres seulement), genre `histogramme` de `toggleChart`, caché si la liste devient qualitative. `components/atelier/ListHistogram.svelte` : curseurs largeur / début en unités entières (unité = largeur de départ ÷ 10 si elle s'écrit 1 × 10ᵏ, sinon 10ᵏ), début entre « minimum − largeur + 1 unité » et le minimum ; rien dans l'historique ni dans « Annuler » ; « Écrire » joue `.classes L pas 2 de 150` dans la console (`desk.write`, comme la vue Géométrie).
- Revue (Sonnet) : un finding corrigé — étendue infinie (`-1e308 ; 1e308`) : `defaultClassWidth` bouclait sans fin (onglet figé) ; garde dans `defaultClassWidth` et refus dans `groupableValues`, deux tests. Laissés (mineurs) : bornes en notation `1e-7` ou au-delà de 4 décimales → « Histogramme impossible » (tableau juste) ; minimum à 10⁻⁹ sous un multiple de l'unité ; message « Écrit dans la console. » qui reste si la liste change ; dernière classe fermée `[a ; b]` dans le texte mais `[a ; b[` sous l'axe (comme le bloc).
- **Plafond des actions d'une carte de liste : 13 → 14** (tests `partner-actions`, `comparer`), conséquence de l'action « Histogramme » validée en Q-L3-1 (a). Accepté par David le 2026-12-08.
- Doc : `statistiques.md`, `atelier-syntaxe.md`, `atelier.md`, `conduite.md`.
- Vérifié : 20 tests (`grouping.test.ts`), 23 (`classes-commande.test.ts`), 2 de composant (`DataView.svelte.test.ts`) ; suites atelier, conduite, mathAST/cli, statistiques, ubumark, nœuds markdown vertes ; `pnpm math` joué à la main ; `test:verifs` ordi-chrome (« .classes et l'histogramme réglable »), captures regardées : `.classes` pas 5, bornes inégales (carreaux), 37 classes (étiquettes espacées), carte avant / après curseur, téléphone 390 px.

## PR L3c — diagramme en points (2026-12-08)

Worktree `ubumaths-wt-lois-post-bac-l3c`, branche `feat/lois-post-bac-l3c` (phase 0 du lot 3 § 4, Q-L3-4 (a)).

- `atelier/dot-plot.ts` : `dotPlotOf(name, values)` (colonnes aux valeurs EXACTES, axe à pas rond 1, 2 ou 5 × 10ᵏ visant 8 intervalles, une graduation de chaque côté d'une valeur unique ; moyenne et médiane du programme par `describeList`) et `listDotPlot(atelier, name)` (liste de mots, liste en erreur, objet absent). Refus au-delà de 100 individus ou 40 valeurs distinctes (`DOT_PLOT_LIMITS`), « Prends l'histogramme. », `histogram: true`.
- Carte : action « Diagramme en points » après « Histogramme » (liste de nombres seulement), genre `points` de `toggleChart`, caché si la liste devient qualitative ; « Retirer le diagramme en points » ; annonce « Diagramme en points de L affiché dans l'onglet Données. ».
- `components/atelier/ListDotPlot.svelte` : SVG propre (aucun bloc de document), largeur = celle de la vue (300 à 640 px, un pixel par unité : le texte garde sa taille sur téléphone) ; diamètre des points borné par la plus haute pile (240 px) et l'écart entre colonnes voisines (3 à 16 px) ; triangles ▲ moyenne / △ médiane sous l'axe, nommés dans une légende fixe (deux repères proches restent lisibles) ; `aria-label` qui dit effectif, étendue, moyenne, médiane. Refus : le message et « Voir l'histogramme » (bascule vers l'histogramme réglable).
- Revue (Sonnet) : corrigés — moyenne décimale exacte écrite « ≈ » (12,12 venait de 12.120000000000001 : comparaison avec tolérance, test) ; colonnes qui se recouvriraient même au plus petit point (1 ; 1,001 ; 100) : **refus neuf, hors phase 0**, « Des valeurs trop proches… Prends l'histogramme. » ; « −0 » écrit pour une moyenne de −0,001 ; valeurs à plus de 12 chiffres : l'axe se réduisait à un point (division par zéro), refus ; message de refus en `role="status"`. Laissés (mineurs) : étendue de l'`aria-label` arrondie au centième sans « ≈ », « de 5 à 5 » pour un seul individu.
- **Plafond des actions d'une carte de liste : 14 → 15** (tests `partner-actions`, `comparer`), conséquence de l'action validée en phase 0 § 4 ; accepté par David le 2026-12-08, comme le refus « valeurs trop proches ».
- Doc : `statistiques.md`, `atelier.md`.
- Vérifié : 18 tests (`diagramme-points.test.ts`, dont 3 vus rouges avant l'action), 3 de composant (`DataView.svelte.test.ts`) ; suite `src/lib/atelier` (9609) et `DataView` (81) vertes ; `test:verifs` ordi-chrome (« le diagramme en points de la carte »), captures regardées : 16 notes, décimales proches (12,1 / 12,15), téléphone 390 px, 120 individus refusés puis histogramme.

## PR L3d — boîtes côte à côte sous `.comparer` (2026-12-08, #3780 mergée)

Worktree `ubumaths-wt-lois-post-bac-l3d`, branche `feat/lois-post-bac-l3d` (phase 0 du lot 3 § 5).

- `atelier/compare.ts` : `.comparer` accepte **de 2 à 5 listes** (`COMPARE_MAX_LISTS`), « Comparaison de A (7 valeurs), B (8 valeurs) et C (5 valeurs) » ; refus « Compare au plus 5 listes à la fois : .comparer A B C D E. », « Compare des listes différentes : .comparer L M. », usage « .comparer L M (de 2 à 5 listes) ». Toujours aucune phrase de conclusion (Q112).
- Les boîtes : spec ` ```boite-a-moustaches ` écrite à la main (le parseur du bloc s'arrête à 4 boîtes), valeurs min, Q1, médiane, Q3, max de `describe.ts` (quartiles du programme), puis `buildBoxPlotScene` ; posées dans `ComparisonScene.boxes` (absentes pour un bloc à deux séries). `StatChart.svelte` dessine `BoxPlotChart` sous le tableau ; cases du tableau sans retour à la ligne (« ≈ 4,77 » se coupait sur téléphone avec 5 colonnes).
- L'action « Comparer avec M » de la carte reste à deux listes.
- Revue (Sonnet), aucun bloquant ; corrigés : boîtes redessinées à la largeur de l'écran (`boxPlotSceneOf` dans `boxplot-scene.ts`, partagé par `compare.ts` et le `rebuild` de `StatChart.svelte`) ; refus « Compare au plus 5 listes à la fois (ici 6). » au lieu d'une commande tronquée.
- Doc : `atelier.md`, `atelier-syntaxe.md`.
- Vérifié : `comparer.test.ts` (20, dont 8 vus rouges avant le code) ; `test:verifs` ordi-chrome (« .comparer : le tableau, puis les boîtes sur un même axe »), captures regardées : 2 listes, 5 listes (dont une à valeur unique, boîte réduite à un trait), téléphone 390 px.

## PR L3e — nuage aux points qu'on déplace (2026-12-08, #3781 mergée)

Worktree `ubumaths-wt-lois-post-bac-l3e`, branche `feat/lois-post-bac-l3e` (phase 0 du lot 3 § 6 sans les carrés des écarts, Q-L3-5 (a)).

- Moteur : `.ajustement` sans changement de variable rend `cloud` (valeurs lues, prévisions) ; la conduite (`line.ts`, `cloudChart`) pose le dessin sous la ligne à l'écran seulement (`pnpm math` : texte seul), jusqu'à 50 points ; axes nommés comme les listes de `.ajustement L : M`, x et y sinon. Avec un changement de variable : pas de dessin (choix de la PR, la phase 0 ne le dit pas : le nuage transformé et la courbe ne se glissent pas simplement).
- `atelier/scatter-drag.ts` : dessin de départ par le parseur du bloc ` ```nuage ` (`ScatterScene.drag`, posé par l'Atelier seul) ; aimantation = précision des données, jamais plus fine qu'un dixième de graduation arrondi à une puissance de dix (notes entières → entiers) ; point gardé dans le cadre, cadre fixe pendant le glisser, droite coupée au cadre ; droite, G, r en fractions exactes (`bivariateFit`), textes du bloc ; abscisses toutes égales → « Les abscisses sont toutes égales : pas de droite des moindres carrés. », ni droite ni G, les points restent. « Écrire » : `.ajustement` avec les valeurs du dessin (virgule décimale) et les prévisions de la ligne (`en x = 6`).
- Écran : `components/atelier/ScatterDragView.svelte` (+ `scatter-drag-state.svelte.ts`, un état par dessin), prop `points` de `StatChart.svelte` (prise à 22 px d'écran, halo d'accent au focus ou sous le doigt) ; clavier : un bouton invisible par point (« Point 3 : (3 ; 5). Flèches pour le déplacer. »), flèches d'un cran, Maj + flèche de dix ; « Fais glisser un point : la droite, G et r suivent. », puis les trois lignes en `aria-live`, « Revenir » et « Écrire ».
- Mesuré : au doigt (événements tactiles CDP, 390 px), la page défilait pendant le glisser d'un point (379 → 267 px) — `touch-action: none` sur le cercle SVG n'est pas lu par Chrome ; `touchstart` non passif sur le point seulement (`holdPointsStill`) : 379 → 379 sur un point, 379 → 225 à côté (la page défile toujours ailleurs).
- Vérifié : `nuage-glisse.test.ts` (20, dont 15 vus rouges sans le branchement moteur + conduite) ; suites atelier, conduite, mathAST/cli, ubumark, statistiques (20 707) ; composants `markdown/nodes` et `atelier` (1 rouge de charge, `morceaux-tabuler-carte`, vert seul) ; `test:verifs` ordi-chrome (« .ajustement : le nuage aux points qu'on déplace »), captures regardées : départ (r ≈ 0,994), point (8 ; 15) glissé à (8 ; 4) (r ≈ 0,598, droite et G suivent), téléphone 390 px.
- Revue (Sonnet) : corrigés — une fraction (`.ajustement 1/3 ; 2 : …`) plantait le dessin au clavier (`Number("1/3")` = NaN) ; `1e-7` écrit par l'aimantation, illisible par `.ajustement` (`toFixed` sans `Number`) ; garde contre un pointeur non fini ; « a bougé » compare les valeurs lues (`2,0` ramené sur 2) ; écouteur `touchstart` posé seulement sur un nuage qu'on déplace (3 tests de plus, 23). Laissés : aimantation à 10 000 près sur un axe au million (règle de la phase 0, valeurs non glissées gardées exactes) ; 50 boutons invisibles dans l'ordre de Tab et trois lignes relues par le lecteur d'écran à chaque cran ; un nuage dense bloque le défilement au doigt près de ses points.
- Doc : `statistiques.md`, `atelier.md`.

## PR L3f — carrés des écarts, droite à la main, clavier du nuage (2026-12-08, #3783 mergée)

Worktree `ubumaths-wt-lois-post-bac-l3f`, branche `feat/lois-post-bac-l3f` (phase 0 du lot 3 § 6, Q-L3-6 (a) ; clavier tranché le 2026-12-08).

- Moteur (`atelier/scatter-drag.ts`) : `draggedScatter(scene, values, { squares, hand })` ; carrés = chaque point et sa valeur sur la droite (`ScatterScene.squares`), somme exacte en fractions (« Somme des carrés des écarts : S ≈ 1,619 ») ; droite à la main = deux poignées aux abscisses fixes (`handAbscissas`, un cinquième du cadre de chaque bord, aimantées), glissées en hauteur seulement, départ horizontal à la hauteur de G ; « Ta droite : y = … », sa somme, puis celle des moindres carrés « (la plus petite) », « : ta droite est celle-ci » si égales ; avec les deux boutons, les carrés dessinés sont ceux de la droite à la main ; abscisses toutes égales : ni carré ni somme des moindres carrés. « Écrire » n'écrit que les points.
- Choix de la PR (la phase 0 ne les dit pas) : poignées à abscisses fixes (deux hauteurs règlent toute droite non verticale) ; départ horizontal en ȳ (somme = Syy, la plus grande des droites passant par G) ; carré à droite du point, à gauche s'il sortirait du cadre, coupé au cadre ; une seule somme par droite.
- Clavier (`ScatterDragView.svelte`, `scatter-drag-state.svelte.ts`) : un seul arrêt de Tab (`[data-nuage-points]`), flèches, Tab / Maj + Tab en boucle sur les points puis les poignées (`nextTarget`), Échap rend la main (`preventDefault` + `stopPropagation` : la console ne se ferme pas), Tab suivant sort, second Échap remonte ; flèche après Échap reprend la main ; zone `aria-live` à part, écrite 500 ms après le dernier cran (`SPOKEN_DELAY_MS`) ; le texte visible n'est plus `aria-live`.
- Vérifié : `nuage-carres.test.ts` (18) et `nuage-clavier.svelte.test.ts` (10), tous vus rouges avant le code ; suites atelier, ubumark, statistiques, conduite (18 389) ; composants `markdown/nodes` et `atelier` (1 774) ; `test:verifs` ordi-chrome (« .ajustement : carrés des écarts, droite à la main, clavier du nuage »), captures regardées : carrés des moindres carrés, droite à la main horizontale (S = 132), poignée glissée (y = 1,8x + 4,4, S = 163,68 face à 1,619), téléphone 390 px.
- Revue (Sonnet), aucun bloquant ; corrigés : un glisser au pointeur annonçait l'arrêt du clavier (« Point 1 ») au lieu du point pris ; les deux boutons n'annonçaient pas les sommes (lignes plus en zone lue) — annonce différée aussi après eux (1 test de plus, 11). Laissés : capture du clavier dès le focus (décision du 2026-12-08, sortie dite dans le libellé) ; minuterie de l'annonce non nettoyée au démontage (une écriture sur un état orphelin, sans fuite) ; « Revenir » ne retire ni les carrés ni la droite à la main ; `preventDefault` des flèches même avec Alt (hérité de L3e).
- Doc : `statistiques.md`, `ubumark.md`, `atelier.md`.

## PR L3g — théorème central limite (2026-12-08, #3784 mergée)

Worktree `ubumaths-wt-lois-post-bac-l3g`, branche `feat/lois-post-bac-l3g` (phase 0 du lot 3 § 7, Q-L3-7 (a)).

- `.échantillons X 1000 30` (`atelier/simulate.ts`, `lawSamples`) : la loi retenue de X tirée par `law-draw.ts` (même refus que `.confiance X`), `LawDraw.variance` ajoutée pour σ ; texte « μ = E(X) = 2 ; σ ≈ 2 ; 2σ/√n ≈ 0,73 » puis la phrase de `.échantillons`, gardée. Trois mots dont le premier n'est pas une liste → loi retenue ; sinon l'usage (qui dit maintenant les deux écritures).
- Le curseur (`atelier/sample-means.ts`, `components/atelier/SampleMeansView.svelte`) : le dessin porte `HistogramScene.samples` (loi, N, n tapé, graine, préfixe de la ligne) ; `sampleMeansAt` retire à la même graine (`drawSampleMeans`, boucle sortie de `simulateLawSamples`) ; au n tapé, le dessin est celui de la ligne. « Courbe N(μ ; σ²/n) » (`withNormalCurve`) : histogramme d'aire 1, axe « Densité », courbe rouge coupée au cadre ; « Revenir », « Écrire » (même commande au n du curseur) ; phrase « n = 7 : … » sous le curseur (`aria-live`).
- Choix de la PR (la phase 0 ne les dit pas) : curseur jusqu'au n tapé s'il dépasse 100 ; classes inchangées (largeur σ/√n alignée sur μ, comme la ligne), donc histogramme grossier à n = 1 (4 ou 5 barres pour l'exponentielle) mais dissymétrie visible ; pas de courbe si σ = 0.
- Vérifié : `theoreme-central-limite.test.ts` (27), rouge avant le code (module absent) ; suites atelier, statistiques, ubumark/utils, conduite (10 192) ; `test:verifs` ordi-chrome (« .échantillons X : courbe N(μ ; σ²/n), curseur n, Revenir, Écrire »), captures regardées : n = 30 avec courbe, n = 1 (exponentielle dissymétrique), n = 100, téléphone 390 px.
- Revue (Sonnet), aucun bloquant ; corrigés : contrôle « valeurs trop grandes » déplacé dans `sampleMeansAt` (le curseur aussi), phrase sous le curseur plus en `aria-live` (bavarde à chaque cran, le pouce dit n). Laissés : attributs du pouce posés par `$effect` (motif de `ListHistogram`) ; division par un total nul dans `withNormalCurve` impossible (N ⩾ 1).
- Doc : `statistiques.md`, `ubumark.md`, `atelier.md`, `atelier-syntaxe.md`.

## PR L3h — `.centrer` et `.tirer` (2026-12-08)

Worktree `ubumaths-wt-lois-post-bac-l3h`, branche `feat/lois-post-bac-l3h` (phase 0 du lot 3 § 8, Q-L3-8 (c), Q-L3-9 (a)).

- `atelier/center-draw.ts` : `.centrer L` crée `Z` (le nom libre suivant si `Z` est pris), z au millième, σ par défaut (`avec σ` accepté), `avec s` ; texte « L centrée réduite → Z : z = (x − x̄) / σ, au millième » puis « moyenne x̄ = 5 ; écart type σ = 2 (division par n) » (`≈` hors millième). `.tirer L 5` (`sans remise` / `avec remise`), entrées telles que tapées (`individualEntries`, comme `.filtrer N si`), graine dans la première ligne. Branchées dans `SIMULATIONS`, hors de `SCREEN_COMMANDS` : `pnpm math` les sert et écrit la liste créée sous le texte.
- Choix de la PR (la phase 0 ne les dit pas) : z arrondi au millième dans la liste (la moyenne de Z vaut 0 et son écart type 1 au millième près) ; une case vide de L reste vide dans Z (appariement par ligne, P1) alors que `.tirer` refuse un trou (comme `.filtrer`) ; refus au-delà de 200 individus.
- Vérifié : `centrer-tirer.test.ts` (27), rouge avant le code (« n'est pas une commande ») ; commands, aide, natural-input, registre-corpus, conduite, math-terminal, classes, simuler (749) ; `test:verifs` ordi-chrome (« .centrer et .tirer : deux listes créées, leurs cartes »), captures regardées (texte de `.centrer`, carte Z).
- Doc : `atelier-syntaxe.md`, `statistiques.md`, `conduite.md`, `atelier.md`.
- Revue Sonnet : aucun bloquant ; mineur corrigé : sans écran, `.tirer` écrivait `M = 0,333` au lieu de l'entrée tapée `1/3` (`listedLine` reçoit les entrées à écrire ; test rouge d'abord).

## PR L4a — calcul des quatre lois du lot 4 (2026-12-08)

Worktree `ubumaths-wt-lois-post-bac-l4a`, branche `feat/lois-post-bac-l4a` (phase 0 du lot 4 § 1, § 2.1).

- `statistics/fisher.ts`, `gamma.ts`, `beta.ts` (densité, queues, encadrement, quantile), `hypergeometric.ts` (exacte, BigInt sur C(N, n) ; tableau, E, V, refus des paramètres avec la phrase de la phase 0). Fisher = la cote d'une bêta mise à l'échelle (`betaOdds*`) : pas de débordement pour x immense ; le quantile bêta se cherche sur la cote, dans [0 ; +∞[ (recherche en logarithme de `continuousQuantile`).
- Références : `scripts/lois/valeurs-de-reference.py` reçoit des noms de lois (`fisher gamma beta hypergeometric`) et reprend les autres du fichier ; anciennes lois vérifiées identiques. ⚠️ Deux exécutions en parallèle s'écrasent (vécu). ⚠️ `mp.betainc(a, b, x, 1)` est une DIFFÉRENCE : fausse sur une petite queue près de 1 → I₁₋ₓ(b, a) ; pour Fisher, 1 − u = d₂/(d₁x + d₂) passé à part (sinon u arrondi à 1 : quantiles 10⁻³⁰⁰ de référence faux à 3 × 10⁵⁰ au lieu de 10³⁰⁰).
- Revue opus : **bloquant corrigé** — un quantile hors des flottants sortait du mauvais côté quand la médiane elle-même en sort (`betaQuantile(5e5, 5e-4, 'lower', 0.5)` → 0 au lieu de 1, `fisherQuantile(1e6, 1e-3, 'lower', 0.5)` → 0 au lieu de +∞) : `continuousQuantile` (`tails.ts`) borne la recherche sur ln x aux flottants et décide du côté par le signe de h au point d'arrêt quand la queue y est > 0 (sinon la règle d'avant : χ²(1) à 10⁻²⁰⁰ → 0). Mineurs corrigés : cote de Fisher qui débordait (F(10⁶ ; 10⁻³) en 10³⁰⁰), densité gamma NaN pour λx infini. **Laissé** (M3) : densités sous ~10⁻¹⁹⁸ près de 0 rendues 0 (xᵃ sous les flottants avant la division) ; sans effet sur un dessin.
- Vérifié : `lois-lot4.test.ts` (83, cas de la revue rouges d'abord), suites `statistics`, `stat-chart`, `lois-post-bac` (1719).

## PR L4b — Fisher, gamma, bêta dans l'Atelier et le bloc ```loi (2026-12-08)

Worktree `ubumaths-wt-lois-post-bac-l4b`, branche `feat/lois-post-bac-l4b` (phase 0 du lot 4 § 1, § 2.2).

- **Découpage** : L4b ne porte que les trois lois à densité (même chemin que Student et le khi-deux) ; l'hypergéométrique, loi finie à tableau en fractions, passe dans une PR à part, **L4b-H** (registre, bloc, déclaration `X ~ H(…)`, tableau et bâtons), avant L4c.
- `statistics/two-parameter-densities.ts` : une seule porte (densité, queues, quantile, support, moments exacts, `twoParameterAlias`, `twoParameterInfiniteEdges`, `hasTwoParameters`). Bloc : `density.law = { family: 'fisher' | 'gamma' | 'beta', first, second }` ; parseur `TWO_PARAMETER_REGEXES` + `checkTwoParameter` ; scène `buildTwoParameterScene`, cadre `twoParameterFrame`, 240 points de courbe (60 dessinaient un angle au pic de F(3 ; 20), vu à l'écran). Coupure au haut du cadre généralisée (`topCrossing`) : gauche, droite (Bêta, b < 1) ou les deux (Bêta en U).
- Titre « Γ(1 ; 3), c’est-à-dire E(3) » (aussi χ²(ν), et loi uniforme sur [0 ; 1] pour Bêta(1 ; 1)) : la phrase de l'Atelier le reprend (« G suit Γ(1 ; 3), c’est-à-dire E(3) »).
- Atelier : `.fisher`, `.gamma`, `.bêta` (`.beta`), `twoParametersCommand` ; déclaration `F ~ F(3 ; 20)`, `G ~ Γ(2 ; 3)`, `\Gamma` du clavier mathématique, `Y ~ Bêta(2 ; 5)` ; tirages refusés (refus générique de `law-draw.ts`), somme refusée avec E et V ; `.approcher G par N` marche.
- Revue opus (« à corriger », 2 findings, corrigés) : (1) F(0,1 ; 20) passait la garde « collée à 0 » (quantile 99,9 % > 0,5) mais son cadre, coupé à 20 × médiane, faisait [0 ; 0,0002] → une seule borne, `twoParameterFrameHigh`, lue par le cadre et par la garde ; (2) `chooseNormal` disait « ν ⩽ 2 » pour Fisher → « d₂ ⩽ 4 ».
- Vérifié : tests `ubumark/__tests__/stat-chart/lois-lot4.test.ts` (28), `atelier/__tests__/lois-lot4.test.ts` (+ `loi-declaree`), suites atelier / stat-chart / statistics / calculator / conduite / mathAST cli ; à l'écran `e2e/verifs/lois-lot4.spec.ts` (ordi-chrome) : F(3 ; 20), Γ(0,5 ; 1) coupée, Bêta(0,5 ; 0,5) en U, Bêta(2 ; 5) avec Répartition, poignées de Γ, curseur de k — images regardées.

## PR L4b-H — la loi hypergéométrique (2026-12-09)

Worktree `ubumaths-wt-lois-post-bac-l4b-h`, branche `feat/lois-post-bac-l4b-h` (phase 0 du lot 4 § 1, Hypergéométrique ; Q-L4-1 à Q-L4-3).

- Bloc : `X ~ H(N ; K ; n)` / `Hypergéométrique(…)` → `LawData.hypergeometric`, `checkHypergeometric` (chemin de la loi uniforme discrète), `buildHypergeometricScene` (tableau, bâtons, titre « X = 5 à coup sûr » quand une seule valeur est possible). Quantiles : `hypergeometricAdapter` ; curseur de F : `cursorTailLaw` ; queues en flottants : `hypergeometricTails` (chaque queue sommée à part).
- Atelier : `.hypergéométrique` / `.hypergeometrique` (`hypergeometricCommand`, trois paramètres), phrase de la phase 0 (« 5 tirages sans remise parmi 32 individus dont 4 succès ; X compte les succès ») ; `X ~ H(…)` déclarée (`H`, `hypergeometrique` dans `DECLARED_FAMILIES`).
- Approximation `B` : `chooseBinomial`, `ApproximatingLaw` binomiale (bâtons hachurés comme P, fenêtre de 0 à n), `chosen: 'with-replacement'` ; la condition n ⩽ N/10 dans l'annonce (« … ; condition usuelle n ⩽ N/10 non remplie (5 > 3,2) », remplie : « (n ⩽ N/10 : 20 ⩽ 100) »). ⚠️ La phase 0 renvoie aux « conditions des approximations du lot 1 », qui n'en ont pas (lot 1 § 4 : « l'écart est le juge ») : la condition est écrite seulement pour B.
- **L4c absorbée** : sans branche H, `finiteOf` (somme), `drawOfLaw` (tirages) et `discreteLawOf` (adéquation) lisaient H comme un tableau vide — somme : `TypeError` BigInt ; tirages : « hors de portée du calcul ». Les trois lisent maintenant le tableau exact de H.
- Curseur d'un paramètre : `t` passe par 5,1 … 5,9 (pas de 0,1) ; H refuse en rouge sous la ligne, comme validé en L1h (§ 6h, « `n` à 10,3 »), puis le dessin revient à t = 6.
- Vérifié : `ubumark/__tests__/stat-chart/hypergeometrique.test.ts` (21), `atelier/__tests__/hypergeometrique.test.ts` (13), suites atelier, stat-chart, statistics, calculator, conduite, mathAST cli, math-terminal, block-catalog, ubumark ; à l'écran `e2e/verifs/hypergeometrique.spec.ts` (ordi-chrome) : tableau et bâtons de H(32 ; 4 ; 5), B(5 ; 0,125) hachurée, H(10 ; 8 ; 5) par B(5 ; 0,8) de 0 à 5, quantile, Répartition, curseur — images regardées.
- Tests écrits après le code (pas de preuve rouge d'abord) ; sur `origin/main`, `X ~ H(…)` n'était pas lu du tout.
- Revue opus (« prêt pour PR », 0 bloquant) : corrigés — `H(0 ; 0 ; 0)` refusé par une phrase qui ne disait pas pourquoi (« N … vaut au moins 1 ») ; le refus de `approximation: B` ne propose que ce qui marche (rien pour une loi normale, N pour Poisson) ; les refus de `.approcher` citent B ; en-tête de test périmé. Laissés : `.hypergéométrique X 32 4 P(X ⩾ 1)` (n oublié) dit « « ⩾ 1) » : écrire P(X ⩽ 2) », comme `.binomiale` ; **question à David** : `P(X ⩽ 2)` de H(10 ; 8 ; 5) vaut 0, donc pas de ligne « avec B(5 ; 0,8) ≈ 0,058 » (règle du lot 1 : un événement impossible n'a pas d'approximation, même chose pour G par P) — c'est pourtant là que H et B diffèrent le plus.

## PR L4b-H-bis — H par B, un événement impossible sous H (2026-12-09)

Worktree `ubumaths-wt-lois-post-bac-l4b-h-bis`, branche `fix/lois-post-bac-l4b-h-bis` (décision de David du 2026-12-09, « je te suis »).

- `approximationLines` : sous H approchée par B seulement (`withoutReplacement`), un événement impossible ou certain sous H garde sa ligne sous B : « P(X ⩽ 2) = 0 / avec B(5 ; 0,8) : ≈ 0,058, écart ≈ 0,058 » ; rien quand B le dit impossible (ou certain) aussi (`P(X > 5)`). Les autres lois gardent la règle du lot 1 (G par P, P(X = 0)).
- `.approcher X par B` ne refait que la loi (pas les probabilités de la ligne d'avant) : la valeur se lit en tapant `P(X ⩽ 2)` après, vu à l'écran.
- Revue Sonnet : 0 défaut ; commentaire de tête d'`approximationLines` corrigé.
- Vérifié : tests rouges d'abord (`stat-chart/hypergeometrique.test.ts`, 23), `atelier/__tests__/hypergeometrique.test.ts` (15), suites voisines, `e2e/verifs/hypergeometrique.spec.ts` (image regardée).

## PR comparaison avec R (2026-12-09)

Worktree `ubumaths-wt-lois-post-bac`, branche `feat/lois-comparaison-r` (demandée par David le 2026-12-09).

- `scripts/lois/comparer-avec-r.py` : rejoue avec R 4.6.2 (base, sans paquet ; le script R est généré, Python sans dépendance) les 2 950 valeurs de `scipy-reference.json` et `tests-reference.json`, rapporte les écarts, n'écrit rien. Résultat : tout à moins de 1e-10 (quantiles discrets identiques ; tests, binomiale exacte, Welch, khi-deux, intervalles d'accord), sauf 42 quantiles extrêmes de Fisher et Student (p = 10⁻³⁰⁰ / 10⁻¹⁰⁰ / 10⁻¹⁰, T(0,5), T(2,5), F(2·10⁶ ; 2·10⁶)). Tranchés par la répartition de R elle-même appliquée aux deux valeurs : **mpmath a raison pour les 42** (`qf(1e-300, 2, 10)` = 0 au lieu de 1e-300 ; médiane de F(2·10⁶ ; 2·10⁶) 0,99999967 au lieu de 1 ; `qt(1e-100, 0.5)` = ∞). La contre-épreuve est dans le script.
- Indicateurs du lot 3 : `scripts/lois/valeurs-indicateurs.py` (R) → `tests/fixtures/lois/indicateurs-reference.json` (15 séries dont effectifs et un million d'individus, 7 paires dont fractions et années) ; `indicateurs-reference.test.ts` (29 tests) : mode, deux moitiés, σ, coefficient de variation, `bivariateFit` (pente, ordonnée, covariance, r) et `fitAffine` (pente, ordonnée, R²). R n'a pas la méthode des deux moitiés (`fivenum` garde la médiane) : écrite en R avec `median`. `lm` mesuré face aux fractions de Python : ≤ 2 × 10⁻¹³ (années), bruit 10⁻¹⁶ là où la vraie valeur est 0 → comparaison absolue sous 1e-12.
- Preuves rouges : moitiés avec la médiane (`Math.ceil`) → 9 tests rouges ; seuil « moyenne négligeable » de `variationCoefficient` retiré → 1 rouge (série 0,1 ; 0,2 ; −0,3).
- Revue (Sonnet), aucun bloquant ; corrigés : moitiés et moyenne comparées au flottant près (1e-10 relatif tolérait 0,1 autour de 10⁹) ; deux séries de moyenne nulle et quasi nulle ; r² vérifié aussi en exact ; noms de tests uniques ; `comparer-avec-r.py` sort en 1 si un écart reste inexpliqué. Trouvé en chemin : **R se trompe de 4 × 10⁻¹² sur la moyenne d'une série d'un million de valeurs** (la vraie, 5 + 5/1 000 001, est la nôtre) → séries à effectifs comparées à 1e-10. Laissé : `moitiés` en R pour n = 1 (aucune série).
- Doc : `docs/systeme/statistiques.md` (contre-vérification par R, nouvelle ligne du tableau des tests).
- Non fait : la somme S = X + Y n'a toujours que des exemples (R de base n'a pas de convolution de lois ; possible par `convolve` ou des sommes de masses, à proposer).

## PR somme face à R (2026-12-09)

Worktree `ubumaths-wt-lois-post-bac-somme-r`, branche `test/lois-post-bac-somme-r` (demandée par David le 2026-12-09).

- `scripts/lois/valeurs-somme.py` (R de base) → `tests/fixtures/lois/somme-reference.json` : 13 sommes finies (dés, U + U de tailles différentes, B + B de p différents, B(500 ; 0,3) + B(499 ; 0,5) à 1 000 valeurs, H + B, H + H, tableaux décimaux, fractions, négatifs, valeurs qui se compensent, probabilités nulles) et les 4 familles (B + B, P + P, N + N, χ² + χ², deux cas chacune) par convolution.
- Test `src/lib/ubumark/__tests__/stat-chart/somme-reference.test.ts` (21 tests) : X et Y lues comme le bloc (`operandLines` + `parseStatChartContent`), `resolveLawSum`, valeurs exactes identiques, probabilités à 1e-10 ; famille : le nom attendu, puis sa masse ou sa densité (notre code) égale à la convolution de R.
- Trouvé en chemin : en flottants, R perd 46 des 1 000 valeurs de B(500 ; 0,3) + B(499 ; 0,5) (produits ≈ 10⁻⁴¹¹ → 0) → convolution en logarithmes (log-sum-exp), comparée à ln de nos fractions exactes. Aucun écart du code.
- Preuve rouge : un terme ajouté dans la boucle des valeurs entières de `finiteLawSum` → 5 rouges.
- Revue : aucune (tests et doc seuls, aucun code de production touché).
- Non couvert : E(S) et V(S) du message de refus (lois sans somme connue).

## Références

Liste complète et règle des licences : [extern/repos.md](../../extern/repos.md) § « Statistiques et probabilités ». **On ne copie ni ne traduit aucun code, même sous licence permissive : on s'inspire des idées et on réimplémente** (David, 2026-12-06).

- Pour les calculs : R (`extern/r-source/src/nmath/`, tests dans `src/library/stats/R/`), stdlib-js, SciPy, Boost.Math (sa doc explique les méthodes), jStat, simple-statistics. Valeurs de référence pour les tests.
- Pour la pédagogie et la présentation : calculateur de probabilités de GeoGebra (aire coloriée), StatKey (tests par simulation, idée pour plus tard), Seeing Theory, jamovi et JASP (présentation d'un test), appli Probabilités NumWorks.
- Existant : [docs/systeme/statistiques.md](../systeme/statistiques.md), [docs/systeme/atelier.md](../systeme/atelier.md).

## Historique

- 2026-12-06 : ouverture, cadrage D1 à D5 ; références clonées dans `extern/` ; inventaire de 28 représentations graphiques publié en page à cocher, tranché par David (D6) ; revue des ressources hors graphiques, 37 fiches, tranchée (D8) ; seul écart avec ma recommandation : le diagramme en points, gardé. Le bloc `loi` colorie déjà un événement écrit (bornes fixes) : la nouveauté de l'aire coloriée est le glissement des bornes.
- 2026-12-06 : phase 0 du lot 1 écrite (lois de Poisson, Student, khi-deux, quantiles, précision, approximations, somme, représentations D6) ; questions Q-L1-1 à Q-L1-7 posées à David.
- 2026-12-06 : phase 0 du lot 1 validée par David (« je suis tes recos ») ; lot 1 découpé en 8 PR (L1a à L1h).
- 2026-12-06 : L1a. Référence mpmath : `mp.quad` juge sa convergence en erreur ABSOLUE, faux à 10⁻⁸ sur un intégrande de 10⁻³⁰⁰ → normaliser par f(a). Revue opus : 3 erreurs numériques corrigées (débordement de x/m dans la déviance, quantile sous-dépassé rendu faux sans signal, quantile `lower` près de 1 qui perdait 7 chiffres), ressemblance des fractions continues avec jStat (forme Numerical Recipes) supprimée par une réécriture depuis DLMF 8.9.2 et 8.17.22 avec un Lentz générique. Laissés : χ² à ν < 10⁻³ (queue haute à 10⁻⁹, écrit dans la doc), `logGamma` près de 1 et 2 (sans effet), coût d'arrêt près de u = 0.
- 2026-12-06 : #3728 (plafond) — `lawValueLine` range le flottant entier quand la fraction exacte passe 15 chiffres (`STORED_FRACTION_DIGITS`, `tooLongFraction`) ; la note « ≈ …, rangée sans arrondi » est écrite aussi pour une valeur exacte ainsi plafonnée.
- 2026-12-06 : L1f-a — F dessinée (courbe ou escalier) à côté de la loi, quantile lu sur F, écran et PDF ; L1f découpée en L1f-a et L1f-b (curseur).
- 2026-12-06 : phase 0 de L1f-b (curseur, bouton « Répartition ») écrite, § 6f ; validée par David (« je suis tes recos »).
- 2026-12-06 : L1f-b (#3735) — curseur entre la loi et F, bouton « Répartition » de l’Atelier.
- 2026-12-06 : phase 0 de L1g (poignées de l'aire) écrite, § 6g ; relevé : l'historique ne réécrit jamais une ligne passée, d'où Q-G-1 ; Q-G-1 et Q-G-2 posées à David.
- 2026-12-06 : phase 0 de L1g validée par David (« je te suis ») : Q-G-1 (a), Q-G-2 (a).
- 2026-12-07 : phase 0 du lot 2 écrite (tests, intervalles de confiance, représentations D6, s de D1) ; questions Q-L2-1 à Q-L2-8 posées à David.
- 2026-12-07 : phase 0 du lot 2 validée par David (« je valide ») : Q-L2-1 à Q-L2-8 en (a) ; lot 2 découpé en 8 PR (L2a à L2h).
- 2026-12-07 : L2a mergée (#3752) ; p-valeur exacte bilatérale gardée telle quelle (David, « je te suis »).
- 2026-12-07 : L2b mergée (#3753) : `.test` (proportions, moyenne z), s dans `.stats`.
- 2026-12-07 : **tranché (David, « je te suis », reco (b))** : proportion aux conditions non remplies → la p-valeur EXACTE lit et décide seule ; celle de z reste écrite, « (approximation peu fiable ici) », sans région de rejet en z. #3755 mergée.
- 2026-12-08 : L2d mergée (#3762) : dessin d'un test sous `.test`, « Ouvrir la loi ».
- 2026-12-08 : Q-L2d-1 tranchée (David, « je valide ») : bâtons de B(n ; p₀) pour une proportion aux conditions non remplies (L2d-bis, avant L2e).
- 2026-12-08 : L2d-bis mergée (#3767) : bâtons de B(n ; p₀) sous le test exact, « Ouvrir la loi » binomiale.
- 2026-12-08 : L2e mergée (#3769) (khi-deux d'adéquation et d'indépendance, tableau observé / attendu / contributions, « Tester l'indépendance »).
- 2026-12-08 : L2f mergée (#3772) (mosaïque sous `.croiser` et sous le test d'indépendance).
- 2026-12-08 : L2g mergée (#3773) (`.confiance`, intervalles de confiance d'une proportion et d'une moyenne).
- 2026-12-08 : L2h mergée (#3774) (cent intervalles, « Retirer ») ; lot 2 complet. **Tranché (David, « je suis tes recos »)** : choix de L2g (bornes vers l'extérieur, f = 0 ou 1 refusés) et de L2h (conditions sur la vraie valeur, n ⩾ 30 hors loi normale, n ⩽ 1000, « Retirer » = nouvelle ligne).
- 2026-12-08 : phase 0 du lot 3 écrite (indicateurs de D8, `.classes` et histogramme réglable, diagramme en points, boîtes côte à côte, nuage aux points qu'on déplace, carrés des écarts, TCL, `.centrer`, `.tirer`) ; questions Q-L3-1 à Q-L3-9 posées à David.
- 2026-12-08 : phase 0 du lot 3 validée par David (« je suis tes recos ») : Q-L3-1 à Q-L3-9 selon la reco ; lot 3 découpé en 8 PR (L3a à L3h).
- 2026-12-08 : L3a mergée (#3775) (mode, quartiles des deux moitiés, coefficient de variation dans `.stats`, covariance dans `.ajustement`).
- 2026-12-08 : L3b codée (`.classes`, histogramme réglable de la carte).
- 2026-12-08 : L3c mergée (#3778) (diagramme en points de la carte). **Tranché (David, « je suis tes recos »)** : plafond à 15 actions, refus « valeurs trop proches » gardé.
- 2026-12-08 : L3d mergée (#3780) (`.comparer` de 2 à 5 listes, boîtes côte à côte).
- 2026-12-08 : L3g mergée (#3784) (théorème central limite : `.échantillons X N n`, courbe N(μ ; σ²/n), curseur n).
- 2026-12-08 : L3h codée (`.centrer`, `.tirer`) ; dernière PR du lot 3.
- 2026-12-08 : L3h mergée (#3786) ; lot 3 complet.
- 2026-12-08 : David choisit le lot 4 complet et court, puis la clôture ; phase 0 du lot 4 écrite, Q-L4-1 à Q-L4-4 posées.
- 2026-12-08 : phase 0 du lot 4 validée par David (« je valide tes recos ») : `H(N ; K ; n)`, Γ(k ; λ) en intensité, approximation de H par B, tirages de F, Γ, Bêta refusés.
- 2026-12-08 : L4a mergée (#3787) : calcul de F, Γ, Bêta, H ; quantile hors des flottants du bon côté (revue opus).
- 2026-12-08 : L4b : revue opus, 2 findings corrigés (garde de Fisher sur le bord du cadre, message V(F) pour d₂ ⩽ 4) ; mergée (#3789).
- 2026-12-09 : comparaison avec R mergée (#3795) : lois et tests concordent, 42 quantiles extrêmes faux côté R ; indicateurs du lot 3 face à R.
- 2026-12-09 : David demande la référence R de la somme S = X + Y avant la clôture.
- 2026-12-09 : référence R de la somme S = X + Y (convolution), PR ouverte.
