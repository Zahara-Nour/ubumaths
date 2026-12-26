# automaths-test-lcp — lenteur de `/automaths/test`

## Reprendre ici

_Mis à jour le 2026-12-26, avant l'ouverture de la PR 1._

- **État** : PR 1 (socle du site allégé : « Un souci ? » ne tire plus le moteur de maths) prête sur `perf/automaths-test-lcp`
- **Prochaine action** : étape 2, la page du test elle-même (pistes ci-dessous), après le choix de David
- **En attente de David** : valider les pistes de l'étape 2 ; `deploy:prod` pour livrer la PR 1
- **Pièges** : le relevé #4362 (28 j au 2026-12-20) date d'AVANT la régression du 2026-12-23 : elle n'explique pas ses chiffres, elle s'y ajoute. Bloquer `/api/web-vitals` en mesurant la prod (le script le fait)
- **Worktree / branche** : `../ubumaths-wt-automaths-test-lcp`, `perf/automaths-test-lcp`

## Constat (2026-12-26)

Vraies visites, 28 jours : LCP p50 2,6 s, p75 4,0 s, p90 5,5 s ; sur mobile p75 5,4 s (47 mesures). Le
serveur n'est pas en cause (TTFB p75 0,3 s).

En labo (`scripts/mesurer-page`, 4 Mb/s, 80 ms, processeur ×4), en prod : FCP 0,5 s, LCP 5,6 s,
1 750 Ko de JS en 278 fichiers avant le contenu. Le serveur n'envoie que « Préparation du test… », puis
tout s'enchaîne : le JS des cinq formes de série, **puis** la lecture des modèles, **puis** l'affichage.

## PR 1 — le socle (toutes les pages)

`ReportProblemButton` (barre du haut) → `work-in-progress.svelte.ts` → `choice-from-errors.ts` →
`answer-validator.ts` → mathAST : 542 Ko compressés sur toutes les pages depuis le 2026-12-23. Ce qui lit
une question passe dans `question-work.ts`, importé par les cartes de question seulement.

| Labo, build local         | Avant           | Après                              |
| ------------------------- | --------------- | ---------------------------------- |
| Socle (gzip)              | 764 Ko          | 224 Ko                             |
| `/auth/login`, tout le JS | 801 Ko, à 3,1 s | 288 Ko, à 2,0 s                    |
| `/automaths/test`, LCP    | 5,2 s           | 5,2 s (la page a besoin du moteur) |

Garde : `src/lib/utils/__tests__/socle-sans-moteur-de-maths.test.ts`, rouge avant le correctif.

## Étape 2 — pistes pour la page du test (rien de décidé)

- **Écran de départ envoyé par le serveur** : titre, forme, nombre de questions et « C'est parti ! »
  s'affichent tout de suite ; le moteur se charge pendant que l'élève lit.
- **Une forme à la fois** : ne charger que le code de la forme demandée, pas les cinq.
- **Lire les modèles pendant le chargement du JS**, pas après.
