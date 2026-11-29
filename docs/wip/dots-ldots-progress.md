# Chantier `dots-ldots`

## Reprendre ici

_Mis à jour le 2026-11-29, ouverture du chantier._

- **État** : chantier ouvert sur demande de David (« fais le maintenant », après #3401) : remplacer les `\dots` des modèles de questions, que MathLive ne rend pas (commande brute surlignée ; il connaît `\ldots` et `\cdots`). Rien de modifié encore.
- **Prochaine action** : mesurer (fichiers, occurrences, modèles publiés en prod / brouillons / absents), puis remplacer et migrer.
- **En attente de David** : rien.
- **Pièges en cours** : scripts sur `.env` (PROD) ; un modèle publié ne change que par migration de contenu (`scripts/questions/migration-contenu.ts --dir <chemin RELATIF>`) ; `migration list --linked` avant `db:migrate`.
- **Worktree / branche** : `ubumaths-wt-dots-ldots` · `fix/dots-ldots`.

---

## Historique

### 2026-11-29 — origine

Trouvé en vérifiant à l'écran 834c734f v6 (chantier `idees-2de-calcul-litteral`, #3401) : `x=\dots`
rendu en commande brute ; corrigé là-bas en `\ldots`. 64 autres `\dots` dans `scripts/questions/`.
