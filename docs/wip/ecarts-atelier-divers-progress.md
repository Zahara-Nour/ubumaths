---
title: Lot d'écarts atelier-divers
date: 2026-12-18
status: en cours — phase 0 des bugs visibles posée, en attente de David
---

# Lot `atelier-divers`

## Reprendre ici

- **État** : correctifs commités (9d9ff37e32), tests verts, revue `code-reviewer` en cours ; PR
  pas encore ouverte. Tous les écarts traités sauf `w = 5` sur une liste (V257, 2e moitié).
- **Prochaine action** : revue → PR → `pnpm pr:merger` ; après merge, barrer au registre.
- **En attente de David** : V257, `w = 5` après la liste `w` : refus (A) ou nombre 5 (B) ? Question
  posée le 2026-12-18 ; « je te suis » n'y a pas répondu (pas de recommandation faite).
- **Pièges** : une liste `=ALEA.ENTRE.BORNES(1;6) ; 2` est coupée au `;` de l'appel (formule en
  erreur) ; pas de cas réel, non inscrit.
- **Worktree** : `../ubumaths-wt-ecarts-atelier-divers`, branche `fix/ecarts-atelier-divers`.

## Écarts du lot

V253, V268, V257, V258, V266, L166, L179, M69, M75, C50, C53, C56.

## Vérification (2026-12-18)

`pnpm math` sur la branche :

- `.asymptotes a/x`, `.asymptotes 1/x+a`, `.tangente a x^2 en 1` → « Je n’ai pas su lire cette
  expression » (V253, V268 confirmés).
- `x/x avec x ≠ 0` → `x/x` (L179 confirmé).
- `w = 3 ; 4` puis `w(x) = x` → `w = x`, puis `w` → « w est une liste » ; idem avec `w = 5`
  (V257 confirmé, les deux cas).
- `20°C` → `20C°` ; `20 °C` → `20 °C` (V258 confirmé).
- V266 : la barre réelle a 4 boutons à droite (Console, Partager, Réglages, Plein écran), la
  silhouette en compte 3.

## Phase 0 (posée le 2026-12-18 ; « je te suis » de David : 1, 3, 4 et le refus de `w(x) = x` validés)

1. V253/V268 : `.asymptotes a/x` dit « Le résultat dépend de a… » (le refus du moteur), comme
   `.résoudre`.
2. V257 : liste `w` redéfinie en fonction (`w(x) = x`) → refus comme entre nombre et fonction ;
   et `w = 5` ?
3. V258 : `20°C` collé → `20 °C`, comme écrit avec espace.
4. V266 : silhouette à 4 boutons à droite.

C56 : plus rien à trancher, `vars` / `fns` servent à `.valeurs` / `.fonctions`
(`line.ts:1755-1756`, vérifié à la sonde) → on les garde, seul le commentaire d'expand est faux.

## Ce qui a été fait (2026-12-18)

- **V253, V268** : `line.ts`, refus `PARAMETER_DEPENDS` transmis pour toute commande.
- **V257** (moitié `w(x) = x`) : `definition.ts`, refus « « w » est déjà une liste : supprime-la… ».
- **V258** : `degrees.ts`, `GLUED_TEMPERATURE` : `20°C` → `20 °C`.
- **V266** : `TOOLS_RIGHT = 4` ; commentaires `atelier-file.ts`, `to-python.ts` corrigés. Pas vu à
  l'écran : la silhouette ne s'affiche que pendant le chargement (constante seule).
- **L166** : `drawsAtRandom` (`formula.ts`), lu comme la grille calcule. Un test reposait sur une
  liste mal lue (`=ALEA.ENTRE.BORNES(1;6) ; 2`), remplacée par `=ALEA() ; 2`.
- **L179** : `withHypotheses`, `output` suit la réponse pour une ligne de calcul. La 2e moitié
  (`x[km]+500[m]` gardé tel quel) : « à voir », pas de cas réel, non poursuivie.
- **M69** : alias `figureSummaryOf` retiré. `constructionSummaryOf` gardé : cinq fichiers de
  tests s'en servent comme sonde (le registre n'en citait qu'un).
- **M75** : paramètre `computed` retiré. La 2e moitié (écho d'une ligne à `binomialecumul`) :
  « à vérifier », pas de cas réel, non poursuivie.
- **C50, C53, C56** : commentaires corrigés ; `vars` / `fns` gardés (servent `.valeurs`,
  `.fonctions`).
