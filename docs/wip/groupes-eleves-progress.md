# Chantier « groupes-eleves » : groupes d'élèves et distribution différenciée

## Reprendre ici

_Mis à jour le 2026-12-11, après l'état des lieux (§ 3)._

- **État** : état des lieux fait (§ 3). Rien de codé.
- **Prochaine action** : réponses de David aux questions Q1 à Q6 (§ 4), puis ADR, puis phase 0 (comportements, question d'accès).
- **En attente de David** : Q1 à Q6 (§ 4).
- **Pièges en cours** : nom de groupe jamais visible d'un élève (mineurs) ; tout ce que voit l'élève passe par `student_assignment_view` (une seule déclinaison par distribution aujourd'hui) ; ne pas décider seul.
- **Worktree / branche** : aucun.

## 1. Origine

Le 2026-12-11, chantier `mon-travail` (journal `docs/wip/mon-travail-progress.md`, § 5 « Remise à plat ») : David veut **une seule distribution pour une fiche différenciée**. Aujourd'hui une distribution = une version + une déclinaison, pour des classes ou des élèves nommés ; plusieurs distributions sont donc nécessaires (et autant de pages « Progression »). Les groupes d'élèves étaient renvoyés à « un autre chantier » (D3, `docs/archive/wip/versions-fiches-progress.md`, 2026-12-03).

Avec l'option A de `mon-travail` (le lien d'une fiche citée pointe vers une distribution), le lien n'est juste pour tous que si la distribution porte les groupes.

## 2. Décisions de David (2026-12-11)

1. **Groupes de référence** rattachés à une classe (« Autonomes », « Besoin d'aide »), créés, renommés, modifiés à volonté. Plus tard, des groupes créés **automatiquement** d'après les résultats (séries, contrôles…) rempliront les mêmes groupes.
2. **Une distribution se règle groupe par groupe** : déclinaison et guidage par groupe ; les élèves hors groupe = « le reste de la classe », réglages par défaut ; un élève peut être déplacé d'un groupe à l'autre **dans cette distribution seulement**. Une distribution, une page « Progression ».
3. **La distribution recopie les groupes à sa création** : modifier un groupe de référence ne change pas les distributions passées.
4. Un élève n'est que dans **un** groupe par distribution ; un élève arrivé ensuite tombe dans « le reste de la classe » ; **le nom d'un groupe n'est jamais visible par un élève** (ni écran, ni PDF, ni adresse, ni réponse d'API).
5. Chantier à part, **avant la PR 2 de `mon-travail`**. Groupes automatiques : plus tard, sur ce socle.

## 3. État des lieux du code (2026-12-11)

- **Aucune table de groupes** aujourd'hui (ni groupe, ni étiquette d'élève). Tout est à créer.
- **Distribution d'une fiche** = `worksheet_assignments` : UNE version (`worksheet_version_id`), UNE déclinaison (`worksheet_track_id`), UN niveau de guidage (`guidance_level`), `individualized`, dates, consignes, corrigés. Destinataires : classes (`worksheet_assignment_classes`) et/ou élèves nommés (`worksheet_assignment_students`). Réglages par exercice : `worksheet_assignment_exercise_settings` (corrigé visible).
- **Historique** : `worksheet_assignment_history` (trigger) garde version + déclinaison successives ; un **ancien membre** lit celles du jour de son départ (ADR 0050, Q30). Le guidage n'est pas historisé.
- **Ce que lit l'élève** : tout passe par `student_assignment_view(s)` (SECURITY DEFINER, migration `20261204230956`), qui rend version + déclinaison ; les fonctions d'accès aux lignes (`student_has_worksheet_line_access`, `_section_access`, `student_can_report_worksheet_line`, `student_worksheet_line_labels`) s'appuient dessus. **C'est le point unique à faire dépendre de l'élève.** Le guidage, lui, est lu directement dans `worksheet_assignments` par les routes de l'élève (`api/student/worksheets/[assignmentId]`, `…/report`).
- **Côté prof, une seule déclinaison supposée** : page « Progression » (`…/assignments/[assignmentId]/progress`, colonnes = lignes de LA déclinaison), corrigés (`…/corrections`), aperçu « vue élève » (`…/preview`), numéros d'exercice (`display-number.ts`, déjà prêt pour plusieurs déclinaisons), publication dans un chapitre (`chapters-publication.ts`, crée une distribution sur la déclinaison principale), formulaire `WorksheetAssignmentForm.svelte`.
- **Les autres distributions** (exercice seul, contrôle, Python, Blocs) n'ont ni déclinaison ni guidage : rien à moduler par groupe.

## 4. Questions à David (2026-12-11)

- **Q1. Pour quels contenus ?** Les groupes de référence appartiennent à la classe, donc servent partout ; mais le réglage par groupe (déclinaison, guidage) n'existe que pour les **fiches**. Proposition : régler par groupe les fiches seulement ; pour les autres contenus, plus tard, « donner à un groupe » = cocher ses élèves.
- **Q2. Un élève dans plusieurs groupes de référence ?** Ex. « Besoin d'aide » et « Tiers-temps ». Proposition : non, un élève = un groupe de référence au plus par classe (sinon il faut une règle pour choisir son groupe dans la distribution).
- **Q3. Distribution à deux classes** (4eA et 4eB) : chaque classe apporte ses groupes ; « le reste » est-il un seul groupe commun aux deux classes ? Proposition : oui, un seul « reste ».
- **Q4. Élève déplacé d'un groupe à l'autre en cours de travail** : sa fiche change (les exercices absents de sa nouvelle déclinaison disparaissent pour lui, comme un changement de version, ADR 0050 point 5), avec confirmation. Proposition : oui.
- **Q5. Page « Progression »** : un seul tableau, colonnes = tous les exercices de toutes les déclinaisons ; une case grisée quand l'exercice n'est pas dans la fiche de l'élève ; un filtre par groupe. Proposition : oui.
- **Q6. Impression et corrigé** : une distribution à trois groupes imprime trois fiches (une par groupe) et trois corrigés. Proposition : oui, au choix du prof (un groupe ou tous).
