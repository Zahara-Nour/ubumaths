# Lot d'écarts `nuit-verrou-git` (L277)

## Reprendre ici

_Mis à jour le 2026-12-27, après #4704 : lot fini, journal archivé._

- **État** : lot fini. L277 corrigé par #4704, barré au registre.
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Worktree / branche** : retirés.

## Journal

### 2026-12-27

- **Rejoué** avec la commande de la nuit (`git fetch --quiet origin main`, git 2.54) dans un dépôt
  jetable où traîne `refs/remotes/origin/main.lock` : la ligne « …main.lock': File exists. » vient
  en premier, « Another git process seems to be running… » en dernier. `cause` ne gardait que la
  dernière : `gitLockLeft` ne voyait jamais le `.lock`. Écart confirmé.
- `packed-refs.lock`, `index.lock`, `FETCH_HEAD.lock`, `shallow.lock` et `config.lock` ne font pas
  échouer ce `git fetch` ; `index.lock` arrête le `git checkout` qui suit, sans essais répétés.
- **Corrigé** dans `failureLine` (`scripts/nuit/logique.ts`) : la ligne du `.lock` passe devant la
  dernière ligne. Le bilan nomme donc aussi le fichier pour les autres commandes git de la nuit.
  Test sur la sortie entière de git, rouge avant le correctif.
