# Chantier `series-tspe-trigo` — séries « Je vérifie que j'ai compris », Sinus et cosinus (Tle spé)

## Reprendre ici

_Mis à jour le 2026-12-14, après #4088. Chantier clos._

- **État** : 19 séries en prod, rattachées au modèle `f5d83082` (0 chapitre de classe lié) ; journal archivé ·
  **Prochaine action** : aucune · **En attente de David** : rien · **Pièges en cours** : aucun ·
  **Worktree / branche** : aucun.

---

## Chapitre (prod, lecture seule, 2026-12-14)

- Modèle de chapitre **« Modéliser un phénomène périodique : sinus et cosinus »**,
  `f5d83082-df19-423c-a660-ccfc4e3c8c0a`, grades `T_SPE`, statut `draft`, section « Préparation » présente.
  Chapitres de classe liés : **0**. Aucune série rattachée.
- 13 points reliés (ADR 0055), tous sous **Fonctions trigonométriques** (`26ca7245`, notion de la branche Fonctions) :
  - la notion elle-même : TSPE-453 (fonctions sin et cos), 599 (courbes), 460 (fonction tangente, approfondissement) ;
  - parité et périodicité (`731d1b43`) : 597, 598, 456, 601 ;
  - dérivées et variations (`e11a0649`) : 454, 600, 459 (étudier une fonction, optimum) ;
  - cosinus et sinus d'un réel (`f7e20059`, sous-notion de 1re spé) : 455 (lier courbe et cercle) ;
  - équations (`17ebe7a5`) : 457 ; inéquations (`66bba873`) : 458.
- Ni démonstration ni exemple d'algorithme au BO de la rubrique → pas de série Démonstrations ni Algorithmes.
  Le nœud commun des deux bilans est la notion « Fonctions trigonométriques ».

## Inventaire (prod, publiés, 2026-12-14)

27 modèles publiés `T_SPE` sous la notion ou tagués d'un point du chapitre, 0 brouillon `T_SPE`. Aucune carte, aucun
Cours, aucune Méthode de Tle spé. Hors de la notion : `f52b93c4` (dérivée de cos u, sin u : la Convexité n'a pris que
v1, v2, v5, v6, ses v3, v4 restent à ce chapitre), `ab0f98c4` (encadrement avec cos n, déjà au ch. 1). En 1re spé,
une trentaine de modèles publiés sur le cercle, les valeurs remarquables et les angles associés (Préparation).

- **Retenus** : 25 de Tle spé, 10 de 1re spé en Préparation (détail : `S` du fichier de composition). Écartés : voir
  `ECARTES`.
- **Sans erreur prévue** sur une case d'écriture (variations retenues, relevé par script sur l'export de prod) :
  `0a2d3681` v1–v4 · `42f091c1` v1–v3 · `463f483e` v1–v4 · `5072030d` v1–v4 · `68db64b0` v1, v2 · `7026a36a` v1–v3 ·
  `77b5e06d` v1–v4 · `7df468d6` v1–v4 · `99c772c0` v1, v2 · `9c7fb7cf` v1–v4 · `afd9b3ff` v1–v5 · `cac2d6ed` v1–v3 ·
  `f96d3e43` v1, v2 · `fccd570b` v1–v3 · `fe0dd759` v2–v4 · `fece187e` v1–v4 (16 de Tle spé) ; en Préparation
  (1re spé) : `5a89b292` v1–v5 · `679a2e3e` v1–v3 · `aad6c700` v1–v6 · `f7194c9d` v1–v6.

## Découpage et composition (validations 1 et 2, proposées le 2026-12-14)

Données : [`questions/series-tspe-trigo-composition.py`](../../wip/questions/series-tspe-trigo-composition.py)
(19 séries dont 2 de Préparation, 134 questions comptées par script). Page à cocher, une fiche par série :
https://claude.ai/artifact/PNKASoD3cbT34N6njwck4A (capacité `db`).

| Partie                              | Groupe                               | Notion                     | Types                            |
| ----------------------------------- | ------------------------------------ | -------------------------- | -------------------------------- |
| Les fonctions sinus et cosinus      | Courbes et cercle trigonométrique    | Fonctions trigonométriques | Cours · Applications             |
| Les fonctions sinus et cosinus      | Parité et périodicité                | parité et périodicité      | Cours · Méthodes · Applications  |
| Les fonctions sinus et cosinus      | Dérivées et variations               | dérivées et variations     | Cours · Méthodes · Applications  |
| Les fonctions sinus et cosinus      | —                                    | Fonctions trigonométriques | Bilan (19)                       |
| Les fonctions sinus et cosinus      | Pour aller plus loin                 | Fonctions trigonométriques | Problèmes (tangente, hors bilan) |
| Équations, inéquations et problèmes | Équations                            | équations                  | Cours · Méthodes · Applications  |
| Équations, inéquations et problèmes | Inéquations                          | inéquations                | Méthodes · Applications          |
| Équations, inéquations et problèmes | Étudier une fonction trigonométrique | dérivées et variations     | Problèmes                        |
| Équations, inéquations et problèmes | —                                    | Fonctions trigonométriques | Bilan (16)                       |

**14 modèles à écrire** (N1 à N14, tous `T_SPE`) : 4 cartes, 4 vrai ou faux de Cours, 2 Méthodes à choix, 2 Méthodes à
étapes, 2 Problèmes (trapèze inscrit dans un demi-cercle ; phénomène périodique). Préparation (`niveauxPreparation:
["1_SPE"]`) : « Le cercle trigonométrique » (6 questions) et « Cosinus et sinus d'un réel » (9 questions).

### Questions posées à David

1. `42f091c1` (cos(2x) = a) : une question dans « Équations · Applications », au-delà du « type cos x = a » du BO ?
   Recommandation : oui.
2. « Parité et périodicité · Applications » à 11 questions : la garder entière ? Recommandation : oui (lecture
   graphique et calcul, deux capacités du BO).
3. Préparation : `niveauxPreparation: ["1_SPE"]`, deux séries ? Recommandation : oui.
4. Erreurs prévues : compléter les 20 modèles publiés repris qui n'en ont pas (16 de Tle spé, 4 de 1re spé de la
   Préparation), tangente comprise ? Recommandation : oui.

### Réponse de David (2026-12-14)

« oui » : découpage et composition validés, aucune case « À revoir » sur la page (`verdicts` vide). Les quatre
questions appelaient oui ou non : oui aux quatre (`42f091c1` en « Équations · Applications » ; « Parité et
périodicité · Applications » entière, 11 questions ; deux séries de Préparation, `niveauxPreparation: ["1_SPE"]` ;
erreurs prévues des 20 publiés complétées, tangente comprise).

## Lot des modèles : phase 0 (validation 3, proposée le 2026-12-14)

Tous `T_SPE`, rangés par une migration sous le nœud de leur groupe, tagués d'**un** point. Titres vérifiés en prod :
aucun n'existe. Cartes, vrai ou faux, choix et étapes écrits par l'auteur : **pas d'erreur prévue** (le générateur la
refuse) ; le piège de chaque option va dans la correction. Cases à écrire : **3 erreurs prévues par case**, de vraies
erreurs d'élèves, chacune vérifiée par script sur les tirages (jamais égale à la bonne réponse).

| #   | Titre                                                                    | Ce qu'il demande                                                                                                                                                                                                                             | Forme           | Nœud                       | Point    | Erreurs prévues                                                                                                                                                                            |
| --- | ------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | -------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| N1  | Carte : les fonctions sinus et cosinus                                   | cos x et sin x, abscisse et ordonnée du point M du cercle associé à x ; valeurs entre −1 et 1 ; les deux courbes sur [−2π ; 2π] et leurs points remarquables                                                                                 | carte           | Fonctions trigonométriques | TSPE-453 | —                                                                                                                                                                                          |
| N2  | Cours : vrai ou faux sur les fonctions sinus et cosinus                  | 4 variations (−1 ⩽ sin x ⩽ 1 ; la courbe de cos passe par l'origine ; sin x ordonnée du point du cercle ; sinus atteint son maximum en un seul réel)                                                                                         | vrai/faux       | Fonctions trigonométriques | TSPE-599 | —                                                                                                                                                                                          |
| N3  | Carte : parité et périodicité de sinus et cosinus                        | cos paire, sin impaire, 2π-périodiques ; symétries de la courbe (axe des ordonnées, origine), translation de vecteur 2πi⃗                                                                                                                    | carte           | parité et périodicité      | TSPE-597 | —                                                                                                                                                                                          |
| N4  | Cours : vrai ou faux sur la parité et la périodicité de sinus et cosinus | 4 variations (cos(−x) = −cos x ; courbe de sin symétrique par rapport à l'origine ; cos(x + π) = cos x ; tracer sur un intervalle de longueur 2π puis translater)                                                                            | vrai/faux       | parité et périodicité      | TSPE-456 | —                                                                                                                                                                                          |
| N5  | Méthode : parité ou périodicité, quelle démarche ?                       | 4 variations (paire → calculer f(−x), trouver f(x) ; impaire → trouver −f(x) ; T-périodique → calculer f(x + T) ; paire et 2π-périodique → l'étudier sur [0 ; π])                                                                            | choix simple    | parité et périodicité      | TSPE-598 | —                                                                                                                                                                                          |
| N6  | Carte : dérivées et variations de sinus et cosinus                       | sin′ = cos, cos′ = −sin ; dérivées de cos(ax + b) et sin(ax + b) ; tableaux de variations sur [−π ; π]                                                                                                                                       | carte           | dérivées et variations     | TSPE-454 | —                                                                                                                                                                                          |
| N7  | Cours : vrai ou faux sur les dérivées et variations de sinus et cosinus  | 4 variations (cos′ = sin ; sin croissante sur [−π/2 ; π/2] ; cos décroissante sur [0 ; π] ; (sin(2x))′ = cos(2x))                                                                                                                            | vrai/faux       | dérivées et variations     | TSPE-600 | —                                                                                                                                                                                          |
| N8  | Méthode : étudier une fonction trigonométrique, quelle démarche ?        | 4 variations (dériver cos(3x + 1) ; dériver x sin x ; signe de 1 − 2cos x sur [0 ; π] → résoudre cos x < 1/2 sur le cercle ; maximum → tableau de variations à partir du signe de f′)                                                        | choix simple    | dérivées et variations     | TSPE-459 | —                                                                                                                                                                                          |
| N9  | Carte : équations et inéquations trigonométriques                        | cos x = cos α ⇔ x = α ou −α sur ]−π ; π] ; sin x = sin α ⇔ x = α ou π − α ; + 2kπ dans ℝ ; aucune solution si a > 1 ou a < −1 ; lecture sur le cercle, inéquation = arc                                                                      | carte           | équations                  | TSPE-457 | —                                                                                                                                                                                          |
| N10 | Cours : vrai ou faux sur les équations cos x = a et sin x = a            | 4 variations (cos x = 2 sans solution ; cos x = 1/2 a une seule solution sur ]−π ; π] ; α solution ⇒ −α solution ; sin x = 0 a deux solutions dans ℝ)                                                                                        | vrai/faux       | équations                  | TSPE-457 | —                                                                                                                                                                                          |
| N11 | Méthode : résoudre cos x = a ou sin x = a sur le cercle                  | Ranger les étapes, 2 variations (cos x = −1/2 sur ]−π ; π] ; sin x = √2/2 sur [0 ; 2π[)                                                                                                                                                      | étapes à ranger | équations                  | TSPE-457 | —                                                                                                                                                                                          |
| N12 | Méthode : résoudre une inéquation trigonométrique sur le cercle          | Ranger les étapes, 2 variations (cos x ⩽ 1/2 sur [−π ; π] ; sin x > −√3/2 sur [−π ; π])                                                                                                                                                      | étapes à ranger | inéquations                | TSPE-458 | —                                                                                                                                                                                          |
| N13 | Problème : trapèze d'aire maximale dans un demi-cercle                   | Trapèze inscrit dans un demi-cercle de rayon 1, angle θ ∈ [0 ; π/2], A(θ) = (1 + cos θ) sin θ, A′(θ) = 2cos²θ + cos θ − 1 donnée ; cases : factorisation de A′(θ), θ du maximum, aire maximale                                               | cases           | dérivées et variations     | TSPE-459 | factorisation : (2cos θ + 1)(cos θ − 1), (2cos θ − 1)(cos θ − 1), (cos θ − 1/2)(cos θ + 1) ; θ : π/6, π/4, π/2 ; aire : 3√3/2, √3/2, (2 + √3)/4                                            |
| N14 | Problème : modéliser un phénomène périodique                             | 3 variations (marée h(t) = a − b cos(πt/6) ; grande roue h(t) = a − b cos(πt/10) ; température T(t) = c − d cos(πt/12)) ; cases : période, valeur maximale, premier instant du maximum, instants où la grandeur vaut a + b/2 sur une période | cases           | dérivées et variations     | TSPE-459 | période : la moitié, π/6 (le coefficient), 2π ; maximum : a − b, b, a ; instant : 0, le quart de période, la période ; instants : ceux de cos = 1/2, un seul des deux, l'opposé du premier |

**Erreurs prévues des 20 modèles publiés** (liste de l'inventaire, variations retenues seulement) : export de prod
(`export-question-templates.ts`), 1 à 3 erreurs par case ajoutées, parcourues sur les tirages par script ; deux agents
`pedagogy-expert` (partie 1 et partie 2 avec la Préparation, ids disjoints) ; puis un script vérifie que seuls
`expectedErrors` et les specs ont changé ; simulation d'`update-published-questions`, puis **David lance
`--publier`**. Une case où aucune erreur d'élève ne se prévoit (ou où toute candidate coïncide avec la réponse sur un
tirage) garde l'avertissement, avec sa raison ici.

Ensuite : brouillons créés en prod par David (`create-questions --publier`, chemin absolu du worktree), migration de
rangement (`db:migrate` par David), relecture dans `/dev/modeles?noeud=T_SPE&statut=draft`, publication par David.

## Lot écrit (2026-12-14)

- Phase 0 validée par David (« oui »). Worktree `../ubumaths-wt-series-tspe-trigo`, branche `feat/series-tspe-trigo`.
- Générateur `docs/wip/questions/series-tspe-trigo.py` → `scripts/questions/tspe-series-trigo/` (14 neufs).
  `question:specs` 14/14 en code 0, specs vertes, tous les tirages réussis. `create-questions` en simulation contre
  la prod : 14 à créer, 0 déjà en base. Essai en base locale (copie dans le scratchpad) : 14 créés ; aperçus admin
  (`pnpm voir --compte admin --chrome`) de N1 (verso retourné : texte et courbes), N12, N13, N14 : 0 erreur de console.
- **Écarts à la phase 0** : aucun sur le fond. N14 a cinq cases (période, maximum, instant du maximum, t₁, t₂) ;
  t₁ et t₂ ont 2 erreurs chacune (cos = 1/2 au lieu de −1/2 ; quart de période ou instant du maximum). N13 : case
  1 à forme produit exigée (`requiredForm: 'product'`, forme développée refusée en `bad_form`).
- **Erreurs prévues des publiés** (deux agents, générateurs `-erreurs-a.py` et `-erreurs-b.py` →
  `scripts/questions/tspe-series-trigo-erreurs/`, instantané `tspe-series-trigo-publies/`) : **204 erreurs sur 20
  modèles** (63 partie 1, 141 partie 2 et Préparation), une spec chacune ; `question:specs` code 0 sur les 20 ;
  tirages parcourus par énumération (267 + 235) : aucune erreur égale à la bonne réponse. Contrôle par script (refait
  par moi) : seuls `expectedErrors` et des specs en fin de `testSpecs` changent. Plus aucun avertissement « aucune
  erreur prévue ». Cases à moins de 3 erreurs (raisons dans l'en-tête des générateurs) : `5a89b292` v3, `679a2e3e`
  v3, `aad6c700` v4, `cac2d6ed` v1, cases à valeurs fixes (`99c772c0`, `afd9b3ff` v4–v5, `fece187e` v3, `42f091c1` v3).
- Lot `trigo-erreurs-tspe` de `update-published-questions.ts`, simulation : 20 cibles, 204 preuves rouges sur le
  contenu actuel, specs vertes sur le nouveau, aucun arrêt.
- **Hors lot, à signaler** : `679a2e3e` (1re spé, déjà publié) a deux erreurs prévues anciennes qui égalent la bonne
  réponse sur certains tirages (v4 « sinus / cosinus à la place » pour m = ±3 ou ±9 ; v5 « signe », −0 = 0). Le
  juge les ignore alors ; non corrigé ici, inscrit au registre (L194).

## Brouillons en prod, migration, PR (2026-12-14)

- David a créé les 14 brouillons en prod (`create-questions --publier`) : 14 créés, 0 mis à jour. Ids commités.
- `migration-rangement.ts` : 14 « rangé », aucun refus → `20261214192740_questions_tspe_series_trigo_rangement_tags.sql`.
  Test `migrations-rangement-tags.test.ts` rouge sans elle (4 échecs, corps remplacé par `select 1`), vert avec (688
  passés). Question d'accès : personne ne lit rien de neuf (brouillons). `security-auditor` : aucun finding bloquant
  (corps identique à la sœur des Équations de l'espace hors données ; prod lue : 14 brouillons `T_SPE` sans nœud ni tag).
- Générateur du fichier des séries préparé : `docs/wip/questions/series-tspe-trigo-fichier.py` →
  `scripts/series/chapitres/T_SPE-trigo.json` (19 séries, 134 questions). Simulation contre la prod après la
  publication des brouillons (le script refuse un modèle non publié).
- `update-published-questions --lot trigo-erreurs-tspe --publier` par David : 20 cibles, 20 modifiées, relues
  conformes.
- PR #4083 : conflit avec `main` dans `update-published-questions.ts` (lot `pourcentages-erreurs-6` d'une autre
  session), résolu en gardant les deux lots, simulation refaite ; CI verte ; `pr:merger` arrêté par le diff > 20 000
  lignes (HTTP 406), contrôles lus (aucun non-`pass` hors « skipping »), `check:migrations --pr` vert,
  `gh pr merge --merge` : MERGED ; worktree et branche retirés.
- Prod (lecture) : dernière migration jouée `20261214191514` ; la nôtre seule en attente.
- `db:migrate` par David : notre migration et celle de 3e équations (#4087, mergée, en attente aussi). Prod lue :
  les 14 brouillons sous leur sous-notion (N1, N2 sous « Fonctions trigonométriques »), un point TSPE chacun.
- Relecture des 14 brouillons validée par David (« je valide », 2026-12-14). `publier-lot` en simulation : 14 passent.
- `publier-lot --publier` (David) : 14/14 publiés. Simulation du fichier contre la prod : 19 séries prêtes, 0 refus (0 chapitre lié au modèle). Essai local : chapitre `b1a0b1a0-…-f1` (classe locale de Tle spé) lié au vrai modèle `f5d83082`, Préparation reliée à `178fea37` ; 14 neufs publiés en local (SQL) ; 19 enregistrées, rattachées, publiées ; relance : 0 écriture ; vu côté prof (`pnpm voir --compte prof --ordi`) : Préparation (2), deux parties, Pour aller plus loin puis Bilan, « Non classé » vide, 0 erreur de console.

## Écriture en prod et clôture (2026-12-14)

- `creer-series-chapitre --publier` (David) : 19 enregistrées, 19 rattachées au modèle, 0 publication (aucun chapitre
  de classe lié). Prod lue : 17 typées avec notion et partie, 2 de Préparation. Fichier avec ses ids : #4088.
- Préparations des autres années : la Tle spé est le dernier niveau ; rien à relire.
- Piège ajouté au skill : adresse de la page du chapitre côté prof pour `pnpm voir`.
