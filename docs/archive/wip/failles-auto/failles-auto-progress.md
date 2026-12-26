# Chantier `failles-auto` — gestion automatique des failles signalées par GitHub

## Reprendre ici

_Mis à jour le 2026-12-08, après #3764 (chantier clos, journal versé)._

- **État** : chantier **clos**. PR 1 (#3691, auto-merge de Dependabot), PR 2 (#3693, étape « failles » de la nuit),
  PR 3 (#3764, planchers fusionnés + failles du 7 : `tar` 8.1.3) mergées ; #3739 fermée (remplacée par #3764) ·
  **Prochaine action** : aucune · **En attente de David** : rien · **Reste** : rien ; build Vercel avec `tar` 8 vérifié (v0.133.1 en ligne le 2026-12-08) · **Doc
  durable** : `docs/pratiques/failles-de-dependances.md`, `docs/pratiques/tache-de-nuit.md` (étape 4) ·
  **Worktree / branche** : aucun (retirés).

## Relevé (2026-12-05, après la mise en prod v0.132.0)

- GitHub : 23 alertes ouvertes (19 graves, 4 moyennes), **toutes des dépendances de dépendances** : tar (17),
  minimatch (3), dompurify (2), cross-spawn (1). `pnpm audit` : 28 failles (23 graves) ; `--prod` : 6 (3 graves).
- Déjà en place : Dependabot mensuel (groupe patch + mineures, 3 jours d'attente), auto-merge des patch et
  mineures (`dependabot-auto-merge.yml`), audit en CI (critique = bloquant, grave = avertissement), planchers
  `overrides` dans `pnpm-workspace.yaml`.
- Pourquoi elles restent :
  - planchers posés une fois, jamais relevés : `tar: '>=7.5.21'` (correctifs : 7.5.24, 8.0.0, 8.0.2),
    `dompurify@3: ^3.4.12` (3.4.18, 3.5.0) ;
  - **`dependabot-auto-merge.yml` en `startup_failure` sur toutes les PR depuis le 2026-12-02 22 h 52** (dernier
    succès le 2026-12-01) : la PR de sécurité #3668 (cross-spawn) n'a donc pas d'auto-merge ; le fichier n'a pas
    changé, les réglages Actions du dépôt sont « tout permis » ; cause à trouver ;
  - PR groupée #3591 (59 montées) rouge depuis le 2026-12-01 : Lint et types des tests (un type Supabase
    `minesweeper_player_stats.difficulty`) : une seule casse bloque les 58 autres.
- `tar` vient de `@sveltejs/adapter-vercel` → `@vercel/nft` → `@mapbox/node-pre-gyp` : il sert au **build**.
- pnpm 12.6 : `pnpm audit --fix` écrit lui-même les planchers dans `pnpm-workspace.yaml` (`--fix update` :
  réécrit le lockfile sans plancher) ; `--ignore <GHSA>` écarte une faille.

## Phase 0 : comportements (proposée le 2026-12-05)

**A. Tâche hebdomadaire « failles »** (GitHub Actions, le lundi matin, et à la demande)

- Nominal : `pnpm audit --fix`, puis `pnpm install` ; s'il y a un changement, elle ouvre (ou met à jour) **une
  seule** PR `chore(deps): failles du <date>`, dont le texte liste chaque faille corrigée (paquet, gravité,
  version). La CI complète tourne ; verte → merge automatique. Exemple : tar 7.5.22 → plancher `>=7.5.24`.
- Limite : rien à corriger → aucune PR, rien d'écrit. Une PR de la semaine passée encore ouverte → mise à jour,
  pas une deuxième.
- Limite : faille sans version corrigée → pas de plancher possible ; elle reste listée dans la PR (ou dans le
  bilan de nuit, cf. D), sans rien bloquer.
- Erreur : CI rouge → la PR reste ouverte, sans merge ; le bilan de nuit le dit. Le serveur d'audit ne répond
  pas → la tâche échoue sans rien écrire.

**B. Auto-merge de Dependabot réparé et étendu**

- Trouver et corriger la cause du `startup_failure` (essai sur une PR de Dependabot).
- Les PR de **sécurité** de Dependabot (comme #3668) suivent la même règle que les montées : patch ou mineure →
  merge automatique au vert ; majeure → à relire.

**C. PR groupée coupée en deux** : dépendances de l'appli (`dependencies`) d'un côté, outils de dev
(`devDependencies`) de l'autre. #3591 : fermée, Dependabot la refait coupée.

**D. Bilan de nuit** (`pnpm nuit`) : une ligne « failles : N ouvertes (dont G graves), PR failles : verte /
rouge / aucune ».

Rien ne part en prod sans `pnpm deploy:prod` : un merge ne déploie rien.

## Questions à David (phase 0)

1. **Montée majeure forcée par un plancher.** 14 alertes de tar ne sont corrigées qu'en tar 8 (tar 7 → 8 =
   version majeure, qui peut changer son fonctionnement). tar sert au build Vercel. Exemple : la tâche pose
   `tar: '>=8.0.2'` ; si le build de la CI passe, merge automatique ? Recommandation : **non**, un plancher
   majeur ouvre la PR mais attend ta relecture ; patch et mineures seules en automatique.
2. **Failles des outils de dev seulement** (eslint, vitest…, jamais livrés aux élèves) : les corriger aussi ?
   Recommandation : **oui**, même PR (GitHub les compte dans ses 23 alertes).
3. **Fréquence** : chaque lundi ? Recommandation : **oui** (Dependabot reste mensuel pour les montées ordinaires).
4. **#3591** : la fermer pour qu'elle revienne coupée en deux (C) ? Recommandation : **oui**.

## Réponse de David (2026-12-05)

« je te suis », en réponse aux 4 recommandations : (1) un plancher qui force une majeure ouvre la PR sans
merge automatique ; (2) les outils de dev sont corrigés aussi, même PR ; (3) chaque lundi ; (4) #3591 fermée
pour revenir coupée en deux.

## Cause de la panne de l'auto-merge (B)

Depuis le 2026-12-02 ~22 h 50 UTC, GitHub bloque par défaut le déclencheur `pull_request_target` sur les dépôts
publics, sauf règle « Actions policy » qui l'autorise (exécution sans job, `startup_failure`, « workflow file
issue ») ; dépôts touchés signalés par dizaines (issues GitHub du 2 au 3 décembre). Rien n'a changé dans le
dépôt entre le dernier `skipped` (22 h 39) et le premier échec (22 h 52) ; seul `dependabot-auto-merge.yml`
utilise ce déclencheur.

Correctif choisi : `on: pull_request` (exemple de la doc GitHub « Automating Dependabot with GitHub Actions ») :
sur une PR de Dependabot, le jeton prend les droits de `permissions` ; sur une PR de fork, il reste en lecture.
Écarté : autoriser `pull_request_target` dans les réglages (réglage de sécurité, et moins sûr). Les mises à jour
de sécurité de Dependabot ont le même `update-type` (`version-update:semver-*`) : elles passent par la même règle.

`security-auditor` : aucun finding bloquant ; commentaires corrigés (fetch-metadata ne vérifie que le premier
commit). Noté, non fait : une montée de `dependabot/fetch-metadata` s'exécute avec le jeton en écriture
avant d'être mergée (risque faible : 3 jours de délai, action de GitHub, un seul collaborateur).

C : `dependabot.yml`, groupes `appli-minor-and-patch` (`dependency-type: production`) et `dev-minor-and-patch`.

## Question 5 (A, posée le 2026-12-05)

Une PR ouverte par le jeton de GitHub Actions (`GITHUB_TOKEN`) **ne déclenche pas la CI** (règle de GitHub) :
elle ne pourrait jamais passer au vert. Deux façons :

- (a) **GitHub Actions + un jeton à toi** (jeton personnel à droits fins, ou application GitHub), rangé en secret
  du dépôt par toi : la tâche tourne même Mac éteint ; un secret de plus qui peut écrire dans le dépôt.
- (b) **Le Mac mini, dans la tâche de nuit du lundi** (`pnpm nuit`, déjà lancée chaque nuit à 2 h) : le script
  ouvre la PR avec ton compte `gh`, comme les autres sessions ; aucun secret neuf ; ne tourne que si le Mac est
  allumé.

Recommandation : (b).

David (2026-12-05) : « je suis tes recos ». **Contradiction relevée après coup** : la tâche de nuit est, par
décision de David du 2026-11-25 (`docs/pratiques/tache-de-nuit.md`), un script qui « ne merge rien, n'ouvre
aucune PR ». La question 5 ne le disait pas : la réponse ne tranche pas ce point → question 6.

## Question 6 (posée le 2026-12-05)

Où mettre la tâche du lundi, sans revenir en silence sur la décision du 2026-11-25 ?

- (b1) **Dans la tâche de nuit**, qui ouvrirait alors une PR le lundi : revient sur la décision du 2026-11-25.
- (b2) **Une tâche launchd à part**, le lundi à 6 h (comme le relevé des durées, `local.durees-releve`) :
  `pnpm failles --lancer` ouvre la PR ; la tâche de nuit reste telle quelle et ajoute seulement la ligne D.
- (b3) **Rien d'automatique pour la PR** : la nuit signale (D) ; une commande `pnpm failles` ouvre la PR quand
  on la lance (session ou David).

Recommandation : (b2).

David (2026-12-05) : « je veux la meilleure decision meme s'il faut modifier la regle de nuit. » → choix de
Claude, délégué par David : **(b1), dans la tâche de nuit**, avec une exception écrite à sa règle (« n'ouvre
aucune PR, sauf la PR des failles du lundi »). Pourquoi : ni 4ᵉ tâche launchd ni 2ᵉ worktree (la nuit a le sien),
aucune collision (étapes enchaînées dans un seul processus), un seul bilan et une seule notification.

## PR 1 mergée (#3691, 2026-12-05)

Vu sur la PR : le workflow d'auto-merge démarre de nouveau (`pull_request`, `skipped` hors Dependabot), là où
`pull_request_target` finissait en `startup_failure`. #3591 fermée par Dependabot (« The group that created
this PR has been removed from your configuration »).

## PR 2 : étape « failles » de la nuit (2026-12-05)

- `scripts/nuit/` : 4ᵉ étape, chaque nuit relevé des alertes Dependabot et de la PR des failles ouverte ; le lundi
  (`NUIT_FAILLES_FORCER=1` pour un autre jour), sans PR des failles ouverte : `pnpm audit --fix` → `pnpm install`
  → branche `chore/failles-<date>` → PR ; auto-merge seulement si aucune majeure (planchers ET majeures résolues
  du lockfile, avant / après) ; worktree remis propre (`reset --hard`), sinon panne notifiée.
  `NUIT_SEULEMENT=failles` (essai seulement) : l'étape seule. Doc : `tache-de-nuit.md` (règle « aucune PR, sauf
  celle des failles du lundi »), `failles-de-dependances.md`.
- Écrit par un agent (Sonnet), tests d'abord : 139 verts. `code-reviewer` (Sonnet) : 1 bloquant (worktree laissé
  sale si un hook refuse le commit) et 2 à corriger (plancher `>=` qui résout vers une majeure ; échec de
  `audit --fix` silencieux) → corrigés, tests ajoutés ; points 1 et 4 (hook, branche distante orpheline) relus,
  non joués.
- Essai (`NUIT_SEULEMENT=failles NUIT_FAILLES_FORCER=1 pnpm nuit --lancer --essai`) : 20 alertes (17 graves),
  aucune PR ouverte, planchers que poserait `audit --fix` affichés, worktree de la nuit propre après.
- Mesuré : `pnpm audit --fix` sort en 0 quand il corrige.

## PR 3 : planchers fusionnés (2026-12-08)

- PR des failles du 7 (#3739, ouverte par la nuit) relue : `tar` 7.5.22 → 8 (21 avis), `fast-xml-parser` 5.12.1,
  `minimatch` 11.0.10 ; `tar` ne sert qu'à `@vercel/nft` (build Vercel), Node 22 requis = le nôtre. Go de David
  pour merger ; **conflit** avec #3746 (cross-spawn) sur les deux fichiers.
- **Défaut** (go de David, phase 0 du 2026-12-08 : fusionner, retirer les anciens couverts avec leur commentaire,
  vérifier sur le lockfile) : `audit --fix` écrit un plancher par avis (11 lignes le 7, dont 7 pour `tar`).
  `coveredOverrides` retire A si B du même paquet mène au moins aussi haut et couvre les versions qu'A relève ;
  `removeOverrides` retire les lignes. Résultat du 7 : 11 lignes → 3, `tar: '>=7.5.21'` et `minimatch@10` retirés.
- **Règle de vérification ajustée** (dite à David) : « mêmes versions exactement » refusait le cas réel — la liste
  complète gardait `minimatch@11.0.5` (touché), la fusion le relève en 11.0.10. Règle : aucune version nouvelle,
  chaque version disparue a une version plus haute du même paquet (`lockRegressions`).
- Failles de la semaine refaites sur `origin/main` dans la même PR : `pnpm audit` → « No known vulnerabilities
  found » ; `tar` résout 8.1.3.
- #3764 mergée le 2026-12-08 (CI 21/21 verte, go de David) ; #3739 fermée. Journal versé dans
  `docs/archive/wip/failles-auto/`.
- 2026-12-08 : `deploy:prod` de la v0.133.0 refusé par Vercel (fonction 250,13 Mo : tout `docs/` embarqué par la
  page admin des docs, sans lien avec `tar`) ; corrigé par #3766, **v0.133.1 en ligne**, build avec `tar` 8 vérifié.
