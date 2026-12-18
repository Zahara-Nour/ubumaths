# Chantier `series-1gen-exponentielles` — séries « Je vérifie que j'ai compris », les fonctions exponentielles (1re générale)

## Reprendre ici

_Mis à jour le 2026-12-18, 21 séries écrites en prod._

- **État** : 21 séries écrites en prod par David (`creer-series-chapitre --publier`), 21 rattachées au modèle
  3962d3c0, 0 publication (modèle en brouillon, aucun chapitre lié : la diffusion se fera au lien d'une classe) ;
  vérifié (20 typées, 0 sans notion ni partie, Préparation dans sa section) ; ids commités · **Prochaine action** :
  merger la PR du fichier, puis finir (§ 6 de `/series-chapitre` : journal d'année, Préparations à revoir, versement)
  · **En attente de David** : rien · **Worktree** : `ubumaths-wt-series-1gen-exponentielles-fichier`.

---

## Chapitre (prod, lecture seule, 2026-12-18)

- Modèle de chapitre **« Évoluer en continu au même taux : les fonctions exponentielles »**,
  `3962d3c0-575d-4db0-af9f-369f490f87f5`, grades `1_GEN`, brouillon. Chapitres de classe liés : **0**. Aucune série
  rattachée. Nom court : « 1ère G ».
- 11 points reliés. Arbre : Fonctions (b138aafc) › Fonction exponentielle (ea762fa7) › fonctions x ↦ aˣ (c185c955) :
  032 à 036, 042, 059 ; › croissance et décroissance exponentielles (9e567f65) : 043 ; Proportionnalité (57453fce) ›
  Évolutions (704c7760) › taux d'évolution moyen (2872ee83) : 037, 040 ; Suites (bfe69202) › Modèles d'évolution
  (2e8fffa8) › seuil (a751dbea) : 060.
- BO (`1_GEN.md`, « Variation exponentielle », partie continue) : x ↦ aˣ pour a > 0 et **x ⩾ 0** (prolongement des
  suites géométriques), propriétés algébriques admises par extension des puissances entières, variations, courbe,
  exposant 1/n, taux moyen de n évolutions ; ordres de grandeur ; seuil sur la courbe. Ni e, ni exposant négatif, ni
  logarithme ; ni démonstration ni algorithme. Situations : fraction d'annuité d'un capital, noyaux au bout d'une
  fraction de demi-vie, médicament, Malthus, rumeur, R0.

## Inventaire (prod, publiés, 2026-12-18)

45 candidats exportés (1re G, Tle techno, 1re spé, 3e, 2de) et lus variation par variation (scratchpad) ; 20 retenus.
Chaque point a un modèle de 1re G publié (11 modèles), **aucun avec des erreurs prévues**.

**Erreurs prévues absentes** (modèles retenus, cases à saisir) : e4e65a69, 60971c9a, 3a8ef5f7, f84e23a3 (v1 à v3),
a439df84, 4de7638a, 1a82af47 (v1, v2), fc27769e. Les autres retenus sont à choix, à associer ou à placer.

Manquent : tous les Cours (définition, propriétés, variations et courbe, exposant 1/n, taux moyen, discret ou
continu), toutes les Méthodes (règle de calcul, lecture de la courbe, calcul du taux moyen, suite ou fonction, seuil
sur la courbe en étapes).

Écartés : e^(kt) (1re spé) ; aˣ sur ℝ, exposants négatifs (Tle techno : 94b1dbf6, 5d8a7865, f6805041, 069c1a53,
b14f7169, a5b2c4fa, e52d93b4, ebefd0a9, 5e810e16) ; points intercalés 7a37a3e1 (approche facultative du BO, abscisses
négatives, une variation en Python) ; seuil discret et suites (ch. 4) ; seuil par le logarithme (Terminale).

Écart relevé : `cf4468c3` (3e, « Puissance d'une puissance ») sans point → **D57** au registre ; remplacé en
Préparation par `a1ae1558` (2de).

## Découpage et composition (validations 1 et 2, proposés le 2026-12-18)

Données : [`questions/series-1gen-exponentielles-composition.py`](questions/series-1gen-exponentielles-composition.py)
(séries, modèles × quantité, variations retenues, à écrire, notes, écartés). Page à cocher par série :
https://claude.ai/artifact/CtTSK654krFE5DYMJ336o8 (capacité `db`).

| Partie                              | Groupes · types (questions)                                                                                                                                                                        | Séries | À écrire |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | -------- |
| 1. Les fonctions x ↦ aˣ             | Définition et propriétés algébriques C (4 + carte) M (3) A (5) · Sens de variation et courbe C (4) M (2) A (10) · Exposant 1/n C (3) A (3) · Taux d'évolution moyen C (3) M (3) A (7) · Bilan (16) | 12     | 8        |
| 2. Modéliser une évolution continue | Reconnaître et modéliser C (6) M (3) A (2) P (6) · Ordres de grandeur A (3) · Seuil sur la courbe M (2) A (3) · Bilan (10)                                                                         | 8      | 3        |
| Préparation                         | Puissances et évolutions répétées : 3ec2075b (carte) · 50c3bc2f ×2 · 31f959ed ×2 · 78029184 · a1ae1558 (3e, 2de) · 8b59ca4b ×2 (2de)                                                               | 1      | 0        |

21 séries, 106 questions (script de la composition ; 2 cartes non comptées). **11 modèles à écrire** (`grades:
['1_GEN']`) : K1 carte de x ↦ aˣ ; C1 vrai/faux définition et propriétés ; M1 quelle règle (exposants réels) ; C2
variations et courbe ; M2 que lire sur la courbe ; C3 exposant 1/n ; C4 taux moyen vrai/faux ; M3 quel calcul pour
un taux moyen ; C5 discret ou continu ; M4 suite géométrique ou fonction k × aˣ ; M5 seuil sur la courbe (étapes).

Titres : `1ère G · <partie courte> · <groupe> · <type>`, parties courtes « Fonctions aˣ » et « Évolution continue »
(« Reconnaître et modéliser » existe déjà au ch. 1 et au ch. 4).

Rangement : partie 1 → fonctions x ↦ aˣ (les quatre groupes et le bilan) ; partie 2 → croissance et décroissance
exponentielles (les trois groupes et le bilan).

### Questions posées à David (2026-12-18)

1. Découpage et composition : oui ? Recommandation : oui.
2. Préparation `niveauxPreparation: ["3", "2"]` (puissances de 3e et 2de) ? Pas de `niveauxAcceptes` : les modèles des
   séries typées sont tous `1_GEN`. Recommandation : oui.
3. Erreurs prévues des 8 publiés repris : dans ce chantier, avec une phase 0 à part ? Recommandation : oui.
4. « Taux d'évolution moyen » rangé sous « fonctions x ↦ aˣ » (son point est sous Proportionnalité › Évolutions) :
   le BO le range dans les fonctions exponentielles (exposant 1/n), et le bilan 1 garde ainsi une notion.
   Recommandation : oui.
5. « Seuil sur la courbe » rangé sous « croissance et décroissance exponentielles » (son point est sous Suites ›
   Modèles d'évolution › seuil) : le bilan 2 garde ainsi une notion. Recommandation : oui.

### Réponse de David (2026-12-18)

« Je valide » : découpage et composition, `niveauxPreparation: ["3", "2"]` (pas de `niveauxAcceptes`), erreurs prévues
des 8 publiés dans ce chantier avec une phase 0 à part, « Taux d'évolution moyen » rangé sous « fonctions x ↦ aˣ »,
« Seuil sur la courbe » rangé sous « croissance et décroissance exponentielles ».

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-18)

Lot `scripts/questions/1gen-series-exponentielles/`, générateur `docs/wip/questions/series-1gen-exponentielles.py`.
Tous `grades: ['1_GEN']`, **un point** chacun, sur son nœud (lu en base : 032 à 036 et 059 sur fonctions x ↦ aˣ ;
037, 040 sur taux d'évolution moyen ; 038, 056 sur croissance et décroissance exponentielles ; 060 sur seuil). Titres
grepés en prod : aucun pris (`73f42371` « Cours : phénomène discret ou continu ? » est le linéaire du ch. 1, pas un
doublon de C5). Règles d'énoncés ([enonces-redaction.md](../pratiques/enonces-redaction.md)) : phrase à trou,
consigne de la liste fermée en `exerciseInstruction` ; x ⩾ 0 et a > 0 partout, ni e ni exposant négatif. **Aucune case
à saisir** dans ces 11 modèles (choix, vrai/faux, étapes, carte) : pas d'erreur prévue (outil n° 124), le piège de
chaque option va dans la correction.

| Modèle                                                                                 | Série                          | Forme · intention                    | Ce qu'il demande                                                                                                                                                                                                                                                                       | Point · nœud                                    |
| -------------------------------------------------------------------------------------- | ------------------------------ | ------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| K1 « Carte : la fonction x ↦ aˣ (1re G) »                                              | Déf. et propriétés · Cours     | carte · `course`, `courseCard`       | prolongement de u(n) = aⁿ aux réels x ⩾ 0 ; a⁰ = 1, a¹ = a, aˣ > 0 ; aˣ × aʸ, aˣ ÷ aʸ (x ⩾ y), (aˣ)ʸ, aˣ × bˣ ; sens de variation selon a ; courbe par (0 ; 1) et (1 ; a)                                                                                                              | 032 · fonctions x ↦ aˣ                          |
| C1 « Cours : la fonction x ↦ aˣ, vrai ou faux »                                        | Déf. et propriétés · Cours     | flash, vrai/faux · `course`          | 7 var. à vérité fixe : a⁰ = 1 (V) ; aˣ prolonge la suite géométrique aⁿ (V) ; aˣ > 0 (V) ; aˣ × aʸ = aˣ⁺ʸ (V) ; aˣ + aʸ = aˣ⁺ʸ (F) ; (aˣ)ʸ = aˣ⁺ʸ (F) ; 2^1,5 = 3 (F)                                                                                                                  | 033 · fonctions x ↦ aˣ                          |
| M1 « Méthode : quelle règle pour écrire sous une seule puissance (exposants réels) ? » | Déf. et propriétés · Méthodes  | choix simple · `method`              | 5 var. : 1,5^2,5 × 1,5^0,5 → ajouter les exposants ; 3^4,5 ÷ 3^1,5 → soustraire ; (2^1,5)³ → multiplier ; 2^0,5 × 5^0,5 → multiplier les bases ; 2^1,5 + 2^0,5 → aucune règle (mêmes quatre options à chaque variation)                                                                | 033 · fonctions x ↦ aˣ                          |
| C2 « Cours : sens de variation et courbe de x ↦ aˣ »                                   | Variation et courbe · Cours    | flash, choix et vrai/faux · `course` | 6 var. : a > 1 → croissante ; 0 < a < 1 → décroissante ; a = 1 → constante ; la courbe passe par (0 ; 1) (V) ; par (1 ; a) (V) ; x ↦ aˣ et la suite aⁿ ont le même sens de variation (V)                                                                                               | 034 · fonctions x ↦ aˣ                          |
| M2 « Méthode : que lire sur la courbe de x ↦ aˣ ? »                                    | Variation et courbe · Méthodes | choix simple · `method`              | 3 var. : trouver a → l'ordonnée du point d'abscisse 1 (pièges : d'abscisse 0, la pente, l'abscisse où f vaut 1) ; savoir si f croît → comparer a à 1 (pièges : signe de a, a comparé à 0) ; tracer la courbe → calculer a⁰, a¹, a², … et relier sans angle (piège : relier à la règle) | 059 · fonctions x ↦ aˣ                          |
| C3 « Cours : l'exposant 1/n, vrai ou faux »                                            | Exposant 1/n · Cours           | flash, vrai/faux · `course`          | 5 var. : a^(1/n) est le nombre positif dont la puissance n vaut a (V) ; a^(1/2) = √a (V) ; 8^(1/3) = 2 (V) ; a^(1/n) = a/n (F) ; (a^(1/n))ⁿ = a (V)                                                                                                                                    | 036 · fonctions x ↦ aˣ                          |
| C4 « Cours : taux d'évolution moyen, vrai ou faux »                                    | Taux moyen · Cours             | flash, vrai/faux · `course`          | 5 var. : t vérifie (1 + t)ⁿ = coefficient global (V) ; c'est la moyenne des taux (F) ; +10 % puis −10 % → taux moyen nul (F) ; +21 % en 2 ans → 10 % par an (V) ; +50 % en 5 ans → 10 % par an (F)                                                                                     | 037 · taux d'évolution moyen                    |
| M3 « Méthode : quel calcul pour un taux d'évolution moyen ? »                          | Taux moyen · Méthodes          | choix simple · `method`              | 3 var. : coefficient global C sur n évolutions → C^(1/n) − 1 ; deux taux t₁, t₂ → ((1 + t₁)(1 + t₂))^(1/2) − 1 ; de V₀ à V₁ en n ans → (V₁/V₀)^(1/n) − 1 ; pièges : (t₁ + t₂)/2, (C − 1)/n, Cⁿ − 1, oubli du − 1                                                                       | 040 · taux d'évolution moyen                    |
| C5 « Cours : croissance exponentielle, discret ou continu »                            | Reconnaître · Cours            | flash, choix · `course`              | 4 var. : relevé chaque heure entière → suite géométrique u(n) = u(0) × qⁿ ; à tout instant → fonction x ↦ k × aˣ ; une suite u(n) = 3 × 1,2ⁿ prolongée → f(x) = 3 × 1,2ˣ (même nombre) ; valeur au bout d'une demi-année → fonction, pas suite                                         | 056 · croissance et décroissance exponentielles |
| M4 « Méthode : suite géométrique ou fonction x ↦ k × aˣ ? »                            | Reconnaître · Méthodes         | choix simple · `method`              | 4 var. : abonnés relevés chaque 1er janvier → suite ; médicament à tout instant → fonction ; capital au bout de 2,5 ans → fonction ; triangle de Sierpinski à l'étape n → suite ; pièges : suite arithmétique, fonction affine                                                         | 038 · croissance et décroissance exponentielles |
| M5 « Méthode : seuil sur la courbe d'une fonction exponentielle (étapes) »             | Seuil sur la courbe · Méthodes | étapes à ranger · `method`           | 2 var. (croissance, décroissance) : tracer la droite y = S ; repérer le point d'intersection avec la courbe ; lire son abscisse ; conclure dans le contexte (« à partir de… », « au bout de… »)                                                                                        | 060 · seuil                                     |

Quantités : comme la composition (C1, C2 ×4 ; M1, C3, C4, M3, C5, M4 ×3 ; M2, M5 ×2 ; K1 ×1) ; au bilan, un exemplaire
de chacun (C1, M1, C2, M2, C3, C4, M3 au bilan 1 ; C5, M4, M5 au bilan 2).

## Erreurs prévues des modèles publiés : phase 0 (proposée le 2026-12-18)

Lot `scripts/questions/1gen-series-exponentielles-erreurs/` (`export-question-templates.ts`, puis
`update-published-questions.ts --publier` lancé par David). Seuls `expectedErrors` et leurs specs changent (contrôle
par script). Variations retenues, numérotées depuis 1 comme dans l'appli. Chaque erreur passée sur tous les tirages par
script : aucune n'égale la bonne réponse (ni n'entre dans la tolérance des lectures graphiques) ni une autre erreur ;
sinon garde `{{if}}` ou retrait.

| Modèle                           | Variations         | Erreurs prévues                                                                                                                                                                            |
| -------------------------------- | ------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| e4e65a69 calculer aˣ             | v1 (aˣ)            | a × x (produit au lieu de puissance) ; x^a (base et exposant échangés) ; a^(partie entière de x)                                                                                           |
|                                  | v2 (capital)       | intérêts simples c × (1 + x × t/100) ; années entières seulement c × q^⌊x⌋ ; les intérêts seuls V(x) − c                                                                                   |
|                                  | v3 (demi-vies)     | n × 0,5^⌊x⌋ (demi-vies entières seulement) ; les noyaux désintégrés n − N(x) ; n ÷ (2x)                                                                                                    |
| 60971c9a une seule puissance     | v1 (produit)       | a^(m × p) ; a^(m − p) ; (a²)^(m + p)                                                                                                                                                       |
|                                  | v2 (quotient)      | a^(m ÷ p) ; a^(m + p) ; 1^(m − p)                                                                                                                                                          |
|                                  | v3 (puissance)     | a^(m + k) ; a^(mᵏ) ; (k × a)^m                                                                                                                                                             |
|                                  | v4 (même exposant) | (a × b)^(2m) ; (a + b)^m ; (a × b)^(m²)                                                                                                                                                    |
| 3a8ef5f7 exposant 1/n            | v1, v2             | b ÷ n ; √b (racine carrée quel que soit n, gardée pour n = 2) ; bⁿ                                                                                                                         |
|                                  | v3 ((a^(1/n))ⁿ)    | a ÷ n ; aⁿ ; 1                                                                                                                                                                             |
| f84e23a3 taux moyen              | v1, v2             | taux global ÷ n (moyenne « linéaire ») ; le coefficient moyen × 100 (sans − 1) ; le taux global                                                                                            |
|                                  | v3 (taux mensuel)  | t ÷ 12 ; le coefficient mensuel × 100 ; t                                                                                                                                                  |
| a439df84 taux moyen de plusieurs | v1, v2, v3         | moyenne arithmétique des taux ; taux global ; le coefficient moyen × 100 (sans − 1)                                                                                                        |
| 4de7638a modéliser par k × aˣ    | v1 (baisse p %)    | q × (1 + p/100)^t (sens) ; q × (p/100)^t ; q × (1 − p t/100) (linéaire)                                                                                                                    |
|                                  | v2 (hausse p %)    | q × (p/100)^x ; q × (1 + p x/100) (linéaire) ; q × (1 + p)^x                                                                                                                               |
|                                  | v3 (demi-vie)      | q × 2^t ; q × 0,5 × t ; 0,5^t (q oublié)                                                                                                                                                   |
|                                  | v4 (rumeur)        | x^k ; k × x ; k^(x − 1)                                                                                                                                                                    |
| 1a82af47 seuil sur la courbe     | v1, v2             | le seuil s recopié (ordonnée au lieu d'abscisse) ; la graduation entière précédente ⌊x⌋ (deux seulement : une lecture ne se trompe guère autrement ; gardées hors de la tolérance de 0,25) |
| fc27769e lire sur la courbe      | v1 (lire f(x))     | f(x − 1) ; f(x + 1) (lecture décalée d'une graduation ; deux seulement)                                                                                                                    |
|                                  | v2 (résoudre)      | y recopié (ordonnée au lieu d'abscisse) ; f(y) lu à l'abscisse y, quand il reste dans le repère (deux seulement)                                                                           |
|                                  | v3 (lire a)        | 1 (point d'abscisse 0) ; a² (point d'abscisse 2), gardée hors de la tolérance (deux seulement)                                                                                             |

Cases où moins de trois erreurs : les lectures graphiques (1a82af47, fc27769e), où seules les erreurs de lecture se
prévoient.

## Journal

- 2026-12-18 : chapitre retrouvé (11 points, 0 série, 0 chapitre lié) ; 45 modèles exportés et lus, 20 retenus ;
  composition et page à cocher proposées ; écart D57 inscrit.
- 2026-12-18 : « je valide » de David (composition et 5 questions) ; phases 0 du lot (11 neufs) et des erreurs
  prévues (8 publiés) proposées.
- 2026-12-18 : « je valide » de David aux deux phases 0. 11 neufs écrits (`series-1gen-exponentielles.py`) : specs
  vertes (11 × code 0, sans avertissement), simulation prod 11 à créer ; essai local (copie du lot), aperçus de C2 et
  M1 vus (iPhone, 0 erreur de console). Lot des erreurs prévues confié à un agent.
- 2026-12-18 : lot des erreurs prévues contrôlé après `/clear` : 8 fichiers ; réexport de la prod → seuls
  `expectedErrors` et `testSpecs` changent, anciennes specs gardées ; `question:specs` code 0 × 8 ; lot ajouté à
  `update-published-questions.ts`, simulation 8 cibles (specs vertes sur le fichier, nouvelles rouges sur la prod :
  preuve). PR du lot ouverte.
- 2026-12-18 : **écarts à la phase 0** (agent des erreurs prévues, à confirmer par David à la relecture) :
  1a82af47 v1, v2 — quand la graduation entière précédente ⌊R⌋ tombe dans la tolérance (R − ⌊R⌋ ⩽ 0,25), elle
  devient la graduation suivante ⌊R⌋ + 1 (message adapté) ; elle passe en premier, le seuil recopié en second (tirage
  k = 1, a = 1,4, s = 4 : les deux erreurs prévues tombaient dans la tolérance). fc27769e v2 — sur le seul tirage
  k = 16, a = 0,7, y = 4, « y recopié » devient la graduation précédente ⌊X⌋ = 3. Ordre changé aussi dans 3a8ef5f7
  (bⁿ, aⁿ en premier). Toutes les erreurs vérifiées sur tous les tirages (aucune n'égale la réponse ni une autre).
- 2026-12-18 : PR du lot #4240 mergée (deux conflits avec `main` sur `update-published-questions.ts`
  résolus en gardant les lots `priorites-erreurs-5` et `relatifs-erreurs-4`).

- 2026-12-18 : `create-questions --publier` par David : C1 à C5 créés, arrêt sur C5 (id non écrit, cause inconnue ;
  contenu de 0f0ecaf9 identique, id remis à la main) ; relance : 6 créés. Migration de rangement générée contre la
  prod (11 modèles), test d'intégration vert (5/5), PR #4247 mergée.
- 2026-12-18 : rangement en prod (les 2 migrations en attente passées, 11 nœuds et points vérifiés). Relecture dans
  `/dev/modeles?noeud=1_GEN&statut=draft` : « je valide » de David, y compris les écarts à la phase 0 (1a82af47,
  fc27769e, 3a8ef5f7). Simulations des deux publications vertes.
- 2026-12-18 : `publier-lot --publier` (11/11) et `update-published-questions --lot series-1gen-exponentielles
--publier` (8/8) par David ; vérifié en prod.
- 2026-12-18 : fichier des séries généré (21 séries, 108 items) ; simulation prod 21 prêtes, 0 refus ; essai local
  (modèle « Fonctions exponentielles 1re G (essai) », 11 neufs publiés en local) : 21 enregistrées, rattachées,
  publiées, relance sans écriture ; page du chapitre côté prof vue (Préparation, 2 parties, bilans en fin de partie,
  0 erreur de console).
- 2026-12-18 : `creer-series-chapitre --publier` par David : 21 séries enregistrées et rattachées, 0 publication
  (0 chapitre lié) ; vérifié en prod (lecture seule) ; ids commités.
