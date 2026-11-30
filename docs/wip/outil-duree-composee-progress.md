---
title: Chantier outil-duree-composee — case « durée composée » en jours, semaines, mois, années (outil 69)
date: 2026-11-30
status: outil 69 codé, PR à ouvrir
---

# Chantier outil-duree-composee

## Reprendre ici

_Mis à jour le 2026-11-30, avant la PR._

- **État** : outil 69 codé, testé (unités + vrai clavier `e2e/verifs/case-duree-longue.spec.ts`), revue Opus lancée (résultat pas encore noté ici : la relancer si la session a été vidée) · **Prochaine action** : revue → corrections → `git merge origin/main` → PR → `pnpm pr:merger` ; serveur de dev du worktree sur le port 5179 · **En attente de David** : rien · **Pièges en cours** : `mois` = 30 j et `an` = 365 j dans `mathAST/units/definitions.ts` (d'où `calendarExpectedIn`) ; raccourcis MathLive au vrai clavier (`sema\in es`, `a\capées`) défaits par `undoShortcuts` · **Worktree / branche** : `../ubumaths-wt-outil-duree-composee`, `feat/outil-duree-composee`

## Outil 69

Ligne d'`outils-manquants.md` : la case à unité lit `2 h 15 min` (`units/composite-duration.ts`, h, min, s
seulement) ; `2 j 5 h`, `6 semaines 3 j`, `3 ans 5 mois` ne se lisent pas. Besoin : 6-159, modèle N3 du chantier
`idees-6e-durees` (journal archivé, Q2 : une case par unité en attendant cet outil).

Constat dans le code (2026-11-30) : le parseur d'unités connaît déjà `j`, `semaine`, `mois` (30 j), `an` (365 j)
et les pluriels `jours`, `semaines`, `ans` ; c'est la lecture en plusieurs termes et le jugement de la forme qui
manquent, et les touches du clavier (seulement s, min, h).

## Phase 0 (envoyée le 2026-11-30)

Questions posées : A (années-mois à part, 1 an = 12 mois, « 1 mois 3 j » refusé avec « Un mois n'a pas
toujours le même nombre de jours : on ne mélange pas mois et jours. »), B (j, jour(s), semaine(s), sem, mois,
an(s), année(s) acceptés sans remarque), C (réponse dans une seule unité jugée comme pour h-min), D (touches
j/semaine ou mois/an seulement quand l'attendu les écrit). **David : « je te suis » (2026-11-30)** → les quatre
recommandations.

## Réalisation (2026-11-30)

- `composite-duration.ts` : familles, plafonds 60/24/7/12, pluriels des messages (« 6 semaines », « 3 ans »),
  `mixed-families`, `calendarExpectedIn`, `longDurationKeys`, `undoShortcuts`.
- Mesure au vrai clavier (aperçu admin, Playwright) : « 2 j 5 h » → `2\,j\,5\,h` ; « 6 semaines 3 j » →
  `6\,sema\in es\,3\,j` (raccourci `in` → ∈) ; « 3 années 5 mois » → `3\,a\capées\,5\,mois` (`nn` → ∩) ;
  avant `undoShortcuts`, la réponse était jugée fausse (« Unité inconnue »).
- Rendu vu à l'écran (ordi + iPhone, chromium) : Juste / ½ point « forme à améliorer » / Faux avec le message.
- Reste noté, hors outil : la bonne réponse affichée écrit « 6 semaine 3 j » (affichage des unités sans
  pluriel, comme « 2 an ») — à signaler à David.
