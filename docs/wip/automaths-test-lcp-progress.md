# automaths-test-lcp — lenteur de `/automaths/test`

## Reprendre ici

_Mis à jour le 2026-12-26, après la version 0.182.0._

- **État** : PR 1 (#4678, socle du site allégé) en prod depuis la 0.182.0 (2026-12-26) ; PR 2 (#4681, écran de départ avant le moteur) mergée, pas encore en prod
- **Prochaine action** : une à deux semaines après la mise en prod, relire les vraies mesures (`/automaths/test`, LCP mobile ; avant : p75 5,4 s)
- **En attente de David** : `deploy:prod` (pour la PR 2) ; décider s'il faut alléger le moteur lui-même (Saisie reste à 5,3 s en labo ; Flash-cards, même circuit, non mesurée)
- **Pièges** : le relevé #4362 (28 j au 2026-12-20) date d'AVANT la régression du 2026-12-23 : elle n'explique pas ses chiffres, elle s'y ajoute. `e2e/verifs` attend les titres d'écran de départ en niveau 2 : ne pas les changer sans David
- **Worktree / branche** : aucun (retirés au merge)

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

## PR 2 — écran de départ avant le moteur (validé par David le 2026-12-26)

- Écran de départ rendu par le serveur (En classe, Contrôle blanc, Course) ; moteur, forme et modèles
  chargés ensemble derrière ; appui trop tôt retenu. Détail : `docs/systeme/evaluations.md`.
- Ajout à ce qui était décrit à David : « Préparation… » grisé aussi AVANT que la page soit branchée.

| Labo, build local, médiane de 3              | Avant      | Après |
| -------------------------------------------- | ---------- | ----- |
| Contrôle blanc, LCP                          | 5,2 s      | 0,4 s |
| En classe, LCP                               | non mesuré | 0,4 s |
| Contrôle blanc, bouton utilisable            | 5,2 s      | 2,2 s |
| Contrôle blanc, question 1 si appui immédiat | non mesuré | 5,1 s |
| Saisie, LCP                                  | non mesuré | 5,3 s |

**Ce qui n'a pas marché** : ne charger qu'une forme au lieu de cinq n'enlève presque rien (1 559 → 1 527 Ko).
Le poids est dans le moteur et la carte de question, communs à toutes les formes.
