---
title: Lot d'écarts conformite-textes
date: 2026-12-18
status: en cours
---

# Lot d'écarts `conformite-textes`

## Reprendre ici

- **État** : lot pris le 2026-12-18 (V264, D49, L172, M73) ; rien de corrigé encore.
- **Prochaine action** : vérifier chaque écart dans le code (périmé ? déjà corrigé ?), puis
  M73 (code mort) et L172 (requireConsent), puis V264 (texte de la politique) et D49 (polices
  hébergées chez nous, registre des sous-traitants).
- **En attente de David** : rien ; V264 : phrases à lui montrer avant le merge (décision du
  2026-12-13).
- **Pièges** : M73 touche OAuth Google (scope `gmail.send`) et une colonne de base : ne rien
  supprimer en base sans s'arrêter (migration destructive) ; données d'élèves → revue
  `security-auditor` pour L172.
- **Worktree** : `../ubumaths-wt-ecarts-conformite-textes`, branche `fix/ecarts-conformite-textes`.

## Écarts du lot

- V264 · texte de la politique de confidentialité (cookies, âges) ; tranché le 2026-12-13.
- D49 · services tiers qui reçoivent l'IP des élèves ; tranché le 2026-12-13.
- L172 · `vip-cards/exchange` sans `requireConsent`.
- M73 · code mort (scope `gmail.send`, `parent_email`, `SENTRY_DSN`) et commentaire faux.

## Journal

### 2026-12-18

- Lot ouvert par `pnpm ecarts lancer` ; journal créé.
