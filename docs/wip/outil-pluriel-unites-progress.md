# Chantier `outil-pluriel-unites` — outil 110

## Reprendre ici

_Mis à jour le 2026-12-01, phase 0 envoyée._

- **État** : phase 0 de l'outil 110 envoyée à David, rien codé · **Prochaine action** : coder selon sa réponse
  (tests rouges d'abord, `src/lib/mathAST/latex-generator.ts`) · **En attente de David** : réponse à la phase 0
  (questions A à C ci-dessous) · **Pièges en cours** : lot mathAST `encadrements` en cours (règle 1 : ce lot touche
  le générateur LaTeX de mathAST, pas l'équivalence) · **Worktree / branche** : `../ubumaths-wt-outil-pluriel-unites`,
  `feat/outil-pluriel-unites`

## Outil 110

Ligne d'`outils-manquants.md` : la bonne réponse affichée écrit « 6 semaine 3 j », « 3 an 5 mois ». Décision de
David (2026-11-30) : « s » aux seuls noms écrits en entier (semaine, an) dès 2, jamais aux symboles (j, h, min, s),
« mois » invariable ; trouver d'abord d'où vient l'affichage et mesurer ce que ça change sur les modèles existants.

### D'où vient l'affichage (2026-12-01)

Un seul endroit : le générateur LaTeX de mathAST écrit une grandeur `6~\unit{semaine}` avec l'unité **telle que
l'auteur l'a écrite** (`format(node.unit, 'original')`, `latex-generator.ts`, `visitUnitSpans` et `generateUnit`),
puis `units/display.ts` la traduit en `\mathrm{semaine}`. Bonne réponse affichée, énoncés (`{{…}}`) et corrigés
passent tous par là. Sonde (vitest jetable) :

- `6[semaine]+3[j]` → `6 semaine + 3 j` ; `3[an]+5[mois]` → `3 an + 5 mois` ; `2[an]` → `2 an` ;
- `6[semaines]+3[j]` → `6 semaines + 3 j` ; `3[ans]` → `3 ans` (l'écriture de l'auteur est gardée) ;
- `2[h]+15[min]` → `2 h + 15 min`.

### Mesure sur les modèles (2026-12-01)

Le MCP Supabase de prod refuse l'accès (jeton) : mesure sur la base locale (copie du 2026-11-30, 3 077 modèles dont
2 676 publiés). **Aucun modèle n'écrit `[semaine]`, `[an]`, `[ans]`, `[année]`, `[mois]` ni `[j]`** (deux faux
positifs : `liste[j]` en Python). Les durées longues des modèles existants sont écrites en texte (`\text{heures}`,
« années »), que l'outil ne touche pas. Changement attendu sur les modèles en prod : **aucun** ; l'outil sert les
modèles à venir (6-159, N3 du chantier `idees-6e-durees`).

### Phase 0 (envoyée le 2026-12-01)

Voir le message à David : A (quels noms), B (cas limites : décimaux, 1, valeur non numérique), C (où : partout où
mathAST écrit une grandeur).
