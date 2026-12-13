# Chantier `series-tspe-vecteurs` — séries « Je vérifie que j'ai compris », Vecteurs de l'espace (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-13, PR #3962 ouverte._

- **État** : 19 modèles publiés ; 20 séries écrites en prod par David, vérifiées (20 rattachées au modèle, 2 en
  Préparation, aucune série typée sans notion ni partie) ; PR #3962 (fichier avec ids) ouverte, `pr:merger` lancé ·
  **Prochaine action** : PR mergée (`gh pr view 3962`, sinon `pnpm pr:merger 3962`), puis clôture en un commit doc sur
  `main` : journal archivé dans `docs/archive/wip/`, chapitre 4 coché (20 séries) et ligne « Préparations à revoir »
  dans `terminale-spe-progress.md`, pièges au skill (page à cocher sans `vecteurs:`/`droites:` ; index `MM` laissé par
  lint-staged → `git add` du fichier ; type de commit `data` refusé) · **En attente de David** : rien · **Pièges en
  cours** : modèle de chapitre en `draft`, 0 chapitre lié · **Worktree / branche** :
  `../ubumaths-wt-series-tspe-vecteurs-fichier`, `data/series-tspe-vecteurs-fichier` (retirés par `pr:merger`).

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Se repérer et se déplacer dans l'espace : les vecteurs »**,
  `504c0704-b722-4b20-a5e0-fe361f9a8fc1`, grades `T_SPE`, statut `draft`, 6 sections (Préparation comprise).
  Chapitres de classe liés : **0**. Aucune série rattachée.
- 22 points reliés au modèle (ADR 0055) : TSPE-326, 549, 327, 334 (vecteurs, translations, combinaisons linéaires) ;
  328, 550, 329 (droites, colinéarité) ; 330, 331, 333, 335, 337, 553, 338 (plans, coplanarité, bases,
  décomposition) ; 332 (bases et repères) ; 336, 551, 552 (positions relatives) ; 339 (configurations) ; 340, 554,
  341 (approfondissements : barycentres, fonction de Leibniz). Ni démonstration ni exemple d'algorithme au BO → pas de
  série Démonstrations ni Algorithmes.
- Arbre : branche géométrie → notion « Espace » (`8f7d9107`) → sous-notions vecteurs de l'espace, colinéarité et
  alignement, coplanarité et décomposition, coordonnées, positions relatives et intersections, représentation
  paramétrique (ch. 10). Les points 340, 554, 341 sont sur la notion « Vecteurs » (`c3205350`, vecteurs du plan).

## Inventaire (prod, publiés, 2026-12-13)

30 modèles publiés rangés sous « Espace » ou tagués d'un point du chapitre, 0 brouillon. **20 retenus** (tous
`T_SPE`) : `7ce9936b`, `158e5e1a` (vecteurs) ; `d3ae0ac1`, `40ddef82`, `affceacd` (colinéarité) ; `63669e60`,
`ac94a453`, `4c19f2cb`, `d7a361ca`, `f9df1cd9`, `66685cd0` (coplanarité, bases) ; `d2ad4df0`, `d6938108`
(coordonnées) ; `a45a315b` (configurations) ; `d6d9d5f7`, `f61cd451`, `14a02a32` (positions relatives) ; `77581bce`,
`27203b17`, `e50f68d0` (barycentres, sous « Vecteurs > combinaison linéaire »).
**10 écartés, tous du ch. 10** (points TSPE-365, 366, 371, 372, 374, 566, 567, 568 : systèmes, représentations
paramétriques, positions relatives en repère) : `68b13d33`, `0027cea7`, `b9696ffd`, `833cf1f1`, `0808e518`,
`35c6fad0`, `3bace561`, `6c2e48c3`, `33be404b`, `0003deae`.
Points sans modèle publié : TSPE-326, 327 (vecteurs, combinaisons linéaires), 328 (vecteurs directeurs), 330 (direction
d'un plan). Aucun modèle de Cours (hors `d3ae0ac1`, `66685cd0`), aucune Méthode.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-tspe-vecteurs-composition.py`](questions/series-tspe-vecteurs-composition.py)
(18 séries + 2 de Préparation, modèles × quantité, à écrire, notes). Page à cocher, une fiche par série :
https://claude.ai/artifact/PjFx4y6pbJpieYuzEbdZys (capacité `db`, export de 29 modèles, page brute de
`page-a-cocher.ts` regroupée par série, script jetable dans le scratchpad).

| Partie                                | Groupe                     | Notion                               | Types                           |
| ------------------------------------- | -------------------------- | ------------------------------------ | ------------------------------- |
| Vecteurs, droites et plans            | Combinaisons linéaires     | vecteurs de l'espace                 | Cours · Applications            |
| Vecteurs, droites et plans            | Droites et colinéarité     | colinéarité et alignement            | Cours · Applications            |
| Vecteurs, droites et plans            | Plans et coplanarité       | coplanarité et décomposition         | Cours · Applications            |
| Vecteurs, droites et plans            | Alignement et coplanarité  | Espace                               | Méthodes                        |
| Vecteurs, droites et plans            | —                          | Espace                               | Bilan                           |
| Vecteurs, droites et plans            | Pour aller plus loin       | combinaison linéaire (Vecteurs)      | Problèmes (hors bilan)          |
| Bases, repères et positions relatives | Bases et décomposition     | coplanarité et décomposition         | Cours · Applications            |
| Bases, repères et positions relatives | Repères et coordonnées     | coordonnées                          | Cours · Applications            |
| Bases, repères et positions relatives | Positions relatives        | positions relatives et intersections | Cours · Méthodes · Applications |
| Bases, repères et positions relatives | Configurations de l'espace | Espace                               | Problèmes                       |
| Bases, repères et positions relatives | —                          | Espace                               | Bilan                           |

18 séries, **19 modèles à écrire** : 6 cartes (une par groupe de Cours), 6 Cours (vrai/faux, choix), 2 Applications
(vecteur directeur sur le cube, TSPE-328 ; vecteurs coplanaires sur le cube, TSPE-330), 3 Méthodes (choisir la
démarche : alignement, coplanarité, parallélisme ; ranger les étapes de « D ∈ (ABC) »), 2 Problèmes (configurations,
TSPE-339). `a45a315b` est partagé par variation : la 0 (coplanarité) en partie 1, la 1 (droite parallèle à un plan)
en partie 2. Bilans : partie 1 → 8 existants + 7 neufs (~15) ; partie 2 → 10 existants + 6 neufs (~16).
Préparation : « Calculer avec les vecteurs du plan » (4 modèles de 2de), « Coordonnées et colinéarité dans le plan »
(5 modèles de 2de).

### Questions posées à David

1. Préparation : deux séries de modèles de 2de, `niveauxPreparation: ["2"]` ? Recommandation : oui.
2. « Pour aller plus loin » : les trois modèles de barycentres sont rangés sous « Vecteurs > combinaison linéaire »
   (vecteurs du plan), pas sous « Espace ». Notion de la série = ce nœud ? Recommandation : oui.

### Réponse de David (2026-12-13)

« oui », en réponse au message qui reprenait les deux recommandations : **1. oui** (Préparation, deux séries de 2de,
`niveauxPreparation: ["2"]`) ; **2. oui** (« Pour aller plus loin » : notion = « Vecteurs > combinaison linéaire »).
Découpage et composition validés.

## Lot des modèles : phase 0 (proposée le 2026-12-13)

19 modèles neufs, en brouillon, `grades: T_SPE`, un point par modèle (codes de prod), rangés sous le nœud de leur
série (le point est sur ce nœud). Formes : **Cours** = choix, vrai/faux, et 6 cartes à retourner, chacune un modèle à
part (`courseCard`, non évaluable) ; **Méthodes** = choix **simple** de la démarche, jamais de calcul, ou étapes à
ranger ; **Applications** = choix sur la figure (bloc `solide`, cube ou pavé, comme les modèles existants) ;
**Problèmes** = cases puis choix. Chaque variation a un coup de pouce ; chaque case d'écriture mathématique, ses
erreurs prévues. Titres choisis distincts des modèles de la prod (préfixe « Cours : », « Méthode : »). Question
d'accès : personne ne lit rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Combinaisons linéaires · Cours** (nœud « vecteurs de l'espace »)

1. Carte « vecteur de l'espace (direction, sens, norme, comme dans le plan), translation de vecteur u⃗, relation de
   Chasles, combinaison linéaire a·u⃗ + b·v⃗ + c·w⃗ » — TSPE-326
2. Choix (3 var. : ABDC parallélogramme ⇔ AB⃗ = CD⃗ ; translation de u⃗ puis de v⃗ = translation de u⃗ + v⃗ ;
   lequel est une combinaison linéaire de u⃗ et v⃗ ; pièges : ordre des sommets, u⃗ − v⃗, produit de vecteurs) ×2
   — TSPE-327

**B. Droites et colinéarité** (nœud « colinéarité et alignement »)

1. Cours, carte « vecteur directeur (tout vecteur non nul colinéaire en est un), droite = un point + un vecteur
   directeur, u⃗ et v⃗ colinéaires ⇔ v⃗ = k·u⃗, A, B, C alignés ⇔ AB⃗ et AC⃗ colinéaires » — TSPE-329
2. Cours, vrai ou faux (4 var. : une droite a un seul vecteur directeur — faux ; 3u⃗ dirige la même droite que u⃗ —
   vrai ; deux droites parallèles ont des vecteurs directeurs colinéaires — vrai ; le vecteur nul est colinéaire à
   tout vecteur — vrai) ×2 — TSPE-550
3. Applications, sur le cube ou le pavé : quel vecteur dirige la droite (…) ? (choix, 3 var. : arête, diagonale de
   face, grande diagonale ; pièges : vecteur d'une autre direction, vecteur orthogonal) ×2 — TSPE-328

**C. Plans et coplanarité** (nœud « coplanarité et décomposition »)

1. Cours, carte « plan = un point + deux vecteurs non colinéaires (AM⃗ = s·u⃗ + t·v⃗), direction d'un plan, plans
   parallèles = même direction, u⃗, v⃗, w⃗ coplanaires ⇔ w⃗ = a·u⃗ + b·v⃗ (u⃗, v⃗ non colinéaires) » — TSPE-331
2. Cours, choix (4 var. : deux plans parallèles ont la même direction ; trois points définissent un plan — sauf
   s'ils sont alignés ; quatre points d'une même face sont coplanaires ; w⃗ = 2u⃗ − v⃗ ⇒ coplanaires) ×2 — TSPE-330
3. Applications, sur le cube : u⃗, v⃗, w⃗ (arêtes, diagonales de faces) sont-ils coplanaires ? (choix oui / non avec
   la raison, 3 var.) ×2 — TSPE-330

**D. Alignement et coplanarité · Méthodes** (nœud « Espace »)

1. « Quelle démarche ? » montrer que A, B, C sont alignés ; que D est dans le plan (ABC) ; que (d) est parallèle au
   plan P ; que quatre points sont coplanaires (choix simple, 4 var., une par but) ×3 — TSPE-339
2. « Montrer que D appartient au plan (ABC) avec des coordonnées : ranger les étapes » (AB⃗, AC⃗, AD⃗ ; système sur
   deux coordonnées ; résoudre ; vérifier la troisième ; conclure) (étapes à ranger, 2 var.) ×2 — TSPE-339

**E. Bases et décomposition · Cours** (nœud « coplanarité et décomposition »)

1. Carte « base d'un plan (deux vecteurs non colinéaires), base de l'espace (trois vecteurs non coplanaires),
   décomposition unique w⃗ = x·i⃗ + y·j⃗ + z·k⃗ » — TSPE-333
2. Vrai ou faux (3 var. : trois vecteurs deux à deux non colinéaires forment une base — faux ; trois vecteurs dont
   l'un est nul ne forment pas une base — vrai ; la décomposition sur une base est unique — vrai) ×2 — TSPE-553

**F. Repères et coordonnées · Cours** (nœud « coordonnées »)

1. Carte « repère (O ; i⃗, j⃗, k⃗), coordonnées d'un point (OM⃗ = x·i⃗ + y·j⃗ + z·k⃗), d'un vecteur, de AB⃗, du
   milieu » — TSPE-332
2. Choix (3 var. : coordonnées de AB⃗ — B − A, pas A − B ; du milieu — moyenne, pas demi-différence ; de l'image de A
   par la translation de u⃗ — A + u⃗) ×2 — TSPE-332

**G. Positions relatives** (nœud « positions relatives et intersections »)

1. Cours, carte « deux droites (coplanaires : sécantes ou parallèles ; non coplanaires), une droite et un plan
   (sécants, parallèles, contenue), deux plans (sécants selon une droite, parallèles) » — TSPE-336
2. Cours, vrai ou faux (4 var. : deux droites sans point commun sont parallèles — faux ; une droite et un plan sans
   point commun sont parallèles — vrai ; deux plans distincts non parallèles se coupent selon une droite — vrai ;
   deux droites parallèles à un même plan sont parallèles — faux) ×2 — TSPE-552
3. Méthodes, « quelle démarche ? » (d) parallèle à P (une droite de P parallèle à (d)) ; deux plans parallèles (deux
   droites sécantes de l'un parallèles à l'autre) ; deux droites non coplanaires (supposer un plan commun, contradiction) ;
   intersection de deux plans (deux points communs) (choix simple, 4 var.) ×3 — TSPE-551

**H. Configurations de l'espace · Problèmes** (nœud « Espace »)

1. Tétraèdre ABCD, I et J sur [AB] et [AC] (milieux ; points aux tiers) : IJ⃗ = k·BC⃗, case k, puis choix « (IJ) est
   parallèle au plan (BCD) » / sécante / contenue (2 var.) ×2 — TSPE-339
2. Cube ou pavé, points définis par des combinaisons linéaires (AI⃗ = ⅓ AB⃗ + …) : coordonnées de IJ⃗ et IK⃗ dans la
   base des arêtes (cases), puis choix « alignés / coplanaires sans être alignés / non coplanaires » (2 var.) ×2
   — TSPE-339

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → A2, B2, B3, C2, C3, D1, D2 ; partie 2 →
E2, F2, G2, G3, H1, H2.

## Lot des modèles : écriture (2026-12-13)

- Phase 0 validée par David (« oui »).
- Générateur `docs/wip/questions/series-tspe-vecteurs.py` → `scripts/questions/tspe-series-vecteurs/` : **19**
  modèles, tous `T_SPE`, brouillons. Simulation contre la prod : 19 à créer, 0 déjà en base (titres libres).
- Vérifié : `question:specs` 19/19 importables (specs vertes, tous les tirages réussis) ; créés en base locale (copie,
  scratchpad) ; page de relecture : seules alertes « sans point · sans nœud » (levées par la migration) et le bloc
  ranger de D2 non dessiné ; aperçu admin (`pnpm voir --compte admin --chrome`) de C3, H1, B3 : flèches, plan teinté,
  segment, 0 erreur de console.
- Pièges : la page à cocher ne dessine pas `vecteurs:` ni `droites:` du bloc solide (l'appli les dessine) ; une
  fraction attendue (`{{eval:1/2}}`) refuse `0,5` en « mauvaise forme » sans `acceptDecimal: true` sur la case ;
  chaîne brute Python `r'…\n\n…'` : sauts de ligne littéraux, le bloc ```choix suivant n'est plus lu (« Blank count
  mismatch ») ; `\textcolor` hors `$` refusé par `question:specs` : `$\textcolor{…}{\text{mot}}$`.
- Ordre affiché de D2 (ranger-attendus.ts) : `['4', '0', '1', '2', '3']` pour les deux variations.

## Brouillons en prod et migration de rangement (2026-12-13)

- David a créé les 19 brouillons en prod (`create-questions --publier`) : 19 créés, 0 mis à jour.
- `migration-rangement.ts` : 19 modèles « rangé », aucun refus →
  `20261213083806_questions_tspe_series_vecteurs_rangement_tags.sql`. Test `migrations-rangement-tags.test.ts` vert.
  Question d'accès : personne ne lit rien de neuf (brouillons rangés et tagués, visibles des seuls admin et prof).
- `security-auditor` : aucun finding (corps identique à la migration sœur des Limites hors ids ; en prod, les 19 en
  brouillon sans nœud ni tag).
- PR #3952 mergée. CI : un test Blockly de minutage (`tortue-telephone`, « Tout de suite pendant la pause »), sans
  lien avec la PR, rouge au premier passage, vert à la relance.
- `db:migrate` refusé (« inserted before the last migration ») : une migration plus récente d'une autre session était
  déjà en prod. `--dry-run --include-all` : la nôtre seule ; David a lancé `supabase db push --include-all`.
  Vérifié en prod : 19 modèles, 19 rangés, 19 tagués, 19 en brouillon. `publier-lot` en simulation : 19 passent.

## Fichier des séries (2026-12-13)

- Relecture des 19 brouillons : validée par David (« je valide »).
- Générateur `docs/wip/questions/series-tspe-vecteurs-fichier.py` → `scripts/series/chapitres/T_SPE-vecteurs-de-l-espace.json` :
  20 séries (18 du bloc, 2 de Préparation), 141 questions, `niveauxPreparation: ["2"]`, aucun `niveauxAcceptes`
  (tous les modèles du bloc sont de Tle spé).
- Simulation en prod avant publication : 32 refus, tous « pas publié » (19 places des neufs + 13 dans les bilans).
- Essai local : modèle « Vecteurs de l'espace (essai) » `7ec7e000…01`, chapitre `…c1` de la classe locale de Tle spé,
  Préparation du chapitre à `source_id` = celle du modèle ; 19 brouillons locaux publiés (base locale) ; 2 modèles
  absents en local retirés de la copie (d2ad4df0, 9bc52d3e). 20 enregistrées, rattachées, publiées ; relance = 0
  écriture ; vu côté prof : Préparation (2 séries), deux parties, groupes, Pour aller plus loin puis Bilan en fin de
  partie, 0 erreur de console.
- Publication des 19 par David (19/19). Simulation : 20 prêtes. Écriture en prod par David : 20 enregistrées, 20
  rattachées, 0 publication (0 chapitre lié). Vérifié en prod (lecture seule). PR #3962 ouverte.
