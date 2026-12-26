# Relevé — automatismes du lycée, bloc « évolutions et variations »

> Chantier `automatismes-lycee-evolutions` ([journal](automatismes-lycee-evolutions-progress.md)). Relevé du
> 2026-12-01 : prod en lecture seule (MCP) et rubrique « Évolutions et variations » des automatismes de 1re de
> l'autre plateforme (22 exercices, codes `1A-E01` à `1A-E05`, lus dans la copie locale par 2 agents, verdicts
> décisifs relus dans le code ; idées seulement). BO : `src/lib/server/programmes/transcriptions/` § Automatismes.

Verdicts proposés (à trancher en phase 0) : ✅ couvert · 🔗 **renvoi à ajouter** vers un point existant ·
🟡 variations d'un modèle publié · ❌ modèle neuf · ⚙ point neuf · 🚀 hors programme.

## Les lignes du BO

| Ligne | Texte                                                                       | BO                                   |
| ----- | --------------------------------------------------------------------------- | ------------------------------------ |
| L1    | Passer d'une formulation additive (« + 5 % ») à multiplicative (« × 1,05 ») | 2 (et T_TECHNO)                      |
| L2    | Appliquer un taux d'évolution pour calculer une valeur finale ou initiale   | 1_SPE, 1_GEN, 1_TECHNO (et T_TECHNO) |
| L3    | Calculer un taux d'évolution, l'exprimer en pourcentage                     | idem                                 |
| L4    | Calculer le taux d'évolution équivalent à plusieurs évolutions successives  | idem                                 |
| L5    | Calculer un taux d'évolution réciproque                                     | idem                                 |

1re (spé, générale, techno) reprend la liste de 2de ; T_SPE et T_COMP celle de 1re. T_TECHNO a en plus « indice
base 100 » et « suite géométrique » : passe techno, en dernier.

## Constat d'ensemble

1. **Les cinq lignes ont déjà des modèles publiés**, tous au nœud « variations en pourcentage » ou « évolutions
   successives et réciproque » (2de) : 18 modèles, 2 à 7 variations chacun.
2. **Renvois en prod** : 4-057 et 4-080 (traduire + t % / − t % par un coefficient, 4e) dans les huit listes ;
   2-367 (taux), 2-377 (valeurs successives), 2-378 (global), 2-379 (réciproque) dans les six listes de 1re et
   Tle. **Quatre points de 2de du bloc ne sont dans aucune liste** :
   - 2-366 « coefficient multiplicateur V₂/V₁ » (`e12e58cb`, `d98aa53a` : « coefficient associé à une
     augmentation de a % », **c'est L1 mot pour mot**) ;
   - 2-368 « évolutions successives : produit des coefficients » (`2dec310f`) ;
   - 2-478 « évolution réciproque : inverse des coefficients » (`7a763528`) ;
   - 2-365 « variation absolue V₂ − V₁ » (`de146ac1`) : aucune ligne du bloc ne la vise.
3. Les idées de l'autre plateforme sont surtout **plus fines sur les écritures et les pièges** : reconnaître le
   calcul qui donne la valeur finale ou initiale sans l'effectuer, comparer deux évolutions au taux réciproque
   sans calcul, les taux au-delà de 100 % (« le prix a triplé »).

## Ligne par ligne

### L1 — formulation additive → multiplicative (2de)

- **Nos modèles** : `ccb51039` (4e/3e, 7 var., taux 1 à 190 %), `76f5f143` (7 var.), `e12e58cb`, `d98aa53a`
  (2de, 2-366, 1 var. chacun), `2562438e`, `e05bb79b` (sens inverse, 2-367).
- **Ailleurs** :
  - E01-1 (+ t % → × ?, trois cas dont des taux de 100 à 400 %) : ✅ `ccb51039` v1, v6 (jusqu'à 190 %) ; 🟡 taux
    de 200 à 400 % (× 3 à × 5), le piège « le coefficient reste sous 2 ».
  - E01-2 (coefficient → taux **signé**, hausse et baisse mêlées : 0,85 → − 15 %) : ✅ `2562438e`, `e05bb79b`,
    mais l'énoncé y dit le sens ; 🟡 sens à trouver, réponse signée (`60fbf773`, taux d'évolution).
  - E01-3 (P₁ → P₂ : multiplié par ?) : ✅ `d727be44` (4e), `ccb51039` v4.
- **Proposé** : 🔗 2-366 dans les sept listes (2, 1_SPE, 1_GEN, 1_TECHNO, T_SPE, T_COMP, T_TECHNO) ·
  🟡 `ccb51039` (taux de 200 à 400 %).

### L2 — appliquer un taux : valeur finale ou initiale (1re)

- **Nos modèles** : `c4372fd8` (2-377, finale, 2 var.), `1c443c35` (2-377, initiale, 2 var.), `290dcf6f`,
  `24f7a007` (3e), `ccb51039` v2, v5, `76f5f143` v2, v5.
- **Ailleurs** :
  - E02-1 (prix après une évolution, dont 1 à 5 % sur une voiture de 10 000 à 20 000 €) : ✅ `c4372fd8` ;
    🟡 petits taux sur de grands nombres (calcul de tête par 1 %).
  - E02-2 (**écrire le calcul** de la valeur finale sans l'effectuer : P × 0,85, P × (1 − 15/100), P × 85/100
    sont justes ; P × 0,15, P × 1,15 pièges) : ❌ modèle neuf, case choix **à plusieurs bonnes réponses**
    (toutes les écritures justes à cocher), comme N2 du bloc des proportions.
  - E02-5, E02-6 (même chose pour la **valeur initiale** : X / 0,9, X × 100/90 justes ; X × 1,1, X − 10 % de X
    pièges) : ❌ même modèle neuf, variations « valeur initiale ».
  - E02-7 (valeur initiale, valeurs rondes, contextes variés : visiteurs, licenciés, kWh) : ✅ `1c443c35` ;
    🟡 contextes hors prix (effectifs, consommation).
  - E02-4 (club : N(n+1) = 0,97 × N(n)) : suites de 1re, hors des lignes du bloc ; ✅ `b6753dff` (1SPE-217)
    pour l'idée. Rien.
- **Proposé** : ❌ N1 « reconnaître le calcul d'une valeur finale ou initiale » (2-377) · 🟡 `c4372fd8`,
  `1c443c35`.

### L3 — calculer un taux d'évolution (1re)

- **Nos modèles** : `60fbf773` (2-367, 4 var. en contexte), `2562438e`, `e05bb79b`, `ccb51039` v3, v4, v7.
- **Ailleurs** :
  - E03-1 (prix de a à b, % de hausse ou de baisse) : ✅ `60fbf773`, `ccb51039` v4.
  - E03-2 (taux entre V₀ et V₁, piège du dénominateur V₁) : ✅ `60fbf773`.
  - E03-3 (« le prix a doublé, triplé, été divisé par 2, par 4 » → + 100 %, + 200 %, − 50 %, − 75 %) : 🟡
    `60fbf773` (évolution dite en mots, sans valeurs).
- **Proposé** : 🟡 `60fbf773` (2 var. : en mots ; coefficient → taux signé, cf. E01-2).

### L4 — évolutions successives (1re)

- **Nos modèles** : `36abc642` (2-378, 4 var. : + puis −, − puis +, + puis +, seconde évolution inconnue),
  `8b59ca4b` (2-378, n fois le même taux), `2dec310f` (2-368, produit), `b6753dff` v3, v4 (1SPE-217).
- **Ailleurs** :
  - E04-1 (p₁ puis p₂, piège de la somme) : ✅ `36abc642`.
  - E04-2 (deux baisses du même taux) : ✅ `8b59ca4b` v2 (coefficient) ; 🟡 `36abc642` « − puis − » (le seul
    sens qui manque, réponse en taux).
  - E04-3 (choisir le produit de coefficients qui traduit l'énoncé) et E02-3 (P × 1,2² parmi P × (1 + 0,2²),
    P × 1,4…) : ❌ modèle neuf, case choix à plusieurs bonnes réponses.
  - E04-4 (**sans calcul** : après − 20 % puis + t %, le prix final est inférieur, égal ou supérieur ?
    t de 20 à 30, sachant que le réciproque de − 20 % est + 25 % ; et + t % puis − t % toujours inférieur) :
    ❌ modèle neuf, case choix à une réponse (« on ne peut pas savoir » compris).
- **Proposé** : 🔗 2-368 dans les six listes de 1re et Tle · ❌ N2 « reconnaître le calcul de deux évolutions
  successives » (2-378) · ❌ N3 « comparer au départ sans calcul » (2-378) · 🟡 `36abc642`.

### L5 — taux réciproque (1re)

- **Nos modèles** : `bbd511cb` (2-379 : hausses 25 à 900 %, baisses 20 à 90 %, arrondi à 0,1 %), `7a763528`
  (2-478, coefficient réciproque, couples 1,25/0,8, 1,6/0,625, 2/0,5…).
- **Ailleurs** :
  - E05-1 (réciproque de t % quelconque, fraction exacte) : ✅ `bbd511cb` v3 (arrondi).
  - E05-2 (+ 300 % ↔ − 75 %, + 900 % ↔ − 90 %) : ✅ `bbd511cb` v1, v2.
  - E05-3 (1/1,35 en décimal ou fraction) : ✅ `7a763528`.
  - E05-4 (coefficient réciproque en **fraction irréductible** : + 15 % → 20/23) : 🟡 `7a763528`.
  - E05-6 (couples 0,8/1,25, 0,625/1,6, 0,4/2,5 en taux signé) : ✅ `bbd511cb`, `7a763528`.
- **Proposé** : 🔗 2-478 dans les six listes de 1re et Tle · 🟡 `7a763528` (fraction irréductible).

## Ce que leur format fait et pas le nôtre

- Rien : leurs QCM se font chez nous en case choix (à plusieurs bonnes réponses pour « reconnaître le calcul »),
  leurs taux signés en saisie jugée par nos règles. « Écrire le calcul sans l'effectuer » (E02-2 en saisie) est
  repris en case choix : à confirmer en phase 0 qu'aucune forme imposée (`requiredForm`) ne ferait mieux.

## Questions de structure (pour David)

- **S1 — renvois** : 2-366 (coefficient multiplicateur) dans les sept listes ; 2-368 (produit des coefficients)
  et 2-478 (inverse des coefficients) dans les six listes de 1re et Tle. 2-365 (variation absolue) : rien.
- **S2 — points ⚙** : aucun proposé (les points de 2de couvrent tout le bloc). Hors programme : rien de neuf.
- **S3 — lot** : 3 modèles neufs (N1 calcul d'une valeur finale ou initiale, N2 calcul de deux évolutions,
  N3 comparer sans calcul) et environ 8 variations sur 6 publiés (`ccb51039`, `c4372fd8`, `1c443c35`,
  `60fbf773`, `36abc642`, `7a763528`).
