# Chantier « cross-spawn-audit » — correctif de cross-spawn 7.0.x (GHSA-ghv9-86vm-4v8m)

> Né du chantier [automatismes-lycee-evolutions](../automatismes-lycee-evolutions/automatismes-lycee-evolutions-progress.md)
> (§ 7), dont l'avis a bloqué la CI le 2026-12-01. Procédure suivie :
> [failles-de-dependances.md](../../../pratiques/failles-de-dependances.md).

## Reprendre ici

_Mis à jour le 2026-12-07 : chantier clos._

- **État** : clos. 7.1.2 installée par Dependabot (#3668) ; avis retiré de `ignoreGhsas`, exemption 7.1.0 retirée, plancher `^7.1.2` (branche `fix/cross-spawn-fin`). Branche `fix/cross-spawn-audit` abandonnée (override jamais poussé, rendu inutile par #3668).

## 1. Historique

- 2026-12-01 : avis critique GHSA-ghv9-86vm-4v8m (injection de commande sous Windows) sur `cross-spawn` 7.0.6,
  par `@vercel/functions` → `execa` 5 ; CI « Security Audit » rouge sur toutes les PR. Tri : pas exploitable
  (Linux, arguments hors élèves). David : attendre 7.1.2 sans exemption, ignorer l'avis d'ici là (#3544, avec la
  procédure générale).
- 2026-12-07 : Dependabot avait installé 7.1.2 (#3668, 2026-12-05) sans retirer l'avis ignoré ; fin faite sur `fix/cross-spawn-fin` (ligne `ignoreGhsas`, exemption 7.1.0, plancher `^7.1.2`, historique de `failles-de-dependances.md`), chantier archivé.
