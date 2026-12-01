# Chantier « cross-spawn-audit » — correctif de cross-spawn 7.0.x (GHSA-ghv9-86vm-4v8m)

> Né du chantier [automatismes-lycee-evolutions](../archive/wip/automatismes-lycee-evolutions/automatismes-lycee-evolutions-progress.md)
> (§ 7), dont l'avis a bloqué la CI le 2026-12-01. Procédure suivie :
> [failles-de-dependances.md](../pratiques/failles-de-dependances.md).

## Reprendre ici

_Mis à jour le 2026-12-01, après #3544._

- **État** : avis ignoré par `auditConfig.ignoreGhsas` jusqu'au correctif (#3544, mergée) ; override
  `cross-spawn@7: ^7.1.2` commité localement sur `fix/cross-spawn-audit` (non poussé, sans `pnpm-lock.yaml`) ·
  **Prochaine action** : **pas avant le 2026-12-02 04:00** (7.1.2 publiée le 2026-11-29 03:57, `minimumReleaseAge`
  de 3 jours) : dans `../ubumaths-wt-cross-spawn-audit`, `git merge origin/main`, retirer
  `GHSA-ghv9-86vm-4v8m` de `auditConfig.ignoreGhsas` (et la section si elle devient vide), `pnpm install`,
  commiter `pnpm-lock.yaml`, vérifier `pnpm why cross-spawn --prod` (7.1.x) et
  `pnpm audit --audit-level critical --prod` = 0, ligne « Suite » de l'historique de `failles-de-dependances.md`,
  PR, `pnpm pr:merger` · **En attente de David** : rien · **Pièges en cours** : pas d'exemption
  `minimumReleaseAgeExclude` (choix de David) · **Worktree / branche** : `../ubumaths-wt-cross-spawn-audit`,
  `fix/cross-spawn-audit`.

## 1. Historique

- 2026-12-01 : avis critique GHSA-ghv9-86vm-4v8m (injection de commande sous Windows) sur `cross-spawn` 7.0.6,
  par `@vercel/functions` → `execa` 5 ; CI « Security Audit » rouge sur toutes les PR. Tri : pas exploitable
  (Linux, arguments hors élèves). David : attendre 7.1.2 sans exemption, ignorer l'avis d'ici là (#3544, avec la
  procédure générale).
