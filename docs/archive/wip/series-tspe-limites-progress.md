# Chantier `series-tspe-limites` — séries « Je vérifie que j'ai compris », Limites de fonctions (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-13, chantier clos._

- **État** : clos. 16 modèles neufs publiés ; 23 séries écrites en prod et rattachées au modèle de chapitre (21
  typées, 2 de Préparation) ; chapitre 3 coché dans `terminale-spe-progress.md` · **Prochaine action** : aucune
  (chapitre suivant : `/series-chapitre T_SPE`) · **En attente de David** : rien · **Pièges en cours** : modèle de
  chapitre en `draft`, 0 chapitre de classe lié (les séries seront diffusées au premier lien) · **Worktree /
  branche** : retirés au merge.

---

## Chapitre (prod, lecture seule, 2026-12-13)

- Modèle de chapitre **« Décrire le comportement aux bords : les limites de fonctions »**,
  `d3215410-a01f-49f6-9202-212a62113067`, grades `T_SPE`, statut `draft`, 6 sections (Préparation comprise).
  Chapitres de classe liés : **0**. Aucune série rattachée.
- 24 points reliés au modèle (ADR 0055) : TSPE-397, 572, 573, 398 (limites, asymptote) ; 399, 574, 575 (fonctions de
  référence) ; 400, 401 (comparaison, opérations) ; 402, 576 à 579 (suites) ; 403, 580 à 583 (fonctions) ; 404
  (asymptote ↔ limite) ; 391, 405 (démonstrations) ; 406, 584 (approfondissements : asymptotes obliques, branches
  infinies). Pas d'exemple d'algorithme au BO → pas de série Algorithmes.
- Arbre : branche « Fonctions » → notion « Limites de fonctions » (`e6e7e3e3`) → sous-notions limite en un point,
  opérations, formes indéterminées, comparaison et encadrement, croissances comparées, asymptotes, limites usuelles.
  Les points de suites (402, 576 à 579) sont sous « Suites > Limites de suites ».

## Inventaire (prod, publiés, 2026-12-13)

30 modèles publiés rangés dans la notion ou tagués d'un point du chapitre. Points sans modèle publié : TSPE-573
(limite en un point), 398 (asymptote), 399, 574, 575 (fonctions de référence ; les cinq « Cours : limites de la
fonction … » de Tle complémentaire les couvrent). Aucun modèle de cours sur les définitions, les opérations (hors
`f6415cb9`), les croissances comparées ; aucune Méthode. Déjà dans les séries du ch. 1 (suites) : `3d7d1d25`,
`94e4d691`, `c611f92b`, `98ba277c`, `ab0f98c4` (écartés). Ch. 7 (ln) : `2cef3442`, `f68e6a98`, `e49adb14` (écartés).
`ec040806` (quantité conjuguée) n'a pas de point. `04ec9518`, `806c10f4`, `d6eaa761` portent TSPE-415 (ch. 5) mais
sont rangés ici.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-13)

Données : [`questions/series-tspe-limites-composition.py`](../../wip/questions/series-tspe-limites-composition.py)
(21 séries + 2 de Préparation, modèles × quantité, à écrire, notes). Page à cocher, une fiche par série :
https://claude.ai/artifact/TuEJYpMCru6PrF7hBty8rG (capacité `db`, export de 41 modèles par
`export-question-templates.ts`, page brute de `page-a-cocher.ts` regroupée par série, script jetable dans le
scratchpad).

| Partie                | Groupe                             | Notion                     | Types                   |
| --------------------- | ---------------------------------- | -------------------------- | ----------------------- |
| Limites et asymptotes | Limite en l'infini                 | Limites de fonctions       | Cours · Applications    |
| Limites et asymptotes | Limite en un point                 | limite en un point         | Cours · Applications    |
| Limites et asymptotes | Asymptotes                         | asymptotes                 | Cours · Applications    |
| Limites et asymptotes | —                                  | Limites de fonctions       | Bilan                   |
| Limites et asymptotes | Pour aller plus loin               | asymptotes                 | Problèmes (hors bilan)  |
| Calculer une limite   | Limites des fonctions de référence | limites usuelles           | Cours · Applications    |
| Calculer une limite   | Opérations sur les limites         | opérations                 | Cours · Applications    |
| Calculer une limite   | Formes indéterminées               | formes indéterminées       | Méthodes · Applications |
| Calculer une limite   | Limites par comparaison            | comparaison et encadrement | Cours · Applications    |
| Calculer une limite   | Croissances comparées              | croissances comparées      | Cours · Applications    |
| Calculer une limite   | Limites de l'exponentielle         | croissances comparées      | Démonstrations          |
| Calculer une limite   | Comportement à long terme          | Limites de fonctions       | Problèmes               |
| Calculer une limite   | —                                  | Limites de fonctions       | Bilan                   |

21 séries, **16 modèles à écrire** : 7 cartes (une par groupe de Cours), 5 Cours (vrai/faux, choix), 3 Méthodes
(une seule série de Méthodes : choisir la méthode face à une forme indéterminée), 2 Problèmes (logistique, chute avec
frottements). Bilans : partie 1 → 5 existants + 3 neufs ; partie 2 → 12 existants + 7 neufs (~19, un seul bilan).
Préparation : « Fonctions de référence » (4 modèles de 2de), « Calculer avec l'exponentielle » (5 modèles de 1re spé).

### Questions posées à David

1. `niveauxAcceptes: ["T_COMP"]` pour les cinq « Cours : limites de la fonction … » et `c7aa6bcf` (limites en
   contexte) ? Recommandation : oui.
2. « Pour aller plus loin » : `6248e597` (branches infinies) a une variation sur 4 avec ln, vu au ch. 7. Le garder ×2 ?
   Recommandation : oui.
3. Préparation : deux séries, `niveauxPreparation: ["2", "1_SPE"]` ? Recommandation : oui.

### Réponse de David (2026-12-13)

« oui », en réponse au message qui reprenait les trois recommandations : **1. oui** (`niveauxAcceptes: ["T_COMP"]`
pour les cinq cours de Tle complémentaire et `c7aa6bcf`) ; **2. oui** (`6248e597` ×2 dans « Pour aller plus loin ») ;
**3. oui** (Préparation, `niveauxPreparation: ["2", "1_SPE"]`). Découpage et composition validés.

## Lot des modèles : phase 0 (proposée le 2026-12-13)

16 modèles neufs, en brouillon, `grades: T_SPE`, un point par modèle (codes de prod), rangés sous le nœud de leur
série (le point est sur ce nœud ou sur sa notion). Formes : **Cours** = choix, vrai/faux, et 7 cartes à retourner,
chacune un modèle à part (`courseCard`, non évaluable) ; **Méthodes** = choix **simple** de la démarche, jamais de
calcul, ou étapes à ranger ; **Problèmes** = cases. Chaque variation a un coup de pouce ; chaque case d'écriture
mathématique, ses erreurs prévues. Titres choisis distincts des modèles de la prod. Question d'accès : personne ne lit
rien de neuf (brouillons, visibles des seuls admin et prof).

**A. Limite en l'infini · Cours** (nœud « Limites de fonctions »)

1. Carte « limite finie ℓ, +∞, −∞ d'une fonction en +∞ et en −∞ (f(x) aussi proche de ℓ, aussi grand qu'on veut,
   dès que x est assez grand) ; limite ℓ ⇒ asymptote y = ℓ » — TSPE-397
2. Vrai ou faux (3 var. : une fonction croissante sur ℝ tend forcément vers +∞ — faux ; une fonction peut n'avoir
   aucune limite en +∞, x ↦ cos x — vrai ; une courbe peut couper son asymptote horizontale — vrai) ×2 — TSPE-572

**B. Limite en un point · Cours** (nœud « limite en un point »)

1. Carte « limite en a, à gauche (x → a, x < a) et à droite (x → a, x > a) ; limite infinie en a ⇒ asymptote
   x = a » — TSPE-573
2. Vrai ou faux (3 var. : « x → a, x > a » se lit « à droite » ; limites à gauche et à droite différentes ⇒ pas de
   limite en a ; 1/x a une limite en 0 — faux) ×2 — TSPE-573

**C. Asymptotes · Cours** (nœud « asymptotes »)

1. Carte « asymptote horizontale y = b ⇔ limite b en +∞ ou −∞ ; asymptote verticale x = a ⇔ limite infinie en a »
   — TSPE-398
2. Choix (2 var. : lim f = +∞ quand x → 2 ⇒ asymptote x = 2 ; lim f = 3 en +∞ ⇒ asymptote y = 3 ; pièges : axes
   inversés, « pas d'asymptote », x = 3) ×2 — TSPE-398

**D. Limites des fonctions de référence · Cours** (nœud « limites usuelles »)

1. Carte « limites de xⁿ (n pair, n impair) en ±∞, de 1/xⁿ en ±∞ et en 0, de √x en +∞, de eˣ en ±∞ » — TSPE-403
   (TSPE-399 est sur le nœud « opérations » : il refuserait le rangement sous « limites usuelles »)

**E. Opérations sur les limites · Cours** (nœud « opérations »)

1. Carte « limites d'une somme, d'un produit, d'un quotient ; formes indéterminées ∞ − ∞, 0 × ∞, ∞/∞, 0/0 » — TSPE-401

**F. Formes indéterminées · Méthodes** (nœud « formes indéterminées »)

1. « Face à cette limite, quelle méthode ? » opérations directes, factoriser par le terme prépondérant, croissances
   comparées, encadrement, quantité conjuguée (choix simple, 5 var., une par méthode) ×3 — TSPE-583
2. « Terme prépondérant : par quoi factoriser ? » polynôme (le plus haut degré), quotient de polynômes (en haut et en
   bas), somme avec eˣ (eˣ) (choix simple, 3 var.) ×2 — TSPE-583
3. « Encadrement : ranger les étapes » partir de −1 ≤ cos x ≤ 1 (ou sin x), multiplier ou diviser par une quantité
   positive, conclure par les gendarmes (étapes à ranger, 2 var.) ×2 — TSPE-582

**G. Limites par comparaison · Cours** (nœud « comparaison et encadrement »)

1. Carte « théorèmes de comparaison (f ≥ g et g → +∞ ⇒ f → +∞ ; f ≤ g et g → −∞ ⇒ f → −∞) et théorème des
   gendarmes, pour les fonctions » — TSPE-400

**H. Croissances comparées · Cours** (nœud « croissances comparées »)

1. Carte « eˣ/xⁿ → +∞ en +∞ ; xⁿe⁻ˣ → 0 en +∞ ; xⁿeˣ → 0 en −∞ : l'exponentielle l'emporte » — TSPE-405
2. Choix (3 var. : limite de xⁿ/eˣ en +∞, de xeˣ en −∞, de eˣ/x en +∞ ; pièges : forme indéterminée, +∞ ↔ 0) ×2
   — TSPE-580

**I. Comportement à long terme · Problèmes** (nœud « Limites de fonctions »)

1. Population logistique N(t) = a/(1 + b e^(−kt)) : limite en +∞, et à quoi elle correspond (capacité du milieu)
   (case, 2 var.) — TSPE-581
2. Chute avec frottements v(t) = V(1 − e^(−kt)) : vitesse limite (case), et ce que dit l'asymptote y = V (choix)
   (2 var.) — TSPE-581

Bilans : chaque neuf évaluable (cartes exclues) y entre une fois : partie 1 → A2, B2, C2 ; partie 2 → F1, F2, F3, H2,
I1, I2 (6 ; la composition disait 7 : l'écart vient de ce que D et E n'ont qu'une carte).

## Lot des modèles : écriture (2026-12-13)

- Phase 0 validée par David (« oui »).
- Générateur `docs/wip/questions/series-tspe-limites.py` → `scripts/questions/tspe-series-limites/` : **16** modèles,
  tous `T_SPE`, brouillons. Titres vérifiés absents de la prod (simulation : 16 à créer).
- Vérifié : `question:specs` 16/16 importables (toutes les specs vertes, tous les tirages réussis) ; créés en base
  locale (copie, scratchpad) ; page de relecture lue en entier : seules alertes « sans point · sans nœud » (levées par
  la migration) et le bloc ranger de F3 non dessiné ; aperçu admin de F3 (`pnpm voir --compte admin --chrome`) :
  étapes à ranger, formules rendues, 0 erreur de console.
- Écarts à la phase 0 : I2 v0, une bille lâchée dans l'huile (cm/s) au lieu du parachutiste (vitesse nulle à
  l'ouverture, invraisemblable).
- Pièges : message d'erreur prévu `$t=0$` réécrit `$t = 0$` (recopier la forme de `question:specs`) ; texte de
  correction d'un vrai/faux sans « Vrai. » / « Faux. » en tête (`{{solution:html}}` l'affiche déjà) ; ordre affiché de
  F3 `['3', '0', '1', '2']` (ranger-attendus.ts).

## Brouillons en prod et migration de rangement (2026-12-13)

- David a créé les 16 brouillons en prod (`create-questions --publier`) : 16 créés, 0 mis à jour.
- `migration-rangement.ts` : 16 modèles « rangé », aucun refus →
  `20261213001713_questions_tspe_series_limites_rangement_tags.sql`. Test `migrations-rangement-tags.test.ts` vert.
  Question d'accès : personne ne lit rien de neuf (brouillons rangés et tagués, visibles des seuls admin et prof).
- `security-auditor` : aucun finding bloquant (aucune policy, aucun grant, seuls les 16 ids, corps identique à la
  migration sœur du Dénombrement, rollback juste ; en prod, les 16 sont en brouillon sans nœud ni tag).
- PR #3933 mergée (CI verte).
- `db:migrate` par David (2026-12-13) : notre migration et celle de la trigonométrie de 1re spé (autre chantier).
  Vérifié en prod : 16 modèles, 16 rangés, 16 tagués, 16 en brouillon. `publier-lot` en simulation : 16 passent.
- Relecture validée par David (2026-12-13, « je valide »).

## Fichier des séries (2026-12-13)

- Générateur `docs/wip/questions/series-tspe-limites-fichier.py` (composition + ids lus en prod, MCP lecture seule) →
  `scripts/series/chapitres/T_SPE-limites-de-fonctions.json` : 23 séries (dont 2 de Préparation), 150 questions,
  `niveauxAcceptes: ["T_COMP"]`, `niveauxPreparation: ["2", "1_SPE"]`. Le générateur vérifie qu'aucun bilan ne reprend
  un modèle des Démonstrations ni de « Pour aller plus loin ».
- Simulation contre la prod : 23 séries à créer ; seuls refus, les 16 neufs encore en brouillon.
- Publication du lot par David (`publier-lot --publier`) : 16/16 publiés. Simulation relancée : 23 séries prêtes, 0 refus.
- Essai local (copie sans ids ; modèle « Limites de fonctions (essai) » `11a17e00-…-000000000001`, avec sa section
  Préparation, lié à un chapitre de la classe locale de Tle spé ; 16 brouillons locaux et `4014a007` publiés en local ;
  10 modèles absents en local retirés de la copie : `039c778c`, `07dc200e`, `24b93988`, `3eb2a96c`, `73da0dc4`,
  `76e1ecb5`, `c7aa6bcf`, `ca158850`, `d6eaa761`, `e36e6b45`) : 23 enregistrées, rattachées, publiées ; relance = 0
  écriture ; vu côté prof (`pnpm voir --compte prof --chrome --ordi`) : Préparation (2 séries), deux parties, groupes,
  bilans en fin de partie, « Non classé » vide, 0 erreur de console. Les sections en double de la page viennent du
  chapitre d'essai fait à la main (sections par défaut + celles ajoutées), pas des séries.
- Écriture en prod par David (`creer-series-chapitre.ts --publier`) : 23 enregistrées, 23 rattachées, 0 publication
  (aucun chapitre de classe lié). Vérifié en prod : 23 séries rattachées au modèle, aucune série typée sans notion ni
  partie, une seule section Préparation.
