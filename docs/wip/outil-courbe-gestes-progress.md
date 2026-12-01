---
title: Chantier outil-courbe-gestes — outils 60 et 93 (` ```courbe `)
date: 2026-11-30
status: outils 60 (#3513) et 93 (#3521) livrés, variation de dd286c93 en PR, merge après la mise en prod
---

# Chantier `outil-courbe-gestes`

## Reprendre ici

_Mis à jour le 2026-12-01, PR de la variation ouverte (non mergée)._

- **État** : outils 60 (#3513) et 93 (#3521) sur main, pas en prod ; variation 3 « extrémité imposée » de dd286c93 prête, PR ouverte **non mergée** (migration `20261201012256_questions_2de_vecteur_tracer_contenu.sql`) · **Prochaine action** : après le `deploy:prod` qui livre #3521 (`git merge-base --is-ancestor a89db7c7a3 origin/production`), `pnpm check:migrations --pr <n>`, merger, `db:migrate` (`migration list --linked` d'abord), puis clore le chantier (journal archivé, `outils-manquants.md`) · **En attente de David** : `pnpm deploy:prod` · **Pièges en cours** : ne pas merger avant la prod (le `db push` d'une autre session jouerait la migration) ; Playwright Chromium (`--chrome`) · **Worktree / branche** : `ubumaths-wt-outil-courbe-gestes` / `feat/courbe-variation-vers`

## Outils du lot

1. **60** — tracer une courbe point par point (ligne brisée), 3-039. Source : `docs/archive/wip/idees-3e-fonctions/` (Q2, 2026-11-24 ; 3F10-7 de l'autre plateforme juge par l'aire entre courbes).
2. **93** — vecteur à représenter d'extrémité imposée, 2-298. Source : `docs/archive/wip/idees-2de-geometrie/` (O1).

## Outil 60 — phase 0 (2026-11-30)

Proposée à David, voir le message de la session. Syntaxe proposée :

```courbe
x: -3 ; 3
y: -2 ; 8
grille: 1
tracer: courbe y = x² - 1 sur [-3 ; 3]
```

Questions : Q1 une case pour toute la courbe ; Q2 points exactement sur la courbe (nœuds) plutôt qu'une aire ; Q3 nombre de points minimal (défaut : tous les nœuds entiers de l'intervalle, `points: N` pour moins).

Réponse de David (2026-11-30) : « je te suis » — Q1 une case, Q2 points exacts, Q3 N = nœuds d'abscisse entière, `avec N points` (au moins 3).

## Outil 60 — fait (2026-12-01)

- Syntaxe : `tracer: courbe y = x^2 - 1 sur [-3 ; 3]`, `tracer: courbe f(x) = … avec 5 points` (`points:` était pris : le nombre va sur la ligne). Sans `sur`, la fenêtre en x.
- Code : `utils/courbe-tracee.ts` (juge, phrases, refus), parseur, `CourbeTracee.svelte`, correction (`BuildAnswer`, `solvedOverlay` pour `solution: oui` et le PDF de série), masquage (rien à masquer).
- Doc : `docs/systeme/ubumark.md`, `questions.md`, `grapheur.md`, catalogue des blocs.

## Revue de l'outil 60 (code-reviewer Opus, 2026-12-01) — corrigée le 2026-12-01

1. **Juge : doublons d'abscisse comptés** (`courbe-tracee.ts`, `readCurveAnswer` / `points.length`) : `-3;8/-3;8/-3;8/-3;8/-3;8/-3;8/3;8` est jugée juste (réponse forgée par l'API). Corriger : réponse avec deux points de même x = fausse (ou dédoublonner), test rouge d'abord.
2. **Le bloc peut dessiner la réponse** (parseur) : `f(x) = x^2 - 1` + `tracer: courbe …` accepté, la courbe attendue est dessinée. Refuser une courbe à tracer avec des fonctions dessinées (comme l'escalier : « il dessinerait la réponse »), au moins même nom ou même expression ; collision de nom `f` dans la correction.
3. **Geste : glisser un point efface ses voisins** (`CourbeTracee.svelte`, `handlePointerMove`) : chaque nœud survolé remplace le point de cette abscisse. Ne remplacer qu'au relâcher (ou bloquer une abscisse occupée pendant le glisser).

- Mineurs : `tracer: Courbe …` (majuscule) → « illisible » (regex sans `i`) ; `avec N points` avant `sur` → message peu clair ; bornes non entières : la correction ne marque que les nœuds entiers, pas les bornes exigées.

Corrections (tests rouges d'abord) : 1. deux points de même abscisse → phrase « Un seul point par verticale », comptés une fois ; 2. nom déjà pris → « nom f déjà utilisé », fonction dessinée qui passe par tous les nœuds de la courbe → refus (`drawnCurveAnswer`) ; 3. le glisser saute la verticale d'un autre point ; `Courbe` (majuscule) lue. Mineurs laissés : `avec N points` avant `sur`, bornes non entières non marquées dans la correction.

## Outil 93 — phase 0 (2026-12-01)

Aujourd'hui `tracer: vecteur u = (3 ; -2) depuis A` impose l'origine. Il manque « trace le représentant de u⃗ qui arrive en B » (2G25-1 cas 2).

Syntaxe proposée : `tracer: vecteur u = (3 ; -2) vers B` (B dans `points:`).

- Nominal : B dessiné, l'extrémité est posée d'office en B, l'élève ne pose que l'origine (étiquette « Origine ») ; la flèche se dessine de son point vers B. Juste si B − origine = u⃗.
- Erreurs : origine non posée → « Il faut placer l'origine. » ; origine en B → « au même endroit » ; origine en B + u⃗ (il a tracé u⃗ en partant de B) → « mauvais sens » ; coordonnées échangées → phrase existante ; correction : la flèche juste en vert, qui arrive en B.
- Auteur : B sur un nœud, B − u⃗ dans la fenêtre sur un nœud, sinon refus ; `depuis` et `vers` ensemble → refus.
- Évaluation masquée, PDF : comme `depuis`.

Questions : Q1 le mot `vers` ; Q2 la phrase du cas « origine en B + u⃗ » ; Q3 combinaisons (`u + v vers B`) ; Q4 la variation « extrémité imposée » de dd286c93 (2-298).

Réponse de David (2026-12-01) : « je te suis » — Q1 `vers B` ; Q2 phrase « mauvais sens » gardée ; Q3 combinaisons refusées pour l'instant (message clair) ; Q4 variation « extrémité imposée » de dd286c93 dans un second temps, migration après la mise en prod de l'outil.

## Outil 93 — fait (2026-12-01)

- Syntaxe : `tracer: vecteur u = (3 ; -2) vers B` ; `CourbeVectorToTrace.to` / `end` ; attendue `vecteur 3;-2 vers 2;0`.
- Code : parseur (refus `depuis` + `vers`, `vers` avec combinaison, B hors nœud, origine hors fenêtre), juge et phrases (`courbe-vecteur.ts`, « Il faut placer l'origine. »), `CourbePlacer.svelte` (`fixedRank`), correction écran / copie / PDF (`solutionVector(…, end)`), catalogue (exemple).
- Tests : `courbe-vecteur-vers.test.ts`, `CourbeVecteurVers.svelte.test.ts`, génération et masquage.
- Rendu vu à l'écran (Playwright Chromium, exemple du catalogue `/aide-ecriture/blocs/courbe`) : flèche de l'origine posée jusqu'à B.
- Revue code-reviewer Opus : aucun bloquant ; mineur corrigé (exemple `vers B` dans le message « illisible »).

## Variation « extrémité imposée » de dd286c93 — prête (2026-12-01)

- Variation 3 : `points: B(xb ; yb)`, `tracer: vecteur u = (a ; b) vers B`, origine B − u⃗ dans [−5 ; 5] ; corrigé : chemin de u⃗ à l'envers depuis B, figure de la flèche qui arrive en B. 5 specs (juste, mauvais sens, origine en B, coordonnées échangées, origine non posée) ; description du modèle complétée.
- `migration-contenu.ts` (relevé en prod) : +1 variation, specs, description. `sonde-courbes` et `sonde-figures` : 300 tirages, 0 problème ; tirage vu avec `--montre` (graine 2). `migrations-contenu-publie.test.ts` vert.
- Rendu écran : énoncé = bloc `vers B` déjà vu (#3521) ; corrigé = ` ```figure ` ordinaire, non regardé à l'écran.
- PR non mergée tant que #3521 n'est pas dans `origin/production`.
