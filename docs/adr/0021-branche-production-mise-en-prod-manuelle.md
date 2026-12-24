# 0021 — La prod se met à jour à la main, par la branche `production`

- **Statut** : acceptée
- **Date** : 2026-10-10 · **Décidée par** : David

## Contexte

Jusqu'ici, `main` était la prod : chaque merge déclenchait un build Vercel. Du 30/09 au 10/10, il y a
eu 734 pushes sur `main`, dont 451 avec du code, soit ~45 builds de prod par jour. Trois limites du
plan gratuit en ont souffert :

- le quota de 100 déploiements par jour (prod gelée 10 h le 2026-09-30) ;
- les 10 Go de stockage (alerte 100 % le 2026-10-10) ;
- un seul build à la fois, donc une file d'attente.

Surtout, chaque merge partait en prod sans autre décision que « la CI est verte ».

David voulait que les mises à jour du site ne se fassent que manuellement. La première idée était
une branche `dev` qui recevrait les PR. Elle aurait obligé à rebrancher toutes les PR, les commits
de doc et les relectures du Shtam, ainsi que CLAUDE.md, les agents et les hooks. Il a retenu
l'inverse.

## Décision

- **`main` reste la branche de travail.** PR, CI, commits de doc et worktrees ne changent pas.
  Un merge sur `main` ne déploie plus rien.
- **Vercel ne déploie que la branche `production`**
  (`git.deploymentEnabled = { "**": false, "production": true }`, branche de production du projet
  Vercel = `production`).
- **`pnpm deploy:prod`** (`scripts/deploy-prod.sh`) fait une mise en prod complète, **toujours avec une
  nouvelle version** (demande de David) :

  1. il part du dernier commit de `main` dont « CI Summary » est vert, en enjambant les commits de
     doc sans CI qui le suivent ;
  2. il crée la version (`pnpm release` : numéro, CHANGELOG, tag) et la pousse sur `main` ;
  3. il attend que la CI de ce commit de version soit verte (depuis le 2026-11-01, c'est la seule CI
     complète de `main` : un push ordinaire de `main` n'a que typecheck et build, le reste a tourné
     sur la PR) ;
  4. il avance `production` jusqu'à lui, en avance rapide seulement.

  Il refuse : main local pas à jour, CI rouge, code sans CI, production divergente. **Amendement du
  2026-11-23 (David)** : une CI allégée de `main` encore en cours n'est plus attendue ni refusée ;
  la version est créée dessus, et sa CI complète (étape 3), qui tourne à côté (groupe de
  concurrence propre aux commits de version), reste la garde de la prod.
  Rien de nouveau : ni version, ni prod. CI de la version rouge : la version reste, la prod ne bouge
  pas, et une relance réutilise ce commit déjà tagué. `--essai` montre sans rien créer.

  **Amendement du 2026-12-24 (David) : `production` avance dès le tag, Vercel retient la version.**
  Les étapes 3 et 4 sont inversées : sitôt la version poussée, le script avance `production`, puis
  attend la CI. Vercel construit pendant la CI (3 minutes gagnées par mise en prod) et son contrôle
  de déploiement « CI Summary » bloque l'attribution du domaine tant que la CI n'est pas verte. Ce
  qui tient la règle « rien en ligne sans la CI complète de la version », c'est donc ce réglage du
  projet Vercel, et plus l'ordre du script. Trois conséquences :

  - avant d'avancer `production`, le script relit ce réglage chez Vercel
    (`scripts/vercel-controle-ci.py`, lecture seule). Contrôle absent ou illisible : il le dit et
    garde l'ordre d'avant, CI verte d'abord ;
  - la CI de la version ne peut plus comparer avec `origin/production`, qui vaut déjà la version
    elle-même : le Lint prend pour base la dernière version à la CI verte
    (`scripts/ci-base-version-verte.sh`) ;
  - CI de la version rouge : la version reste, `production` pointe dessus, Vercel la retient et
    l'ancienne version reste en ligne. Relancer `deploy:prod` reprend l'attente (ou relance la CI
    avec `--relancer-ci`), et Vercel bascule seul au vert. Vrai défaut : PR, merge, nouveau
    `deploy:prod`, qui crée la version suivante.

  Essai du 2026-12-24 sur la v0.175.0 : version construite et retenue pendant la CI, CI annulée
  (contrôle en échec, ancien site en ligne), CI relancée, bascule seule 2 secondes après le vert.
  Limite non essayée : relancer au vert la CI d'une vieille version retenue, alors qu'une plus
  récente est en ligne, pourrait remettre la vieille en ligne. On ne relance donc jamais la CI
  d'une version dépassée.

- **Qui lance `deploy:prod`** : David, ou Claude à sa **demande explicite**. Jamais Claude de sa
  propre initiative, même CI verte.
- **Migrations** :
  - une migration additive passe au merge (`db:migrate` depuis `main`) ; la base est alors en avance
    sur le code en prod, sans risque ;
  - une migration destructive attend que le `deploy:prod` qui livre le code n'en dépendant plus soit
    en prod.
- La branche `production` est protégée sur GitHub : ni force-push, ni suppression.

## Conséquences

- Quelques builds par jour au lieu de ~45 : plus de souci de quota ni de stockage.
- Un correctif urgent demande un geste de plus (`pnpm deploy:prod` juste après le merge).
- « Fusionné » ne veut plus dire « en prod ». Pour savoir ce qui attend :
  `git log --first-parent origin/production..origin/main`.
- Les Deployment Checks de Vercel (« CI Summary ») restent en place. Jusqu'au 2026-12-24, le commit
  livré avait déjà sa CI et la promotion était immédiate ; depuis, ce sont eux qui retiennent la
  version pendant sa CI (amendement ci-dessus) : **ne jamais retirer ce contrôle du projet Vercel**.
- Le script `vercel:deploy` (`vercel --prod` depuis l'arbre local) est retiré : il contournait
  `production` et la CI.
