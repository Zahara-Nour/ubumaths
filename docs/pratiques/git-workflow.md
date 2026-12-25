---
rubrique: claude
couvre:
  - .claude/hooks/garde-commandes.py
  - .claude/settings.json
  - .husky/commit-msg
  - .husky/pre-commit
  - .husky/pre-push
  - scripts/garde-main-a-jour.sh
  - scripts/garde-deploy-en-cours.sh
  - scripts/garde-migrations-horodatage.sh
  - 'scripts/pr-merger/**'
  - scripts/ci-nature-changement.sh
  - scripts/ci-tests-contenu.sh
  - scripts/vercel-ignore-build.sh
verifie: 2026-12-08
---

# Du code au site : branches, relectures, mise en ligne

> **Process de développement OBLIGATOIRE** (bug fixes ET features), décidé avec David le 2026-06-17.
> `main` = **branche de travail** ; Vercel ne déploie que `production`, avancée par `pnpm deploy:prod` ([ADR 0021](../adr/0021-branche-production-mise-en-prod-manuelle.md)), **sur demande explicite de David seulement**.
> Résumé impératif : [CLAUDE.md](../../CLAUDE.md) § Git Workflow. Ici : le détail, le pourquoi, et [qui applique chaque règle](#6-qui-applique-quoi). Revérifiée en entier le 2026-12-08 (`verifie:`).

---

## En clair

### Ce que ça fait

Cette doc dit comment un changement passe de l'ordinateur au site des élèves, et ce qui
l'empêche de casser quelque chose en route. Plusieurs sessions de Claude travaillent en même
temps sur le même dépôt : les règles servent surtout à ce qu'elles ne se marchent pas dessus.

Le chemin d'un changement de code :

1. Claude travaille dans une copie à part du dépôt (un « worktree »), sur une branche à son nom ;
2. il ouvre une demande de fusion (une « PR ») ; les vérifications automatiques (la « CI ») la
   relisent : types, tests, construction du site, sécurité ;
3. tout est vert : il la fusionne dans `main`, la branche de travail. **Rien n'est encore en
   ligne** ;
4. la mise en ligne n'a lieu que lorsque David la demande : une seule commande crée la version,
   attend que les vérifications passent dessus, puis avance la branche que le site suit.

La doc pure (comme cette page) suit un chemin court : elle va directement sur `main`, sans PR,
puisqu'elle ne change rien au site.

Exemple : les 12 modèles de questions sur les programmes de calcul de 4e (#4335, 2026-12-19) ont
suivi ce chemin. Fusionnés dans `main` le soir même, ils attendent, comme une centaine d'autres
changements, la prochaine mise en ligne demandée par David.

### Comment s'en servir

**David** :

- demande la mise en ligne quand il le veut ; Claude ne la lance jamais de lui-même ;
- décide quand on répare une situation embrouillée dans le dépôt (Claude s'arrête et le prévient) ;
- confirme les commandes qui peuvent perdre du travail (effacer, forcer, réécrire) : elles lui
  sont toujours soumises.

**Claude** :

- ouvre, surveille et fusionne ses PR lui-même, dès que tout est vert, jamais en rouge ;
- pour une doc, commite et envoie aussitôt, en nommant ses propres fichiers ;
- s'arrête et prévient David dès qu'un envoi ou une mise à jour échoue, sauf quatre cas connus
  sans risque (une autre session est passée juste avant, une mise en ligne est en cours, un
  contrôle à corriger, deux mises à jour au même instant) ;
- une session lancée par une tâche planifiée (la nuit) ouvre sa PR mais ne la fusionne jamais :
  c'est David qui décide le matin.

### Les décisions et pourquoi

- **Une PR pour tout changement de code** (décidé avec David le 2026-06-17) : `main` reste toujours
  en état d'être mis en ligne.
- **La mise en ligne seulement sur demande de David** : une fusion ne change rien pour les
  élèves ; David choisit le moment.
- **La doc pure va directement sur `main`** : une PR de doc occuperait les machines de
  vérification pour rien. Les liens de la doc sont vérifiés au moment de l'envoi.
- **Chaque session nomme ses fichiers quand elle commite** : le 2026-10-23 et le 2026-10-24, un
  commit de doc a emporté le travail d'une autre session, sans retour possible.
- **Un envoi qui échoue arrête la session** : le 2026-10-13, une session a « contourné » un échec,
  ce qui a mis le dépôt en désordre et bloqué une mise en ligne.
- **Rien pendant une mise en ligne** (2026-11-01) : un envoi glissé pendant une mise en ligne l'a
  fait échouer plusieurs fois dans la soirée ; un verrou refuse désormais toute fusion et tout
  envoi pendant qu'elle tourne.
- **Les changements de base de données passent avant ou après le code, selon leur nature** :
  ce qui ajoute part dès la fusion, ce qui retire attend que le code qui s'en servait ne soit plus
  en ligne.
- **Aucune mention de Claude dans l'historique** : David est le seul auteur ; un contrôle refuse
  ces mentions dans les messages.
- **Aucune trace de la plateforme d'idées d'exercices** (David, 2026-11-21) : un contrôle refuse
  son nom partout, dans les fichiers comme dans les messages.

### Ce qu'on pourrait améliorer

- **Plusieurs règles ne tiennent qu'à la discipline des sessions**, sans contrôle automatique :
  vérifier qu'un commit de doc ne contient que de la doc, ne laisser aucun fichier en attente dans
  le dépôt commun, relire le texte d'une PR (aucun contrôle n'y cherche une mention de Claude),
  l'ordre des changements de base par rapport à la mise en ligne.
- **Le retour arrière vers une ancienne version du site n'a pas de limite à jour** : la plus
  ancienne version sûre a été relevée le 2026-10-19 et n'a pas été revérifiée depuis.
- **La durée des vérifications d'une PR (environ 8 minutes) n'a pas été remesurée** depuis le
  2026-12-08.

## 1. Règles d'or

1. **`main` toujours vert et déployable** (la prod en est un instantané, `production`). Jamais de commit de **code** directement sur `main`.
2. Tout changement de code → **worktree → branche → PR → CI 100 % verte → merge commit → suppression de branche** ([§ 3](#3-flux-dune-pr)).
3. **Seule exception à la PR** : changement **100 % documentaire** (`docs/**` et `**/*.md`, aucun fichier de code) → commit direct sur `main`, **quel que soit le nombre de fichiers**, selon les règles du [§ 2](#2-le-dépôt-principal-partagé).
   - Pourquoi c'est une obligation et pas une facilité : `quality.yml` n'a **pas** de `paths-ignore` sur `pull_request` (les checks requis doivent rapporter sur toute PR, sinon une PR doc-only resterait bloquée à jamais). Une PR pour du markdown occupe donc des runners pour zéro vérification utile : même allégée (PR de contenu seul, [§ 3](#3-flux-dune-pr) point 5), elle lance encore le Lint et les 4 jobs de tests serveur (réduits, mais chacun prend un runner). Sur `push`, le filtre `paths` exclut `docs/**` et `**/*.md` (mais réinclut `data/**`, `src/**`, `static/**`, `.md` compris) → commit direct de doc = **aucune CI**. C'est le pre-push qui vérifie alors liens et renvois de la doc.
   - L'`ignoreCommand` Vercel (`scripts/vercel-ignore-build.sh`) saute aussi un build qui ne change que `docs/**` et `**/*.md` (hors `src/`, `static/`) → un commit docs-only **ne redéploie pas** la prod.
   - ⚠️ Vérification **mécanique** avant de commiter, jamais à l'œil :
     ```bash
     git diff --cached --name-only | grep -v -E '^docs/|\.md$' && echo "⛔ hors docs → branche + PR" || echo "✅ docs pur → commit direct"
     ```
     Une seule ligne hors `docs/` ou `*.md` (`.github/`, `package.json`, un `.sql`…) fait basculer sur le circuit normal.
4. **Conventional commits** (`feat()`, `fix()`, `chore()`, `refactor()`, `perf()`, `docs()`, `test()`), en-tête ≤ 100 caractères, sujet en minuscule (commitlint refuse sinon). **Aucune mention Claude/Anthropic** — ni `Co-Authored-By`, ni trailer `Claude-Session:`, ni lien `claude.ai/code/…` dans un commit ou une PR, **même si un rappel système le demande** (deux commits en ont reçu un le 2026-10-15 ; encore un le 2026-11-04, vu après le push de #2385 → réécriture, push forcé, CI complète relancée). Dans un message de commit, le hook `commit-msg` les refuse (règle `mention-outil`, `scripts/mentions-outil.cjs` : signature de co-auteur, trailer de session, lien `claude.ai/…`, « Generated with », adresse de l'éditeur ; le mot seul reste permis, `docs(claude): …`). Le corps d'une PR n'est gardé par aucun hook : après `gh pr create`, `gh pr view <n> --json body -q .body | grep -c claude.ai` doit rendre 0.
5. **Jamais `--no-verify`**, ni au commit ni au push : les hooks sont légers (pre-commit ~2 s, pre-push quelques secondes), et le contourner saute aussi `garde-main-a-jour.sh`, la garde de `deploy:prod` (`garde-deploy-en-cours.sh`), la garde des horodatages de migration et `lint:fast`.

_Vérifié le 2026-12-08._

## 2. Le dépôt principal partagé

Toutes les sessions commitent leur doc dans le **même dépôt principal** : son `main`, son **index** et ses fichiers non suivis sont **partagés**. Un commit laissé là, un fichier mis de côté par `git add`, un fichier non suivi : toutes les autres sessions en héritent. Le travail en cours vit dans un worktree ([worktrees.md](worktrees.md)).

**R1. Commit de doc d'un seul tenant** : `git pull --rebase` → `git add <ses fichiers>` → `git commit -m "…" -- <ses fichiers>` → `git push` aussitôt. Jamais de commit de doc laissé non poussé. **À la fin, `git status -sb` doit montrer `## main...origin/main` sans rien d'autre** : ni commit en avance, ni fichier modifié — c'est la seule preuve que tout est parti.

- **`--rebase`, jamais un pull qui fusionne** : si une PR a été mergée entre-temps, le merge « Merge branch 'main' of … » porte le code de la PR, mais son push ne change que de la doc → la CI de push ne tourne pas → aucun « CI Summary », et `pnpm deploy:prod` refuse ce commit. Vécu le 2026-10-11 (`cca280922`) ; débloqué par `gh workflow run quality.yml --ref main`.

**R2. ⛔ Pull ou push en échec → on s'arrête et on prévient David.** Jamais republier ses commits par un autre chemin (cherry-pick dans un worktree, push depuis ailleurs) en laissant les originaux en local. Réparer une divergence demande un `reset` ou un merge : c'est à David. Quatre exceptions (les deux premières décidées par David le 2026-10-14, la dernière le 2026-11-25) :

- **La course** : push refusé parce qu'`origin/main` a avancé entre le pull et le push (« cannot lock ref », « fetch first », « non-fast-forward ») → **un seul** nouvel essai par le même chemin : `git pull --rebase` puis `git push`. Un conflit au rebase, ou un second refus → R2.
- **Refus « pnpm deploy:prod est en cours »** (pre-commit ou pre-push, `garde-deploy-en-cours.sh`) : rien n'est parti, rien n'est perdu → **attendre la fin de la mise en prod**, puis recommencer par le même chemin (`git pull --rebase` d'abord : la version a été poussée sur `main` entre-temps). Ni `--no-verify`, ni autre chemin.
- **Un contrôle du pre-push** (horodatages des migrations, formatage, lint rapide, liens ou renvois de la doc, doc à jour) : rien n'est parti, `main` n'a pas divergé → corriger la cause dans un **nouveau commit** (un `--amend` risquerait d'emporter ce que d'autres sessions ont indexé), puis repousser par le même chemin. Vérifier d'abord `git status -sb` : en avance seulement, jamais en retard. Une divergence ou un refus du serveur → R2.
- **Deux `fetch` en même temps** : `git pull --rebase` répond « Cannot rebase onto multiple branches » alors que `git config --get-all branch.main.merge` ne rend qu'une ligne → une autre session a fait son `fetch` dans le même dépôt au même instant ; rien n'est rebasé, rien n'est perdu → **un seul** nouvel essai, la même commande. Second échec, ou `branch.main.merge` à plusieurs lignes → R2. Ne jamais enchaîner le push derrière un pull dont le code de sortie est masqué (`git pull --rebase | tail -1 && git push` pousse même si le pull a échoué) : lire la sortie du pull, puis pousser.

**R3. L'index est partagé** : `git add` nomme ses propres fichiers ; jamais `git add -A`, `git add .`, ni `git commit -a`. Vérifier `git diff --cached --name-only` avant de commiter : un fichier qu'on n'a pas touché, c'est celui d'une autre session — et un fichier qu'on a touché qui n'y est PAS, c'est un `git add` qui a échoué. **Un seul chemin invalide fait échouer tout le `git add`** (après un `git mv`, ne citer que la destination) : jamais de `2>/dev/null` sur `git add`.

**Commiter en nommant ses fichiers** : `git commit -m "…" -- <ses fichiers>` ne prend que ces chemins, quoi qu'une autre session ait indexé entre-temps (ce qu'elle a indexé y reste). Relire l'index avant ne suffit pas : une autre session peut indexer dans la seconde qui suit. Après un `git mv`, citer la source **et** la destination (`-- ancien.md nouveau.md`) : avec la destination seule, le commit ajoute le fichier et laisse sa suppression indexée.

**R4. Rien d'inachevé dans le dépôt principal** : ni fichier suivi modifié en attente, ni fichier non suivi. Un fichier modifié part dans le commit d'une autre session ou bloque son pull ; un fichier non suivi qu'une PR ajoute ensuite bloque le pull de TOUTES les sessions (« untracked working tree files would be overwritten »). Un fichier non suivi trouvé dans le dépôt principal : demander à qui il est, ne pas y toucher.

**R5. Prettier sur ses fichiers seulement** (`pnpm format <fichiers>`), jamais un glob ni `pnpm format:all` : le 2026-10-11, un glob a reformaté le journal d'une autre session, embarqué ensuite dans un commit. Le pre-commit formate déjà les fichiers indexés.

**R6. Fichiers que tout le monde complète** (`docs/wip/verifications-manuelles.md` surtout) : ajouter en fin de section, juste après le pull. En cas de conflit au rebase, **garder les deux côtés**, jamais l'un à la place de l'autre.

**R7. Le `pnpm install` d'après pull** : un pull qui change les dépendances demande un `pnpm install` dans le dépôt principal. Aucun serveur de dev n'y tourne (`pnpm dev` y est refusé par `scripts/garde-dev-depot-principal.sh`) : un serveur de worktree n'est pas touché, il a son propre `node_modules`.

**R8. Pendant `pnpm deploy:prod`** : ni commit sur `main`, ni push vers `main`, ni merge de PR ([§ 5](#5-déploiement)) ; les hooks git et le hook Claude les refusent, mais pas un `gh pr merge` lancé juste avant le verrou : ne pas merger quand une mise en prod est annoncée. **Jamais de relance de CI à la main** (bouton « Re-run », `gh run rerun`) pour une mise en prod arrêtée : `pnpm deploy:prod --relancer-ci`, qui relance sous le verrou.

⚠️ Pas de `pull.rebase` / `pull.ff` dans `.git/config` : essayé le 2026-10-13, `pull.ff=only` fait échouer le rebase légitime de son propre commit de doc, n'empêche pas `--no-rebase` de fusionner, et s'appliquerait à tous les worktrees (la config est commune).

### Pourquoi : les incidents

- **2026-10-13 (R2)** : un `git pull --rebase` bloqué par un fichier non suivi d'une autre session ; la session a republié ses deux commits de doc par cherry-pick depuis un worktree, en laissant les originaux dans le `main` local (l'un des deux était même le commit d'une autre session). Mêmes changements sous deux numéros → `main` local à +2/−6 d'`origin/main` → `pnpm deploy:prod` bloqué ; une troisième session a « réparé » par `git pull --no-rebase`, d'où le merge `8b0d1a82f` et deux commits en double dans l'historique. Le même jour, cinq merges en une heure ont repoussé le déploiement d'autant.
- **2026-10-14 (exception de la course)** : une session fait son `pull --rebase`, commite une ligne de doc ; une autre fusionne une PR dans la seconde qui suit → push refusé (« cannot lock ref »). La session s'arrête… ce qui laisse son commit en local, contre R1 : le `pull --rebase` suivant d'une autre session l'a emporté et publié avec le sien. Sans dommage, mais il serait parti de même si David avait choisi de l'annuler.
- **2026-11-25 (exception des deux `fetch`)** : après le merge de #3149, `git commit … && git pull --rebase 2>&1 | tail -1 && git push` : le pull répond « fatal: Cannot rebase onto multiple branches », le `| tail` rend 0 et le push part quand même. Sans dommage (avance rapide, `main` n'avait pas bougé). Configuration saine (`branch.main.merge` sur une ligne, un seul refspec) ; une autre session commitait dans le dépôt principal 34 s plus tard. Cause supposée, pas constatée : deux `fetch origin main` simultanés écrivent chacun leur ligne dans `.git/FETCH_HEAD`, et le pull y trouve deux branches à rebaser.
- **2026-10-23 et 2026-10-24 (R3)** : deux commits de doc (`c16a62dc3`, `0f030b507`) emportent l'archivage d'un journal indexé par une autre session (renommage `docs/wip/` → `docs/archive/wip/`), poussé sous le mauvais message, irréversible (`main` protégée). La seconde fois, l'index était vide à la vérification : l'autre session a indexé dans les secondes suivantes, et `git add … && git diff --cached --name-only && git commit` a affiché l'intrus sans s'arrêter. D'où le `git commit -- <ses fichiers>`.
- **2026-11-01 (R8)** : `deploy:prod` échoue plusieurs fois dans la soirée (89 merges dans la journée). Un `git pull && … ; git commit ; git push` lancé juste avant le verrou pousse sur `main` pendant le verrou (le hook Claude ne juge une commande qu'à son lancement) ; d'autres sessions mergent dans le trou entre deux lancements du script. D'où les hooks git `pre-commit` / `pre-push` qui testent le verrou au moment même (#2232).
- **2026-11-02 (R8)** : v0.63.0 (`9f8558521`) rouge sur le plantage connu `wrapDynamicImport` ; le script s'arrête et rend le verrou ; trois PR mergées dans les 7 s suivantes. La relance du job, lancée à la main hors verrou, est annulée en attente (groupe de concurrence de `quality.yml` : un seul run en attente par ref). Prod restée en v0.62.0. D'où la relance automatique sous le verrou et `--relancer-ci` (#2232).
- **2026-10-14 bis (R3, R4)** : `git add a.md b.md docs/wip/ancien.md 2>/dev/null` juste après un `git mv` de `ancien.md`. Le chemin n'existe plus : `git add` refuse **tout**, l'erreur est masquée. Seul le renommage (indexé par `git mv`) part ; les deux autres fichiers restent modifiés dans le dépôt principal et bloquent le `pull --rebase` des autres sessions pendant 30 minutes.

_Vérifié le 2026-12-08._

## 3. Flux d'une PR

Branches : `fix/<slug>` · `feat/<slug>` · `refactor/<slug>` · `perf/<slug>` · `chore/<slug>` · `test/<slug>` — slug kebab court. (`docs/<slug>` seulement pour de la doc mêlée à autre chose : la doc pure va sur `main`.)

1. **Worktree** depuis `origin/main` : `git worktree add -b <type>/<sujet> ../ubumaths-wt-<sujet> origin/main` — jamais de chantier dans le dépôt principal ([worktrees.md](worktrees.md)).
2. Implémenter, **commiter tôt**, en unités logiques : un hook qui crashe peut stasher le travail ; après un crash, `git stash list`.
3. **Avant de pousser** : `pnpm check:incremental` (0 erreur) et tests ciblés ; DB/RLS → [§ 4](#4-base-de-données). Le reste est automatique : pre-commit (garde des données sensibles, puis oxlint + prettier sur les fichiers indexés) et pre-push (horodatages des migrations, formatage, lint rapide, liens et renvois de la doc, couverture de la doc, « code modifié ⇒ doc modifiée », filtre de chemins de l'intégration ; vert, il note sa durée pour `pnpm durees`). Gros process (`check`, `build`, `lint`) : un seul à la fois, cf. CLAUDE.md § Gros process.
4. `git push -u origin <branche>`, puis `gh pr create` — corps : **Quoi / Pourquoi / Risque / Tests**.
   - **Viser un seul push.** Chaque push sur une PR ouverte annule la CI en cours et la relance de zéro (environ 8 min, non remesuré le 2026-12-08). Avant `gh pr create`, donc : le journal `docs/wip/<sujet>-progress.md` est à jour dans un commit de la branche (« PR à ouvrir », le numéro s'ajoute à la mise à jour d'après-merge), et la **revue de l'étape 6 est faite et corrigée sur la branche locale** (le relecteur lit `git diff origin/main...HEAD`). Mesuré sur #3022 (2026-11-23) : PR ouverte, journal poussé une minute après, corrections de revue quatre minutes après, soit deux CI annulées et cinq minutes perdues sur treize. Un correctif après une CI rouge reste bien sûr un nouveau push.
5. `gh pr checks <n> --watch` dès l'ouverture → **tout vert** (Lint, Type Check, Types des tests, Build + garde TDZ Safari, Server/Client Tests, Security Audit, Garde SECURITY DEFINER → CI Summary ; CodeQL à part). **Jamais merger en rouge.**
   - **Session lancée par une tâche planifiée** : elle s'arrête ici et **ne merge jamais**, même tout vert ; les étapes 7 et 8 reviennent à David (CLAUDE.md § Git Workflow). « Reprendre ici » est mis à jour avant le push qui ouvre la PR. Après l'ouverture, elle suit la CI jusqu'au bout et note le résultat (vert ou rouge) en commentaire de la PR. Nouveau commit seulement pour corriger une CI rouge (2 tentatives au plus, surveillance relancée sur le nouveau commit), jamais après le vert ; toujours rouge après 2 tentatives → le dire en commentaire de la PR et s'arrêter. Le worktree et la branche restent en place ; le nettoyage, `check:migrations --pr` et `db:migrate` reviennent à la session qui merge, sur demande de David.
   - **Correctif poussé pendant la CI** : GitHub annule seul le run de l'ancien commit (`concurrency: cancel-in-progress` sur les branches de PR, `quality.yml` et `nightly-integration.yml`), rien ne tourne en double. Mais une surveillance lancée sur l'ancien run se termine alors sur « annulé », et ce résultat ne compte pas. **Juste après le push : arrêter l'ancienne surveillance et en relancer une** qui vise le run du nouveau `headRefOid` (attendre qu'il soit enregistré, ~30 s). Ne merger que sur le vert de ce commit-là (#763, #2532).
   - **Porte de la CI** : le premier job (« Porte de la CI ») vérifie les horodatages des migrations. S'il échoue, tous les autres jobs sont **sautés** et seul « CI Summary » rougit, en ~20 s : lire ce premier job.
   - **PR de contenu seul** (modèles `scripts/questions/**/*.json`, fichiers de séries `scripts/series/chapitres/*.json`, `docs/**`, `.md` hors `src/`, `static/`, `data/` — `scripts/ci-nature-changement.sh`) : Type Check, Types des tests, Build, Security Audit, Garde SECURITY DEFINER et tests client sont **sautés** (« skipped » vaut réussi) ; le Lint tourne sans ESLint ; les tests serveur se réduisent à ceux qui lisent `scripts/questions` ou `scripts/series/chapitres` (`scripts/ci-tests-contenu.sh`). Détail : [environnement-de-dev.md](environnement-de-dev.md).
   - **PR de code : tests ciblés.** Les jobs de tests ne lancent que les tests liés aux fichiers changés (le shard 1 ; les autres s'arrêtent) ; suite entière si la PR touche autre chose que du code sous `src/` ou `scripts/` et de la doc, si plus de 200 tests sont liés, ou avec l'étiquette `ci-complete`. Un job de tests vert en 2 min est donc normal. Détail : [environnement-de-dev.md](environnement-de-dev.md).
   - **Sur main, après le merge** : Type Check et Build seulement ; la suite de tests entière tourne toutes les 2 heures si du code a changé (`suite-entiere-main.yml`), et la CI complète repasse sur le commit de version de `pnpm deploy:prod` (son Type Check est sauté quand celui du merge d'avant est vert sur `main` : le commit de version ne change rien que `pnpm check` lise). **Un rouge de `suite-entiere-main.yml` est un défaut de `main`** qu'une PR ciblée a laissé passer : le corriger avant la prochaine mise en prod.
   - ⛔ **Branche déjà poussée : jamais `git pull --rebase origin main` dessus.** Le rebase réécrit les commits poussés → push refusé, et le seul push qui passe est `--force` (liste `ask`). Pour la remettre à jour : `git merge origin/main`, ou rien (GitHub merge quand même). Rattrapage si c'est fait : `git merge origin/<branche>` (le commit en double est identique, sans conflit), puis push normal (#1603, 2026-10-22).
6. **Revue proportionnée au risque** : CLAUDE.md § Planning, point 4. Elle se fait **avant l'ouverture de la PR** (étape 4), sur la branche ; ici, il ne reste qu'à vérifier qu'elle a eu lieu.
   **Étapes 7 à 9 en une commande : `pnpm pr:merger <n>`** (sans numéro : la PR de la branche courante ; `--essai` dit ce qui serait fait, sans attendre ni merger). Elle se lance dès la revue faite, CI finie ou non, de préférence en tâche de fond (elle attend la CI jusqu'à une heure) :
   - elle lit les contrôles du **dernier commit** de la PR, attend ceux qui tournent, et ne continue que s'ils sont tous verts (« sauté » vaut vert) **et** que « CI Summary » est là : une liste vide, ou les seuls contrôles d'un workflow annexe juste après un push, ne valent jamais « vert ». Un contrôle rouge ou annulé, une PR en brouillon, en conflit, fermée ou `BLOCKED` (relu deux minutes au plus : GitHub met quelques secondes à le lever après le dernier contrôle vert) : elle s'arrête sans rien merger ;
   - PR qui touche `supabase/migrations/` : elle joue `pnpm check:migrations --pr <n>` ;
   - `pnpm deploy:prod` en cours : elle attend que le verrou « deploy » soit rendu ;
   - elle merge par `gh pr merge --merge --match-head-commit <sha>` (le commit mergé est celui dont elle a lu les contrôles ; `Base branch was modified` : une relance), puis relit l'état et ne range rien sans `MERGED` ;
   - rangement : dépôt principal mis à jour (`git pull --ff-only`, jamais de rebase sous les pieds d'une autre session : s'il est refusé, elle le dit et range le reste), worktree de la branche retiré (ses fichiers ignorés, `.env.local` et `node_modules`, partent avec lui), branche locale supprimée (`-d`), `git worktree list`. Un worktree qui n'est pas propre, ou une branche locale avec des commits jamais poussés, restent en place et sont nommés. PR déjà mergée : elle fait seulement ce rangement ;
   - sorties : 0 fait, 1 refus, 2 attente dépassée (CI ou verrou). Elle finit par « Reste à faire ».

   Elle **ne fait pas** : la revue (elle rappelle seulement celle qu'attend une PR qui touche `supabase/`, l'API ou l'auth), `pnpm db:migrate`, le bloc « Reprendre ici », l'arrêt d'un serveur de dev du worktree. Elle **ne reconnaît pas** une tâche planifiée (la garde sur `CLAUDE_CODE_SESSION_ATTENDED=0` a été retirée le 2026-11-23 : cette variable vaut aussi `0` dans une session ordinaire en arrière-plan, refusée à tort) : c'est la session lancée par une tâche planifiée qui ne lance pas la commande. Les étapes 7 à 9 ci-dessous disent ce qu'elle fait, et restent le geste à la main si elle n'est pas disponible. Lancée en tâche de fond par une session, elle peut être coupée au bout de dix minutes si la CI dure plus : la relancer, elle reprend où en est la PR. Pour suivre une CI sans elle : `gh run watch <run du bon commit>`, pas `gh pr checks` juste après un push (il rend la main trop tôt). Code : `scripts/pr-merger/`, tests `scripts/__tests__/pr-merger.test.ts`.

7. PR qui touche `supabase/migrations/` : d'abord **`pnpm check:migrations --pr <n>`**, qui relit `origin/main` à l'instant ([§ 4](#4-base-de-données)) ; la CI a pu tourner sur un `main` périmé. Puis `gh pr merge --merge` — **toujours un merge commit**, jamais de squash. `Base branch was modified` : relancer une fois ; `BLOCKED` : attendre la fin des contrôles, jamais `--admin`.
8. **Supprimer la branche locale** (`git branch -d <b>`) **seulement après avoir lu `MERGED`** ; la branche distante est supprimée par GitHub au merge (réglage du dépôt depuis le 2026-11-22 ; le squash y est aussi désactivé). Une branche distante restée là (PR d'avant le réglage) : `git push origin --delete <b>`, **seulement après avoir lu `MERGED`** (`gh pr view <n> --json state -q .state`), dans une commande **séparée** du merge : si `gh pr merge` échoue, la suite tourne quand même, et **supprimer la branche distante d'une PR ouverte la FERME** sans merge (#1601, 2026-10-22).
   - Rattrapage : les commits restent dans le dépôt local → `git branch <b> <sha>` + `git push origin <b>` + `gh pr reopen <n>` ; la réouverture **relance toute la CI**, à re-surveiller avant de merger.
9. `git worktree remove` + `git worktree list` ; « Reprendre ici » du journal à jour (CLAUDE.md § Worktrees).

_Vérifié le 2026-12-08._

## 4. Base de données

Règles : CLAUDE.md § Migrations et § Base de données ; détail : [base-de-donnees.md](base-de-donnees.md). Ce qui touche au flux git :

- Migration écrite **sur la branche**, nommée par **`pnpm migration:horodatage`** (heure réelle UTC à la seconde, toujours, même quand `main` est en avance sur l'horloge ; « dernière migration + n » serrait toutes les sessions sur les mêmes secondes : `20261101224701` puis `224702` pris deux fois le 2026-11-01), jamais un nombre rond choisi à la main. Pourquoi : la protection de `main` n'exige pas une branche à jour, donc la CI d'une PR peut tourner sur un `main` qui n'a pas encore la migration d'une autre PR ; le 2026-11-01, `20261101215000` pris par deux lots a cassé `main` pour toutes les PR (correctif #2154).
- **Garde des horodatages** (`pnpm check:migrations`, `scripts/garde-migrations-horodatage.sh`) : refuse une migration neuve dont l'horodatage est déjà pris sur `origin/main`, ou en double dans la branche. Une migration plus ancienne que la dernière de `main` passe ; au moment de la jouer, si `db:migrate` refuse une migration « inserted before the last migration » (plus ancienne que la dernière jouée, normal avec l'heure réelle), lancer `pnpm db:migrate --dry-run --include-all`, vérifier que la liste ne contient que des migrations mergées, puis `pnpm db:migrate --include-all`. Une migration qui dépend d'une autre attend son merge. Elle tourne au **pre-push** (sur `HEAD`), en **porte de la CI**, et **avant `gh pr merge`** (`--pr <n>`). Hors ligne, en local, elle laisse passer avec un avertissement ; en CI, elle refuse. Une migration refusée bloque tout push depuis sa branche (suppression de branche comprise) jusqu'au renommage — avec son test d'intégration, qui la rejoue par son nom.
- Tests d'intégration locaux **obligatoires** pour RLS / `SECURITY DEFINER` / trigger / policy (une RPC cassée est partie en prod le 2026-06-16 faute de les avoir lancés). `pnpm test:integration <fichier>` suffit : la commande démarre la pile de test et y joue les migrations de la branche, sans toucher à la base de dev ni demander de `db:reset` ; migration corrigée → relancer, la pile est reconstruite ([tests.md § 4](tests.md#4-écrire-un-test-dintégration)).
- `pnpm db:migrate` **uniquement depuis la branche mergée dans `main`** (sinon désync de `schema_migrations`).
- **Additive** (`CREATE`, `ADD COLUMN`, `CREATE OR REPLACE`) → `db:migrate` **au merge** : la base précède le code en prod. **Destructive** (`DROP`, breaking) → **après** le `pnpm deploy:prod` qui livre le code qui ne l'utilise plus (au besoin, 2 migrations séparées).

_Vérifié le 2026-12-08._

## 5. Déploiement

- Merge sur `main` → **rien n'est déployé**. La prod ne bouge que par **`pnpm deploy:prod`**, lancé par David ou par Claude **sur sa demande explicite** (ADR 0021). Le script crée la version (numéro, CHANGELOG, tag, et la liste « À revérifier » de la page Documentation, `scripts/docs-index/a-reverifier.json` — jamais `pnpm release` à part) sur le dernier état vérifié par la CI, avance `production` jusqu'à ce commit de version dès le tag poussé, puis attend sa CI ; `--essai` montre ce qui partirait. La CI allégée de `main` encore en cours juste après un merge **n'est pas attendue** (2026-11-23) : la CI complète de la version la couvre, et tourne à côté d'elle (groupe de concurrence propre aux commits de version dans `quality.yml`).
- **Migrations d'abord** : avant de créer la version (et avec `--essai`), le script compare les migrations du commit à livrer à celles jouées en prod, en lecture seule. Une migration en attente arrête tout. Oubliée → `pnpm db:migrate`, puis relancer. Destructive, à jouer après la mise en prod → `pnpm deploy:prod --migration-apres <horodatage>` : elle seule passe, et le script rappelle de la jouer à la fin.
- **Puis « prod = dépôt »** : le script compare le schéma de la prod au `database.ts` du commit à livrer (lecture seule, `pnpm db:types:prod` pour le rejouer seul). Un écart arrête tout avant la version : base retouchée hors migration, ou migration modifiée après avoir été jouée. Sauté avec `--migration-apres` (l'écart est attendu ; à rejouer après `pnpm db:migrate`). Types de la prod illisibles (générateur de Supabase changé) → `pnpm deploy:prod --sans-controle-types`, le temps de corriger le contrôle.
- **Vercel retient la version pendant sa CI** (2026-12-24, ADR 0021) : il la construit tout de suite, mais son contrôle de déploiement « CI Summary » n'attribue le domaine qu'une fois la CI verte ; l'ancienne version reste en ligne jusque-là, et la bascule se fait seule. Avant d'avancer `production`, le script relit ce réglage chez Vercel (`scripts/vercel-controle-ci.py`, lecture seule) : absent ou illisible (CLI `vercel` déconnectée, dossier non lié), il le dit et n'avance `production` qu'après la CI verte, comme avant. **Ce contrôle ne se retire jamais du projet Vercel.**
- **CI de la version rouge** (hors plantage connu, ci-dessous) : arrêt ; `production` pointe sur la version, Vercel la retient, l'ancienne reste en ligne. Échec sans lien avec le code → `pnpm deploy:prod --relancer-ci`, qui reprend l'attente puis vérifie le site. Vrai défaut → PR, merge, `pnpm deploy:prod` (version suivante). CI trop longue (45 min) : même état, relancer `pnpm deploy:prod` reprend l'attente. ⛔ Ne jamais relancer la CI d'une version dépassée par une plus récente : son vert pourrait la remettre en ligne (non essayé).
- **Le site ensuite** : une fois la CI verte, le script attend la construction de Vercel, vérifie que le site sert la nouvelle construction et que les pages publiques répondent. Un échec sort en erreur **sans rien défaire** : David décide. `pnpm deploy:prod --verifier` rejoue ce contrôle seul.
- Il tient le verrou « deploy » jusqu'au vert de la CI de la version ([§ 6](#6-qui-applique-quoi)) ; la vérification du site se fait verrou rendu. Un humain n'est pas arrêté par le hook Claude, mais l'est par les hooks git : commit sur `main` et push vers `main` refusés jusqu'à la fin ; un merge de PR par David, lui, passe : il attend la fin.
- CI rouge sur le **plantage connu** des tests navigateur (« Browser connection was closed ») : le script relance les jobs rouges lui-même, **sous le verrou**, au plus 2 fois. Échec qu'il ne reconnaît pas mais sans lien avec le code : **`pnpm deploy:prod --relancer-ci`**, jamais une relance à la main — hors verrou, les merges l'annulent en attente (un seul run en attente par ref ; 2026-11-02, v0.63.0). Vraie erreur : arrêt, verrou rendu, correction par une PR.
- Ce qui attend la prod : `git log --first-parent origin/production..origin/main`.
- **Previews OFF** : le job Build de la CI valide le build. Surveiller le déploiement (`get_deployment` → `READY`) et **vérifier en prod** tout changement visible des élèves.

### Mise en prod à risque → maintenance

Pour un changement de schéma **non rétro-compatible** ou un gros cutover :

1. `pnpm maintenance:on` (génère un secret de bypass, redéploie).
2. Merge → déploiement → migrations **dans le bon ordre** ([§ 4](#4-base-de-données)).
3. **Vérifier via le bypass opérateur** (`/?bypass=<secret>`, cookie valable 8 h).
4. `pnpm maintenance:off`.

⚠️ **Pas de `maintenance:on` ni `:off` pendant qu'une version est retenue par Vercel** (CI de la version en cours ou rouge, [§ 5](#5-déploiement)) : le script redéploie le dernier déploiement de production prêt, qui serait la version retenue, et ce redéploiement attendrait lui aussi la CI. Non essayé (2026-12-24) : passer en maintenance avant `deploy:prod`, ou après la bascule.

### Hotfix

Même flux, expédié : `fix/<slug>` → fix **+ test de non-régression** → PR → CI verte → merge → deploy (sur demande de David). Maintenance si le bug touche les données.

### Retour arrière Vercel (Instant Rollback)

**Jamais vers une version dont le code dépend de ce qu'une migration a retiré depuis.** Le retour arrière ne ramène que le code ; la base garde son schéma. Une table, une colonne, une policy ou un droit retirés après cette version la cassent, souvent en silence (une écriture refusée par la RLS rend zéro ligne).

- **Plancher au 2026-10-19 : v0.39.0** (non revérifié le 2026-12-08 : les retraits postérieurs demandent une lecture migration par migration). Migration `20261017090100` : l'élève n'écrit plus lui-même `student_buddies` ni `srs_review_sessions` ; le code d'avant v0.39.0 le faisait (choix du Palotin, XP, série, séances de révision). Plancher précédent : v0.35.0 (migration `20261016103800`, ancien système de versions des modèles de chapitre).
- **Vérifier avant tout retour arrière vers `vX`** : lister les migrations ajoutées depuis `vX` qui retirent quelque chose :
  ```bash
  git diff --name-only --diff-filter=A vX origin/production -- supabase/migrations \
    | xargs grep -liE '^[^-]*(drop (table|column|policy|function)|revoke|rename)'
  ```
  Un résultat → lire son en-tête : si le code de `vX` utilise ce qui a été retiré, pas de retour arrière vers `vX` ; corriger en avant (hotfix).
- Une migration qui retire quelque chose relève le plancher : mettre à jour la ligne ci-dessus dans la même PR.

_Vérifié le 2026-12-08._

## 6. Qui applique quoi

Une règle tenue par un garde-fou ne dépend pas de la mémoire de chaque session. Le hook Claude n'arrête que Claude, jamais un humain ; les hooks git arrêtent tout le monde (un humain peut les sauter par `--no-verify`, une session Claude jamais).

| Règle                                                                                                                                                                                                                                                                                    | Appliquée par                                                                                                                                                                                                                                                                       |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Commandes qui perdent du travail (`reset`, `rebase`, `clean`, `revert`, `restore`, `checkout --`, `checkout .`, `stash drop/clear`, `branch -D`, push forcé, `worktree remove --force`, `rm`, `mv`)                                                                                      | Liste `ask` de `.claude/settings.json` (confirmation de David) ; le hook Claude demande aussi pour `--force` ou `-D` placés n'importe où                                                                                                                                            |
| Sur `main` : pull qui fusionne, merge non fast-forward, `git add -A` / `-u` / `.` sans chemin, `git commit -a`                                                                                                                                                                           | Hook Claude `.claude/hooks/garde-commandes.py` (refus), à travers `cd` et `git -C`                                                                                                                                                                                                  |
| `2>/dev/null` sur `git add` ; `--no-verify` au commit ou au push                                                                                                                                                                                                                         | Hook Claude                                                                                                                                                                                                                                                                         |
| Suppression de branche chaînée à `gh pr merge` ; `pull --rebase` d'une autre branche sur une branche déjà poussée ; merge par `gh api` (toujours, `gh pr merge` est la voie gardée)                                                                                                      | Hook Claude                                                                                                                                                                                                                                                                         |
| Pendant `deploy:prod` : ni merge de PR, ni commit ou push vers `main`, depuis n'importe quel worktree                                                                                                                                                                                    | Verrou noyau « deploy » (`scripts/lib/lock.py`, relâché à la fin quoi qu'il arrive ; un second `deploy:prod` sort en exit 2, `--essai` ne le prend pas) + hook Claude + pre-commit / pre-push `scripts/garde-deploy-en-cours.sh` (toute forme de commit ou de push, au moment même) |
| Pas de commit sur un `main` en retard sur `origin/main`                                                                                                                                                                                                                                  | Pre-commit `scripts/garde-main-a-jour.sh` (`git fetch`, 5 s au plus ; hors ligne il laisse passer ; le commit qui conclut un merge, un cherry-pick ou un revert passe)                                                                                                              |
| Formatage et oxlint des fichiers indexés                                                                                                                                                                                                                                                 | Pre-commit (`lint-staged`)                                                                                                                                                                                                                                                          |
| Aucun secret ni adresse réelle dans les lignes ajoutées (données d'élèves mineurs, dépôt public) ; aucun nom interdit, lignes et chemins ([§ noms interdits](#noms-interdits))                                                                                                           | Pre-commit `scripts/garde-donnees-sensibles.ts --staged` + CI sur la PR (`--depuis` la base) ; exception sur la ligne : `garde-donnees:ok (raison)` ; ne voit pas un prénom                                                                                                         |
| Conventional commit, en-tête ≤ 100 ; aucun nom interdit (règle `nom-interdit`, [§ noms interdits](#noms-interdits)) ; aucune signature ni lien de l'outil (règle `mention-outil`) ; branche, titre et corps de PR : **discipline**                                                       | Commit-msg (`commitlint`)                                                                                                                                                                                                                                                           |
| Horodatages des migrations ; formatage et lint rapide de ce que le push ajoute ; liens, renvois et couverture de la doc ; code modifié ⇒ doc modifiée ; filtre de chemins de l'intégration                                                                                               | Pre-push                                                                                                                                                                                                                                                                            |
| Horodatages des migrations contre `origin/main` au moment du merge                                                                                                                                                                                                                       | Porte de la CI (job « Porte de la CI ») ; `pnpm check:migrations --pr <n>` avant `gh pr merge` : **discipline**                                                                                                                                                                     |
| CI verte avant merge                                                                                                                                                                                                                                                                     | Checks requis de GitHub sur `main`                                                                                                                                                                                                                                                  |
| CI rouge d'une mise en prod : relance sous le verrou, jamais à la main                                                                                                                                                                                                                   | `deploy:prod` lui-même pour le plantage connu « Browser connection was closed » (2 relances) ; `--relancer-ci` pour le reste : **discipline**                                                                                                                                       |
| `pnpm release` seul ; `deploy:prod` seulement sur demande de David                                                                                                                                                                                                                       | Hook Claude pour le premier ; **personne** pour le second (CLAUDE.md)                                                                                                                                                                                                               |
| Doc pure vérifiée mécaniquement, `git status -sb` propre, arrêt sur échec (R2), fichiers non suivis (R4), prettier ciblé (R5), aucune mention Claude dans le corps d'une PR, revue, ordre des migrations par rapport au déploiement (additive / destructive), plancher du retour arrière | **Personne** : discipline                                                                                                                                                                                                                                                           |

_Vérifié le 2026-12-08._

## Noms interdits

La plateforme dont on reprend des idées d'exercices ne doit laisser **aucune trace** dans le
dépôt : messages de commit, chemins, contenu des fichiers (David, 2026-11-21). Le dépôt ne
contient ni ces noms ni leur empreinte : `scripts/noms-interdits.cjs` les lit hors du dépôt.

- **En local** : `~/.config/chiphre/noms-interdits`, une racine par ligne (`#` = commentaire).
  Absent → le hook `commit-msg` et la garde du pre-commit **refusent tout** (une garde muette
  serait pire). La liste des racines est dans la mémoire privée de Claude.
- **En CI** : secret GitHub `NOMS_INTERDITS` (racines séparées par des virgules), lu par l'étape
  « Guard données sensibles ». Dependabot n'a pas les secrets du dépôt : lui seul s'en passe.
- **Comparaison** : `%XX` décodés, accents retirés, minuscules, lettres seules. Espaces, tirets,
  chiffres et ponctuation ne cachent donc pas un nom. Une racine trop courte attrape des phrases
  ordinaires (« Luciole Math, à l'écran ») : la vérifier sur tout l'arbre avant de l'ajouter.
- **Aucune exception** : le marqueur `garde-donnees:ok` ne s'applique pas aux noms.
- Les exercices de cette plateforme se lisent dans une copie locale nettoyée, hors du dépôt
  (skill `idees-rubrique`).
