# Lot d'écarts `atelier-lois` — journal

## Reprendre ici

_Mis à jour le 2026-12-06, après #3707._

- **État** : lot fini, L151 corrigé et barré au registre (#3707). Journal archivé.

---

## L151 (2026-12-06)

- **Vérifié** : `binomiale X 10 0,3 ; P(X\le4)` au champ → refus « probabilités : écrire P(X = 3)… » ;
  idem `seuil P(X>k)\le 0,05`, et les options `P(…)` des lois géométrique et normale.
- **Cause** : `calcTextOf` laisse `\le`, `\geq`, `\leqslant`, `\left(` ; la probabilité tapée
  seule passe par `eventText` (`law-commands.ts`), les options d'une ligne de loi non.
- **Correctif** : `lawOptions` passe chaque option par `eventText` (toutes les lois d'un coup).
  Lot sans décision : la réponse est celle de la même ligne tapée en texte.
