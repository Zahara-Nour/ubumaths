# Chantier `course-chevaux` — le Grand Prix de Phynances

## Reprendre ici

_Mis à jour le 2026-12-10, PR 1 (base) en cours._

- **État** : PR 1 (base) revue (`code-reviewer`, `security-auditor` : aucun bloquant) et corrigée, 21 tests d'intégration verts ; PR ouverte. · **Prochaine action** : merger au vert, puis `db:migrate` (additive, 4 conditions) ; ensuite PR 2 (serveur). · **En attente de David** : (a) une seule course ouverte par classe à la fois ? (b) courses jamais finies effacées 12 h après leur création ? · **Pièges en cours** : PR 2 doit apporter une fonction `service_role` seule pour les écritures concurrentes (foulée +1 atomique, réponse idempotente par `next_position`, un seul vainqueur `where status = 'running'`) ; annonces TOUJOURS en `private: true` (un canal public de même nom existe) ; Presence refusée sur le canal (extension `broadcast` seule) ; mono-professeur. · **Worktree / branche** : `../ubumaths-wt-course-chevaux`, `feat/course-chevaux`.

## Ce qui est décidé

- Forme de série, règles du jeu : [ADR 0051](../adr/0051-grand-prix-sixieme-forme-de-serie.md).
- Correction serveur, traces, qui rejoint, effacement, question d'accès :
  [ADR 0052](../adr/0052-grand-prix-correction-serveur-course-ephemere.md).
- Maquette validée par David le 2026-12-10 : https://claude.ai/artifact/XC24FVrjSXRivAUMYJrkCT
- Origine : proposition 10 de [inspiration-progress.md](inspiration-progress.md).
- **Appareil de l'élève (David, 2026-12-10)** : **aucune piste ni suivi de course** (ni barres, ni
  compteur de foulées) : la course se suit au tableau. Il montre seulement : son écurie (lettre,
  casaque) et son nom de course, la question, juste ou faux tout de suite, le trébuchement avec la
  bonne réponse et le compte à rebours, puis un **bilan personnel de fin** (foulées apportées, bonnes
  réponses), visible de lui seul. Maquette mise à jour.

## Existant à réutiliser (relevé le 2026-12-10)

- Questions tirées et corrigées par le serveur : `src/lib/server/evaluation-attempts.ts`
  (`drawSeriesQuestions`, `toPublicQuestion`, graines gardées côté serveur, verdict serveur, SRS).
- Temps réel : canaux privés + policies de `realtime.messages` (chat, troc) ;
  `docs/systeme/realtime.md`.
- Démineur en match : `src/lib/stores/multiplayer.svelte.ts` (canal public, postgres_changes).

## Architecture (validée par David le 2026-12-10)

- **A — avancée des écuries : le serveur l'annonce lui-même** après avoir corrigé une réponse, sur un
  canal privé de la course (ex. « Sinusborg : 18 foulées »), sans prénom ni réponse ; aucun élève ne
  peut y émettre. Écarté : chaque écran relit les positions en base à chaque bonne réponse (trop de
  lectures à 26 élèves).
- **B — effacement : chaque nuit**, des courses finies depuis plus de 2 h. Écarté : une heure après
  l'arrivée.
- **Découpage, une PR chacune** : (1) base : course, écuries, noms de course, droits, canal privé ;
  (2) serveur : lancer, rejoindre, répondre (correction serveur, trace, révisions), arrivée ;
  (3) écrans : bouton « Grand Prix » parmi les formes de série, tableau projeté, page de l'élève ;
  (4) effacement nocturne, doc système, vérifications à l'écran.

## Historique

### 2026-12-10 — ouverture

Phase 0 (session `course-chevaux`), maquette complète publiée et validée, ADR 0051 et 0052 sur `main`.

### 2026-12-10 — PR 1 (base)

- Quatre tables : `grand_prix_races` (course : prof, classe, série, code, écuries, longueur,
  état), `grand_prix_teams` (avancée, ligne d'arrivée figée au départ), `grand_prix_riders` (élève,
  écurie, nom de course, prochaine question, bilan, fin du trébuchement), `grand_prix_questions`
  (modèle + graine, service_role seul).
- Droits : lecture seule ; le prof de la course voit tout, un cavalier voit sa course, ses écuries
  et SA ligne. Aucune écriture client. Pas d'admin (moins de données lues sur des mineurs).
- Canal `grand-prix:<id>` : recevoir pour le prof et les cavaliers, aucune policy d'émission.
- Code de 4 signes (sans I, O, 0, 1), unique parmi les courses non finies.
- Revues : schéma lu sans faille d'accès (jointures embarquées, comptage, filtres, présence sondés
  par l'audit). Corrigé : CHECK vainqueur seulement à l'arrivée, arrivée après le départ ; index
  `created_at` pour effacer aussi les courses jamais finies ; tests durcis (refus = `CHANNEL_ERROR`,
  témoins du geste d'émission, anon strictement `42501`, questions + modèle `NO ACTION`, canal public
  de même nom). Reporté en PR 2 : fonction atomique de réponse ; vérifications serveur (prof, membre
  actif, `team_index < team_count`, ligne d'arrivée figée au départ).
