# Lot d'écarts `nuit-verrou-git` (L277)

## Reprendre ici

_Mis à jour le 2026-12-27._

- **État** : L277 corrigé sur la branche, PR à merger.
- **Prochaine action** : merger la PR, barrer L277 au registre, clore le lot dans `ecarts-lots.md`, archiver ce journal.
- **En attente de David** : rien.
- **Pièges** : aucun.
- **Worktree / branche** : `../ubumaths-wt-ecarts-nuit-verrou-git`, `fix/ecarts-nuit-verrou-git`.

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
