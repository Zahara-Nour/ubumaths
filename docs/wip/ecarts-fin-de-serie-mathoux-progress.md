---
title: Lot fin-de-serie-mathoux — retour au chapitre lent après une série (V439)
date: 2026-12-29
status: phase 0 à valider
---

# Lot `fin-de-serie-mathoux` (V439)

## Reprendre ici

_Mis à jour le 2026-12-29._

- **État** : cause établie dans les journaux de prod, phase 0 écrite, rien codé.
- **Prochaine action** : après la validation de David, tests d'intégration rouges, puis migration.
- **En attente de David** : validation de la phase 0 ci-dessous.
- **Pièges** : la vue du prof partage `computeCollection` ; ses badges passent par un autre calcul. Le filtre « publié » doit être dans la fonction : la RLS laisse le prof lire les brouillons. PostgREST tronque à 1 000 lignes.
- **Worktree / branche** : `../ubumaths-wt-ecarts-fin-de-serie-mathoux`, `fix/ecarts-fin-de-serie-mathoux`.

## Mesures (journaux de prod, 2026-12-29)

- Fin de série : `fetchMathouNews` → `GET /api/student/mathoux` → `computeCollection`
  (`src/lib/server/mathoux/collection.ts`).
- `fetchPublishedTagPages` : 19 lectures simultanées par calcul ; la plus lente prend 2 à 15 s selon le
  passage ; 750 ms en moyenne sur 1 890 appels (`pg_stat_statements`).
- Puis une vingtaine de lectures de `student_point_state` (jusqu'à 0,5 s) et `my_point_badges` (jusqu'à 4 s, base saturée).
- Retour au chapitre pendant le calcul, vers 16 h 35 : environ 11 s de lectures. Hors calcul : 1 à 1,5 s.
- Pourquoi maintenant : 2 288 points travaillables sur 2 540 tous niveaux (6 629 tags publiés), contre
  31 pour un parcours de Tle spé au 2026-10-18. Le commentaire « ≈ 30 en Tle spé, pas 1 600 » est périmé.

## Phase 0 (à valider par David)

- **Nominal** : même carte des nouvelles des Mathoux en fin de série, mêmes naissances, croissances,
  étoiles et gidouilles ; le retour au chapitre n'attend plus derrière ce calcul.
- **Nominal** : la page Chatterie et la vue du prof montrent la même chose qu'avant.
- **Limite** : clic avant la fin du calcul : le chapitre s'ouvre ; ce qui se passe pour la nouvelle
  reste comme aujourd'hui.
- **Limite** : un brouillon ne rend toujours pas un point travaillable, prof compris.
- **Erreur** : calcul en échec : pas de carte, les résultats de la série restent affichés.
- **Accès** : qui pourra lire quoi, qu'il ne pouvait pas lire avant ? Personne. Fonction
  `security invoker`, sous la RLS actuelle, refusée à `anon`.

## Solution prévue

1. Une fonction en base rend en un appel les modèles publiés des points du parcours (19 lectures → 1).
2. Les états de l'élève lus par élève et par pages, sans découper par points (une vingtaine → 1 ou 2), sans migration.
3. Mesurer avant et après sur un volume égal à la prod, base locale.

Hors du lot, à décider après mesure : les lectures en série de `student/cours/[chapterId]/+page.server.ts`.
