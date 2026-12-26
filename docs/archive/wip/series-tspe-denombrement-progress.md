# Chantier `series-tspe-denombrement` — séries « Je vérifie que j'ai compris », Dénombrement (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-13, chantier clos._

- **État** : clos. 21 modèles neufs publiés ; 21 séries écrites en prod et rattachées au modèle de chapitre
  (19 typées, 2 de Préparation) ; chapitre 2 coché dans `terminale-spe-progress.md` · **Prochaine action** :
  aucune (chapitre suivant : `/series-chapitre T_SPE`) · **En attente de David** : rien · **Pièges en cours** :
  modèle de chapitre en `draft`, 0 chapitre de classe lié (les séries seront diffusées au premier lien) ·
  **Worktree / branche** : retirés au merge.

---

## Chapitre (prod, lecture seule, 2026-12-12)

- Modèle de chapitre **« Compter sans tout énumérer : le dénombrement »**, `7fdfdb25-592f-4fc5-98c9-8ebc574e9f97`,
  grades `T_SPE`, statut `draft`. Chapitres de classe liés : **0**. Aucune série rattachée.
- 31 points reliés au modèle (ADR 0055) : TSPE-301, 540 (n-uplets, produit cartésien) ; 305 à 308, 541 à 544
  (principes, k-uplets, parties) ; 309 à 316, 545 à 547 (arrangements, factorielle, permutations, combinaisons,
  coefficients binomiaux, Pascal) ; 317 à 319 (savoir-faire) ; démonstrations 320, 321, 548 ; approfondissements
  322 (combinaisons avec répétitions), 323 à 325 (algorithmes).
- Arbre : branche « Dénombrement » → notions Principes de dénombrement, Arrangements et permutations,
  Combinaisons, Problèmes de dénombrement. TSPE-301 et 540 sont rangés sous « Cardinal et produit cartésien >
  produit cartésien ».

## Inventaire (prod, publiés, 2026-12-12)

34 modèles publiés portent un point du chapitre (tous T_SPE ; 3 aussi T_COMP). Points sans modèle : TSPE-301
(n-uplets ; `71a12f45` T_COMP le couvre), 540, 544, 547, 317, 320 (`2bae040c` calcule la somme, ne la démontre
pas). Aucun modèle de cours en partie 2, aucune Méthode hors `f796ffc0`. Voisins : `07ebdcbe` (chemins à k succès,
T_SPE), `04e65a91`, `98ce1795` (T_COMP / T_TECHNO, écartés), `ff3a3a15`, `1534a5f4` (factorielle Python, 1re spé,
écartés). Préparation : modèles de 2de (ensembles, cardinal d'une réunion, couple de A × B, arbres, urnes) ; la
1re spé n'a aucun modèle de dénombrement.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-12)

Données : [`questions/series-tspe-denombrement-composition.py`](../../wip/questions/series-tspe-denombrement-composition.py)
(19 séries + 2 de Préparation, modèles × quantité, à écrire, notes). Page à cocher, une fiche par série :
https://claude.ai/artifact/Jc4mBFM86X8rwYEVRxPmbj (capacité `db`, export de 45 modèles par
`export-question-templates.ts`, page brute de `page-a-cocher.ts` regroupée par série, script jetable dans le
scratchpad).

| Partie                       | Groupe                                       | Notion                             | Types                  |
| ---------------------------- | -------------------------------------------- | ---------------------------------- | ---------------------- |
| Principes de dénombrement    | Principes additif et multiplicatif           | principes additif et multiplicatif | Cours · Applications   |
| Principes de dénombrement    | k-uplets et parties d'un ensemble            | Principes de dénombrement          | Cours · Applications   |
| Principes de dénombrement    | —                                            | Principes de dénombrement          | Bilan                  |
| Arrangements et combinaisons | Arrangements et permutations                 | Arrangements et permutations       | Cours · Applications   |
| Arrangements et combinaisons | Combinaisons                                 | combinaisons                       | Cours · Applications   |
| Arrangements et combinaisons | Coefficients binomiaux et triangle de Pascal | Combinaisons                       | Cours · Applications   |
| Arrangements et combinaisons | Démonstrations du cours                      | Dénombrement (branche)             | Démonstrations         |
| Arrangements et combinaisons | Générer et compter avec Python               | Dénombrement (branche)             | Algorithmes            |
| Arrangements et combinaisons | —                                            | Dénombrement (branche)             | Bilan                  |
| Arrangements et combinaisons | Pour aller plus loin                         | combinaisons                       | Problèmes (hors bilan) |
| Problèmes de dénombrement    | Reconnaître les objets à dénombrer           | Problèmes de dénombrement          | Méthodes               |
| Problèmes de dénombrement    | Tirages et dénombrements                     | Problèmes de dénombrement          | Applications           |
| Problèmes de dénombrement    | Dénombrer en situation                       | Problèmes de dénombrement          | Problèmes              |
| Problèmes de dénombrement    | —                                            | Problèmes de dénombrement          | Bilan                  |

19 séries, ~145 questions (104 de l'existant, bilans compris), **21 modèles à écrire** : 4 cartes, Cours (P1 : 2,
P2 : 7), Méthodes (3), 1 démonstration (TSPE-320), Problèmes (3 : informatique, génétique, jeux). Une seule série
de Méthodes (partie 3) : c'est là qu'on choisit le modèle. Préparation : P1 Ensembles (6 modèles de 2de), P2 Arbres
et tirages (3 modèles de 2de).

### Questions posées à David

1. `niveauxAcceptes: ["T_COMP"]` pour `71a12f45` (n-uplets, seul modèle de TSPE-301) ? Recommandation : oui.
2. Démonstrations, Algorithmes et bilan de la partie 2 rangés sur la branche « Dénombrement » ? Recommandation : oui.
3. Préparation : deux séries de 2de, `niveauxPreparation: ["2"]` ? Recommandation : oui.

### Réponse de David (2026-12-12)

« Je valide », en réponse au message qui reprenait les trois recommandations : **1. oui**
(`niveauxAcceptes: ["T_COMP"]` pour `71a12f45`) ; **2. oui** (Démonstrations, Algorithmes et bilan de la partie 2
sur la branche « Dénombrement ») ; **3. oui** (Préparation P1, P2 de 2de, `niveauxPreparation: ["2"]`).

## Lot des modèles : phase 0 (proposée le 2026-12-12)

21 modèles neufs, en brouillon, `grades: T_SPE`, un point par modèle (codes de prod). Formes : **Cours** = choix,
vrai/faux, et 4 cartes à retourner, chacune un modèle à part (`courseCard`, non évaluable) ; **Méthodes** = choix
**simple** de la démarche, jamais de calcul ; **Démonstration** = étapes à compléter (cases) + étapes à ranger ;
**Problèmes** = cases. Chaque variation a un coup de pouce ; chaque case d'écriture mathématique, ses erreurs
prévues. Titres choisis distincts des modèles de la prod. Question d'accès : personne ne lit rien de neuf
(brouillons, visibles des seuls admin et prof).

**A. Principes additif et multiplicatif · Cours** (+ `71a12f45` ×3 → 6)

1. Carte « principe additif (réunion d'ensembles deux à deux disjoints) et principe multiplicatif (Card(A × B)) » — TSPE-305
2. Card(A ∪ B) = Card A + Card B : quand ? (choix ; 2 var. : énoncé général, deux ensembles donnés qui se
   chevauchent → la somme compte deux fois l'intersection) — TSPE-305
3. Produit cartésien : quels sont les éléments de A × B (couples (a ; b), a ∈ A, b ∈ B ; pièges : ensembles
   {a ; b}, couples dans le mauvais ordre) et combien y en a-t-il (choix, 2 var.) — TSPE-540 (rangé sous
   « produit cartésien », nœud du point)

**B. k-uplets et parties d'un ensemble · Cours** (+ `3ebbca97` ×3 → 5)

1. Carte « nombre de k-uplets d'un ensemble à n éléments : nᵏ ; nombre de parties : 2ⁿ » — TSPE-307
2. Compter les parties d'un ensemble à n éléments : à quoi les associer ? (choix, 3 var. : mots binaires de
   longueur n, chemins d'un arbre à n niveaux, issues de n épreuves de Bernoulli) — TSPE-544

**C. Arrangements et permutations · Cours** (3 → ~4)

1. Carte « n! ; k-uplets d'éléments distincts : n(n − 1)…(n − k + 1) = n!/(n − k)! ; permutations : n! » — TSPE-309
2. Nombre de k-uplets d'éléments distincts d'un ensemble à n éléments : la bonne formule (pièges nᵏ, (n choose k),
   k!) (choix, 2 var. : forme produit, forme factorielles) — TSPE-309
3. Permutation : ce qu'elle est, combien il y en a, pourquoi 0! = 1 (choix, 3 var.) ×2 — TSPE-311

**D. Combinaisons · Cours** (3 → ~5)

1. Carte « combinaison de k éléments = partie à k éléments ; (n choose k) = n(n − 1)…(n − k + 1)/k! =
   n!/((n − k)! k!) » — TSPE-312
2. Vrai ou faux : l'ordre compte-t-il ? {a ; b} = {b ; a}, (a ; b) ≠ (b ; a), une main de cartes est une
   combinaison (3 var.) ×2 — TSPE-312
3. Représenter une combinaison : mot de n lettres avec k lettres A ; chemin du quadrillage avec k pas vers la
   droite (choix, 2 var.) ×2 — TSPE-545

**E. Coefficients binomiaux et triangle de Pascal · Cours** (+ `4dcbae71` → 4)

1. Carte « (n choose 0), (n choose 1), (n choose 2), symétrie, relation de Pascal, triangle de Pascal » —
   TSPE-547 (point sans modèle)
2. Relation de Pascal : laquelle est juste (pièges : produit, indices décalés) ; quelle case du triangle elle
   donne (choix, 2 var.) — TSPE-316
3. Symétrie : (n choose k) est égal à… ; pourquoi (choisir k éléments, c'est laisser les n − k autres) (choix,
   2 var.) — TSPE-315

**F. Démonstrations du cours** (+ `185496e9` ×4, `3ca56be0` ×4 → 12)

1. Démontrer par dénombrement que la somme des (n choose k), k de 0 à n, vaut 2ⁿ : compter les parties de E selon
   leur nombre d'éléments (3 var. d'étapes à compléter, cases ; 1 var. d'étapes à ranger) ×4 — TSPE-320

**G. Reconnaître les objets à dénombrer · Méthodes** (+ `f796ffc0` ×3 → 9)

1. « Au moins un » : par quoi passer ? (compter le contraire « aucun », le retirer du total) (choix simple,
   3 var. : comité, code, main) ×2 — TSPE-318
2. « Exactement k de ceci et le reste de cela » : quel calcul ? produit de deux combinaisons (pièges : somme,
   une seule combinaison, nᵏ) (choix simple, 2 var.) ×2 — TSPE-318
3. Quelle représentation pour ce problème ? arbre (choix successifs), tableau à double entrée (deux critères),
   diagramme (ensembles qui se chevauchent) (choix simple, 3 var.) ×2 — TSPE-317

**H. Dénombrer en situation · Problèmes** (+ `c3f70ab6` ×3 → 6)

1. Informatique : nombre d'octets (2⁸), de mots de passe de k caractères, de ceux qui contiennent au moins un
   chiffre (case, 3 var.) — TSPE-319
2. Génétique : codons (4³ = 64), séquences de n bases qui commencent par une base imposée (case, 2 var.) — TSPE-319
3. Jeux : tournoi à n équipes, matchs aller simple (n choose 2) et aller-retour n(n − 1) ; mains de 5 cartes avec
   exactement une paire de rois (case, 3 var.) — TSPE-319

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → A2, A3, B2 ; partie 2 → C2, C3, D2,
D3, E2, E3 ; partie 3 → G1, G2, G3, H1, H2, H3.

## Lot des modèles : écriture (2026-12-12)

- Phase 0 validée par David (« je valide »), A3 sur TSPE-540 compris.
- Générateur `docs/wip/questions/series-tspe-denombrement.py` → `scripts/questions/tspe-series-denombrement/` :
  **21** modèles, tous `T_SPE`, brouillons. Titres vérifiés absents de la prod.
- Écarts à la phase 0 : F1 v0 demande la borne de la somme ($\sum_{k=0}^{?}$) au lieu de « nombre de parties à
  k éléments » : la case $\binom{n}{k}$ refusait l'écriture $\frac{n!}{k!(n-k)!}$ (aucune équivalence symbolique
  entre les deux), ce qui aurait compté faux une bonne réponse. F1 v2 vérifie l'égalité sur $n=4$.
  Les Problèmes (H) et F1 ont `espaces : désactivé`, comme les modèles publiés du chapitre ; une puissance non
  calculée ($2^8$) est refusée en forme (spec `bad_form`), comme `dfb727cd`.
- Rangement : nœuds des points relevés dans l'arbre en prod ; A3 sous « Ensembles > Cardinal et produit
  cartésien > produit cartésien » (nœud de TSPE-540), F1 et B2 sous « parties d'un ensemble », G et H sous
  « Problèmes de dénombrement ».
- Vérifié : `question:specs` 21/21 verts ; `create-questions` en simulation contre la prod : 21 à créer ; créés en
  base locale (copie, scratchpad) ; page de relecture lue en entier : seules alertes « sans point · sans nœud »
  (levées par la migration) et le bloc ranger de F1 non dessiné ; aperçu admin de F1 (`pnpm voir`) : case dans la
  borne de la somme, 0 erreur de console.
- Pièges : `0!=1` s'affiche « 0 ≠ 1 » → écrire `0!\,=1` ; `\'` des chaînes brutes affiché tel quel par la page de
  relecture → remplacé par `'` à l'écriture ; un mot binaire dans `$…$` s'affiche groupé comme un nombre (« 01 010 »)
  → hors des `$`.

## Brouillons en prod et migration de rangement (2026-12-12)

- David a créé les 21 brouillons en prod (`create-questions --publier`) : 21 créés, 0 mis à jour.
- `migration-rangement.ts` : 21 modèles « rangé », aucun refus →
  `20261212223918_questions_tspe_series_denombrement_rangement_tags.sql`. Test `migrations-rangement-tags.test.ts`
  vert. Question d'accès : personne ne lit rien de neuf (brouillons rangés et tagués, visibles des seuls admin et prof).
- PR #3918 mergée (CI verte). `security-auditor` : aucun finding bloquant (même forme que la migration sœur, 21 ids,
  aucun accès changé, rollback juste).
- `db:migrate` par David (2026-12-12) : seule notre migration appliquée. Vérifié en prod : 21 modèles, 21 rangés,
  21 tagués, 21 en brouillon. `publier-lot` en simulation : 21 passent le contrôle.
- Relecture validée par David (2026-12-13, « je valide »).

## Fichier des séries (2026-12-13)

- Générateur `docs/wip/questions/series-tspe-denombrement-fichier.py` (composition + ids lus en prod, MCP lecture
  seule) → `scripts/series/chapitres/T_SPE-denombrement.json` : 21 séries (dont 2 de Préparation), 162 questions,
  `niveauxAcceptes: ["T_COMP"]`, `niveauxPreparation: ["2"]`. Le script vérifie qu'aucun bilan ne reprend un modèle
  d'une série Algorithmes ou Démonstrations.
- « Term Spé · Pour aller plus loin · Problèmes » existe déjà en prod (chapitre des Suites) : la nôtre s'appelle
  « Term Spé · Arrangements et combinaisons · Pour aller plus loin · Problèmes ».
- Simulation contre la prod : seuls refus, les 21 neufs encore en brouillon.
- Essai local (copie sans ids ; modèle « Dénombrement (essai) » `98e999ca…`, avec sa section Préparation, lié à un
  chapitre de la classe locale de Tle spé ; 21 brouillons locaux publiés ; 7 modèles absents en local retirés de la
  copie : `71a12f45`, `42ff780b`, `176ccc33`, `dd401ba7`, `c3f70ab6`, `52796a6c`, `6ddd7dfc`) : 21 enregistrées,
  rattachées, publiées ; relance = 0 écriture ; vu côté prof (`pnpm voir --compte prof --chrome`, téléphone et
  ordi) : Préparation (2 séries), trois parties, groupes, bilans en fin de partie, 0 erreur de console.
- Publication du lot par David (`publier-lot --publier`) : 21/21 publiés. Simulation relancée : 21 séries prêtes,
  0 refus.
- Écriture en prod par David (`creer-series-chapitre --publier`) : 21 enregistrées, 21 rattachées, 0 publication
  (0 chapitre lié). Vérifié en prod (lecture seule) : 21 rattachements ; 19 séries typées (Cours ×5,
  Applications ×6, Méthodes, Démonstrations, Algorithmes, Problèmes ×2, Bilan ×3), toutes avec notion et partie ;
  2 séries de Préparation dans leur section.
- Clôture : skill `series-chapitre` (titre des « Pour aller plus loin » avec la partie), journal d'année (chapitre 2
  coché, ligne « Préparations à revoir »), journal archivé.

## Journal

- 2026-12-12 : chapitre retrouvé, 31 points relevés, 45 modèles exportés et lus variation par variation ;
  découpage et composition publiés sur une seule page.
- 2026-12-12 : découpage et composition validés par David en une fois ; phase 0 du lot des 21 modèles proposée.
- 2026-12-12 : phase 0 validée ; worktree ouvert ; 21 modèles écrits, simulés, essayés en local.
- 2026-12-12 : 21 brouillons créés en prod par David ; migration de rangement écrite, test vert.
- 2026-12-12 : PR #3918 mergée (CI verte) ; fichier des séries généré, simulé (seuls refus : brouillons non publiés).
- 2026-12-12 : migration jouée par David, 21/21 rangés et tagués ; relecture demandée.
- 2026-12-13 : relecture validée ; fichier des séries simulé et essayé en local ; publication du lot demandée.
- 2026-12-13 : lot publié, 21 séries écrites et vérifiées en prod ; chantier clos.
