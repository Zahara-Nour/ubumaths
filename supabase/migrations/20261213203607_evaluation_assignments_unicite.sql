-- =============================================================================
-- Un contrôle ne se donne qu'une fois à une classe, et qu'une fois à un élève
-- (chantier mon-travail, PR 7 (a), décidé par David le 2026-12-13)
-- =============================================================================
--
-- Deux clics rapprochés (« Le donner à la classe » dans deux onglets, ou le
-- raccourci « Ajouter au cahier de texte » en même temps) posaient deux
-- assignations identiques : deux cartes du même contrôle dans « Mon travail »,
-- deux notifications. La lecture préalable de l'application ne suffit pas
-- contre une course : la base refuse le doublon (23505), que l'application
-- traduit en « déjà donné ».
--
-- Accès : personne ne gagne ni ne perd de lecture ; seule une écriture en
-- double est refusée. Additive : prod au 2026-12-13, 0 assignation, 0 doublon.
-- Un élève peut toujours être nommé ET atteint par sa classe (deux index
-- distincts, voulu : `planStudentAssignments` l'évite déjà côté application).
--
-- Rollback :
--   drop index if exists public.uq_evaluation_assignments_class;
--   drop index if exists public.uq_evaluation_assignments_student;
-- =============================================================================

create unique index uq_evaluation_assignments_class
	on public.evaluation_assignments (evaluation_id, class_id)
	where class_id is not null;

create unique index uq_evaluation_assignments_student
	on public.evaluation_assignments (evaluation_id, student_id)
	where student_id is not null;
