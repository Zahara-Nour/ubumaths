# Chantier `outil-pluriel-unites` — outil 110

## Reprendre ici

_Mis à jour le 2026-12-01, outil 110 codé._

- **État** : outil 110 codé, tests verts, revue Opus faite (signe `+`, touches au pluriel corrigés), PR ouverte · **Prochaine action** : PR →
  `pnpm pr:merger`, puis ligne 110 au § 4 « Livré » et clôture du lot · **En attente de David** : rien ·
  **Pièges en cours** : « année » ne s'écrit pas en unité (parseurs sans lettres accentuées) : hors outil ·
  **Worktree / branche** : `../ubumaths-wt-outil-pluriel-unites`, `feat/outil-pluriel-unites`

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

**David : « je te suis » (2026-12-01).**

### Réalisation (2026-12-01)

- `mathAST/units/plural.ts` (`agreeUnitWriting`), appelé par `latex-generator.ts` (`visitUnitSpans`,
  `generateUnit`) : `{6[semaine]}{3[j]}` → `6 semaines 3 j`, `{3[an]}{5[mois]}` → `3 ans 5 mois`, `1[ans]` →
  `1 an`, `1.5[an]` → `1,5 an`, `-3[an]` → `−3 ans`, `x[an]` inchangé ; jour, heure, minute, seconde écrits en
  entier aussi (même règle de David : noms écrits en entier).
- Alias `minutes`, `secondes` ajoutés (`UNIT_ALIASES`) pour que l'écriture rendue se relise.
- **Écart à la phase 0** : « année » abandonnée, le parseur maison refuse les lettres accentuées dans une unité
  (`3[année]` → « Expected ']' after unit ») : aucun auteur ne peut l'écrire, rien à accorder.
- Tests : `latex-generator-pluriel-unites.test.ts` (26, rouges avant) ; suites mathAST + questions vertes
  (11 173) ; `check:incremental` 0 erreur ; cliquet tenu ; doc `systeme/grandeurs.md` § Écrire.
- Écran : aucun modèle n'écrit ces unités (mesure ci-dessus) ; la console de l'Atelier (Chrome par le lien du
  tailnet) n'a pas pris la frappe de l'extension. Texte d'affichage vérifié : `6~\mathrm{semaines}~3~\mathrm{j}`,
  même rendu que `\mathrm{km}`.
