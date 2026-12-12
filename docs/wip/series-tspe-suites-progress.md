# Chantier `series-tspe-suites` — séries « Je vérifie que j'ai compris », Récurrence et limites de suites (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-12, phase 0 du lot proposée._

- **État** : découpage + composition **validés** ; phase 0 du lot des 24 modèles **proposée** (section ci-dessous) ·
  **Prochaine action** : après le go, worktree `series-tspe-suites`, gros lot (fichier `questions/`), simulation,
  essai local, brouillons créés en prod par David · **En attente de David** : validation 3 (phase 0 du lot) ·
  **Pièges en cours** : modèle de chapitre en `draft`, 0 chapitre lié ; Préparation : outil manquant n° 121 ;
  `niveauxAcceptes: ["T_COMP"]` · **Worktree / branche** : aucun (journal sur `main`).
  Page : https://claude.ai/artifact/DoTBfV6UCWu3NEY3zQdQm4

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Prouver pas à pas, prédire à l'infini : récurrence et limites de suites »**,
  `fa176f0d-28a1-41d5-afbb-7d201e75b371`, grades `T_SPE`, statut `draft`. Chapitres de classe liés : **0**. Aucune
  série rattachée.
- Nom court du niveau : « Term Spé ».
- Points (répartition du journal d'année) : rubrique Suites du BO sauf TSPE-391 (ch. 3), plus TSPE-304 et TSPE-302.
  Contenus 378, 569, 379, 380, 381, 570, 382, 383, 384 ; capacités 385, 386, 387 ; démonstrations 388, 389, 390 ;
  algorithmes 392, 393 ; approfondissements 394, 395, 396, 571. Aucun point « listes Python » en T_SPE.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-12)

Données : [`questions/series-tspe-suites-composition.py`](questions/series-tspe-suites-composition.py) (21 séries,
modèles × quantité, à écrire, notes). Page à cocher (fiches de la prod rangées par série, capacité `db`) :
https://claude.ai/artifact/DoTBfV6UCWu3NEY3zQdQm4. Script d'assemblage jetable dans le scratchpad (page brute de
`page-a-cocher.ts` sur l'export de 47 modèles, fiches réordonnées et retitrées « S*n* groupe · type ×*q* »).

| Partie                      | Groupe                       | Notion                     | Types                  |
| --------------------------- | ---------------------------- | -------------------------- | ---------------------- |
| Raisonnement par récurrence | Principe de récurrence       | structure d'une récurrence | Cours · Méthodes       |
| Raisonnement par récurrence | Récurrence et suites         | structure d'une récurrence | Applications           |
| Raisonnement par récurrence | —                            | structure d'une récurrence | Bilan                  |
| Limites de suites           | Définition d'une limite      | définition                 | Cours · Applications   |
| Limites de suites           | Opérations                   | opérations                 | Cours · Applications   |
| Limites de suites           | Suites géométriques          | suites géométriques        | Cours · Applications   |
| Limites de suites           | Comparaison et encadrement   | comparaison et encadrement | Cours · Applications   |
| Limites de suites           | Convergence monotone         | convergence monotone       | Cours · Applications   |
| Limites de suites           | Choisir une méthode          | Limites de suites          | Méthodes               |
| Limites de suites           | Limites de suites            | Limites de suites          | Démonstrations         |
| Limites de suites           | Seuils et valeurs approchées | aucune                     | Algorithmes            |
| Limites de suites           | Phénomènes d'évolution       | aucune                     | Problèmes              |
| Limites de suites           | —                            | aucune                     | Bilan 1 · Bilan 2      |
| Limites de suites           | Pour aller plus loin         | aucune                     | Problèmes (hors bilan) |

21 séries, 125 questions tirées de l'existant (bilans compris), **24 modèles à écrire** (Cours : cartes et
choix ; toutes les Méthodes ; 2 Applications de récurrence ; 1 de convergence monotone ; 2 Problèmes).

### Préparation (proposée)

Séries de 1re spé : Sens de variation · Applications ; Notion de limite · Cours ; Géométriques · Terme général ·
Applications ; Géométriques · Somme des termes · Applications ; Seuil · Algorithmes. Outil manquant n° 121.

### Questions posées à David

1. Modèles tagués d'un point du ch. 3 (TSPE-402, 577, 578, 579 : opérations, gendarmes, forme indéterminée) pris
   **aussi** dans les Applications du ch. 1 (S8, S12), répartition des points inchangée ? Recommandation : oui.
2. `niveauxAcceptes: T_COMP` pour `22d00398`, `9105f61f`, `f8b8ca36` ? Recommandation : oui.
3. La liste de Préparation convient-elle ?

### Réponse de David (2026-12-12)

« Je valide », en réponse à la question qui reprenait les trois recommandations : **1. oui** (modèles tagués ch. 3
pris aussi en S8, S12, répartition inchangée) ; **2. oui** (`niveauxAcceptes: ["T_COMP"]`) ; **3. Préparation
telle que proposée** (en attente de l'outil n° 121).

### Écartés

`f1963ef2` (ln, ch. 7), `0fb97bb9` (croissances comparées, ch. 3), `2e10cd76` (moyenne d'une suite
arithmético-géométrique), `d3cf8005` (négation, logique générale ; la négation est vérifiée sur la définition de la
limite), modèles de 1re spé (Préparation), `ba3ddc52` (redondant), suites uₙ₊₁ = f(uₙ) et ℓ = f(ℓ) (ch. 6).

## Lot des modèles : phase 0 (proposée le 2026-12-12)

24 modèles neufs, en brouillon, `grades: T_SPE`, un point par modèle (codes de prod). Formes : **Cours** = choix,
vrai/faux, petite case, et 6 cartes à retourner, chacune un modèle à part (`courseCard`, non évaluable) ;
**Méthodes** = choix **simple** de la démarche ou étapes à ranger, jamais de calcul ; **Applications / Problèmes** =
cases. Chaque variation a un coup de pouce ; chaque case d'écriture mathématique a ses erreurs prévues. Titres
choisis distincts des modèles de la prod. Question d'accès : personne ne lit rien de neuf (brouillons, visibles
des seuls admin et prof).

**A. Principe de récurrence · Cours** (+ `618d795c` ×3 → ~7)

1. Carte « énonce le principe de récurrence » (initialisation, hérédité, conclusion) — TSPE-304
2. Initialiser au bon rang : « pour tout n ⩾ 3 » → vérifier P(3) (choix, 3 var. : n ⩾ 0, 1, 3) — TSPE-304
3. Vrai ou faux : « l'hérédité seule suffit », « vérifier P(0), P(1), P(2) suffit », « dans l'hérédité, on suppose
   P(n) vraie pour tout n » (3 var.) — TSPE-304

**B. Principe de récurrence · Méthodes** (3 × 2 → 6)

1. Récurrence ou pas ? suite récurrente → récurrence ; uₙ en fonction de n → calcul direct ; « il existe n » → un
   exemple (choix, 3 var.) — TSPE-304
2. Ranger les étapes : énoncer P(n), initialisation, hérédité, conclusion (2 var. : rang 0, rang n₀) — TSPE-304
3. Hérédité d'une inégalité avec uₖ₊₁ = f(uₖ) : partir de l'hypothèse et appliquer f croissante, jamais de la
   conclusion (choix, 3 var.) — TSPE-386

**C. Récurrence et suites · Applications** (+ `535f9f8e` ×2, `d1aee0b9` ×3 → ~7)

1. Divisibilité : compléter 4ᵏ⁺¹ − 1 = 4(4ᵏ − 1) + … (case, 3 var. : 4ⁿ − 1, 7ⁿ − 1, 5ⁿ − 1) — TSPE-304
2. Somme au rang k + 1 à partir de l'hypothèse : 1 + 3 + … + (2n − 1) = n², 1 + 2 + … + n = n(n + 1)/2 (case,
   2 var.) — TSPE-304

**D. Définition d'une limite · Cours** (+ `5063e393` ×2 → ~7)

1. Carte « définition de (uₙ) tend vers +∞ (et −∞) » — TSPE-378
2. Carte « définition de (uₙ) converge vers ℓ » — TSPE-380
3. Reconnaître « tend vers +∞ / −∞ » parmi des pièges (« un terme », « à partir du rang 0 », « certains termes »)
   (choix, 2 var.) — TSPE-378
4. Reconnaître « converge vers ℓ » parmi des pièges (intervalle fermé fixé, « un terme », « tous les termes dès le
   début ») (choix, 2 var.) — TSPE-380
5. Négation : « (uₙ) ne tend pas vers +∞ » ⟺ « il existe A tel que, pour tout N, un terme d'indice n ⩾ N est sous
   A » (choix, 2 var.) — TSPE-302

**E. Opérations · Cours** (+ `07bce646` ×5 → 6)

1. Carte « les quatre formes indéterminées » (∞ − ∞, 0 × ∞, ∞/∞, 0/0) — TSPE-382

**F. Suites géométriques · Cours** (+ `22d00398` ×2, `9105f61f` → ~5)

1. Carte « comportement de (qⁿ) selon q » (q > 1, q = 1, −1 < q < 1, q ⩽ −1) — TSPE-383
2. Pour quelles valeurs de q (qⁿ) converge, tend vers 0, n'a pas de limite ? q réel quelconque, négatifs compris
   (choix, 3 var.) — TSPE-383

**G. Comparaison et encadrement · Cours** (+ 3 modèles ×2 → 7)

1. Carte « théorèmes de comparaison (+∞, −∞) et théorème des gendarmes » — TSPE-381

**H. Convergence monotone · Cours** (+ `2bf6edc7` ×3, `b59fe450` ×2 → 6)

1. Carte « croissante majorée (décroissante minorée) → converge ; croissante non majorée → +∞ » — TSPE-384

**I. Convergence monotone · Applications** (+ `7830c983` ×2, `d1aee0b9` ×2 → ~5)

1. Encadrer la limite : (uₙ) croissante, u₀ = a, majorée par M → a ⩽ ℓ ⩽ M (deux cases ; 3 var. : croissante
   majorée, décroissante minorée, encadrement donné par récurrence) — TSPE-384

**J. Choisir une méthode · Méthodes** (+ `b408ace2` ×3 → ~9)

1. Quelle méthode pour cette limite ? opérations ; forme indéterminée → terme prépondérant ; (−1)ⁿ, cos n →
   encadrer ; minoration → comparaison ; a·qⁿ + b → limite de qⁿ ; récurrente sans forme explicite → monotone et
   bornée (choix simple, 6 var.) ×3 — TSPE-385
2. Montrer qu'une suite récurrente converge : ranger les étapes (bornée par récurrence, monotone, théorème,
   conclusion) — TSPE-385
3. Montrer qu'une suite tend vers +∞ : que chercher ? minoration par une suite qui tend vers +∞, croissante non
   majorée, qⁿ avec q > 1 (choix, 3 var.) ×2 — TSPE-385

**K. Phénomènes d'évolution · Problèmes** (+ `651907b3` ×3, `9f14d672`, `81ff485d` ×2 → ~8)

1. Interpréter une limite : population uₙ = u₀·qⁿ (+ apport) ; disparaît, se stabilise, explose ? (choix + case,
   3 var.) — TSPE-387
2. Somme géométrique en situation : distance totale d'une balle qui rebondit, total de versements qui diminuent ;
   limite de la somme (case, 2 var.) — TSPE-387

Bilans : chaque neuf évaluable (toutes les cartes exclues) y entre une fois, comme prévu dans la composition.

## Journal

- 2026-12-12 : chapitre retrouvé, points relevés, inventaire (47 modèles exportés et lus variation par variation),
  découpage et composition publiés sur une seule page.
- 2026-12-12 : découpage et composition validés par David en une fois.
- 2026-12-12 : phase 0 du lot des 24 modèles proposée (validation 3).
