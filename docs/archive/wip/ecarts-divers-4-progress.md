---
title: Lot d'écarts divers-4
date: 2026-12-20
status: fini (#4356, 2026-12-20)
---

# Lot d'écarts `divers-4`

## Reprendre ici

- **État** : lot fini, PR #4356 mergée le 2026-12-20. 14 écarts clos au registre ; L207 déplacé
  dans le lot `tests-client-mocks` (cause dans vitest).
- **Prochaine action** : aucune.
- **En attente de David** : rien.
- **Pièges** : le seed de démonstration (L196) crée un modèle rangé dans la pile de test ; un test
  qui rejoue `20261011200000_rangements_modeles_exercices` appelle `removeSeedDemoTemplate`
  (`tests/helpers/database/seed-demo.ts`).
- **Worktree** : retiré.

## Écarts du lot

L196, L197, V290, V306, V308, V309, E109, L206, L207, C71, V334, V335, V336, T51, L226.

## Journal

### 2026-12-20

- Vérification de chaque écart dans le code : tous présents (seed avec les codes 2-089, 2-096,
  2-097 ; `teamLabel.toLowerCase()` ; `gapText` en part de piste ; photo-finish en `grid-cols-2`).
- Phase 0 envoyée (8 points) ; David : « je te suis ». Point 7 (V290) : (a) retirer le bouton.
- V335 : ma règle « même nombre de foulées = encolure » est impossible en individuelle (course
  arrêtée au premier arrivé) ; nouvelle règle reposée à David.
- L196 : codes 2-096 → 2-301 ; le seed ne tague plus qu'un point (2-301) : un modèle a au plus un
  point par programme, pris sur son nœud (trigger `question_template_points_check_rules`). Seed
  rejoué en transaction annulée sur la base locale : question, série et point créés.
- L197 : `splitFrontmatter` dédoublonne `couvre:` (test).
- L226 : `checkTemplate` retire `created_at`, `updated_at`, `created_by` avant le schéma strict
  (test rouge sans le correctif).
- V306 : lignes triées au chargement (`loadClassCompetenceExport`), symbole « insuffisante » 🔴
  partout (◯ = pas évalué), docs système à jour.
- E109 : élèves distincts, lus page par page (base locale : 21 parties, 7 élèves).
- T51 : 48 s en local, dont 46 s de tirages (7 234 modèles × 6 graines) → 12 paquets.
- L206 : non reproduit (4 passages verts) ; attentes portées de 2 s à 10 s, attente après
  « Annuler ».
- L207 : reproduit. `route.fulfill` de `@vitest/browser-playwright` (fabrique de mock de
  `$app/navigation`, servie en parallèle à 8 fichiers qui la simulent) ; vert avec
  `--no-file-parallelism` (88 tests, pas d'erreur). Fabrique synchrone par `await vi.hoisted`
  refusée (syntaxe). Laissé hors du lot.
- V335 : règle validée par David (« je valide ») : individuelle en foulées (1 = encolure, 2 =
  longueur, 3+ = plusieurs), écuries inchangées. V336 : chevaux superposés, ligne verticale.
  Vu à l'écran sur `/dev/grand-prix-demo` (Individuelle serrée : encolure ; écrasée : longueur).
  Remarqué, non inscrit (pas de cas réel) : écuries + « Courte » + « Arrivée serrée » de la démo
  affiche « de plusieurs longueurs » (une foulée pèse lourd sur une ligne courte, règle d'avant).
- L207 : sortir du lot, validé par David.
- Vu à l'écran : tournois du prof (7 participants), export des compétences (tri, 🔴 / ◯),
  fenêtre « Supprimer votre compte ». V308 : test (rouge sans le correctif). V309 : non vu à
  l'écran (il faut une vraie course rejointe par un élève) ; libellé seul.
- Revues : `code-reviewer` (taille du corpus T51 resserrée, > 6 000 modèles) ;
  `security-auditor` : aucun accès gagné ou perdu ; à suivre si un tournoi dépasse 1 000 parties
  (RPC `count(distinct)`), une erreur de lecture fait échouer la liste (comme la requête
  principale).
- CI : trois rouges causés par le lot, corrigés : test de la fenêtre de suppression (libellé
  accentué), vérif de la démo du Grand Prix (« d'une encolure »), tests `rangements-modeles-exercices`
  et `nettoyage-facettes` (modèle du seed déjà rangé → aide `removeSeedDemoTemplate`) ; 330 tests de
  migration de données verts en local. Un rouge d'infrastructure (conteneur Postgres) relancé.
