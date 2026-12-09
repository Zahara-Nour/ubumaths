# Chantier `course-chevaux` — le Grand Prix de Phynances

## Reprendre ici

_Mis à jour le 2026-12-10, avant tout code (aucune PR)._

- **État** : phase 0, maquette et architecture validées par David (ADR 0051, 0052, décisions A, B et découpage ci-dessous). Rien n'est codé. · **Prochaine action** : PR 1 (base) — avant le SQL, relire `src/lib/server/evaluation-attempts.ts` (graines côté serveur) et les policies `realtime.messages` du chat/troc ; tests d'intégration rouges d'abord, puis `code-reviewer` + `security-auditor`. · **En attente de David** : rien. · **Pièges en cours** : la maquette est un fichier HTML hors dépôt (lien ci-dessous) ; la question d'accès est déjà tranchée (ADR 0052, point 5), ne pas la reposer. · **Worktree / branche** : `../ubumaths-wt-course-chevaux`, `feat/course-chevaux`.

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
