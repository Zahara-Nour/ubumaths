-- Un contrôle ARCHIVÉ reste lisible par ses destinataires (écart D22)
-- ===================================================================
--
-- Décision de David (2026-12-05, lot d'écarts `evaluations`) : archiver un
-- contrôle sert au prof à ranger sa liste. L'élève destinataire garde le
-- contrôle et sa note ; il ne peut plus le commencer ni le refaire (garde du
-- serveur, `resolveAssignmentAccess` dans src/lib/server/evaluation-attempts.ts :
-- les tentatives ne s'écrivent qu'en service_role depuis 20260930160000).
--
-- Avant : `student_can_read_evaluation` et la policy
-- `evaluations_select_assigned_student` exigeaient `status = 'published'`. Un
-- contrôle archivé disparaissait pour l'élève, notes comprises (l'assignation,
-- l'évaluation et sa série devenaient illisibles).
--
-- ── QUESTION D'ACCÈS (tranchée par David le 2026-12-05) ──────────────────────
--   · Élève DESTINATAIRE (nommé, ou membre ACTIF d'une classe destinataire)
--     d'un contrôle archivé : relit l'évaluation, son assignation et la série.
--     C'est ce qu'il lisait déjà avant l'archivage : rien de neuf.
--   · INCHANGÉ : un brouillon reste illisible pour l'élève ; un ancien membre
--     (archivé) de la classe ne lit rien ; anon rien ; prof et admin comme avant.
--   · Élève NOMMÉ (D23) sorti ensuite de sa classe : garde la lecture, comme
--     avant pour un contrôle publié (l'assignation le nomme, sans passer par la
--     classe). Le prof retire l'assignation s'il ne doit plus le lire.
--   · Ses séances et réponses : déjà lisibles par lui (policies de test_sessions
--     et test_answers, indépendantes du statut).
--
-- ADDITIVE : deux définitions remplacées, aucune donnée touchée.
--
-- ── ROLLBACK (une transaction) ───────────────────────────────────────────────
--   begin;
--   create or replace function public.student_can_read_evaluation(p_evaluation_id uuid)
--   returns boolean language sql stable security definer
--   set search_path to 'public', 'pg_temp'
--   as $$
--   	select exists (
--   		select 1
--   		from public.evaluations e
--   		join public.evaluation_assignments ea on ea.evaluation_id = e.id
--   		where e.id = p_evaluation_id
--   			and e.status = 'published'
--   			and (
--   				ea.student_id = auth.uid()
--   				or exists (
--   					select 1 from public.class_members cm
--   					where cm.class_id = ea.class_id
--   						and cm.student_id = auth.uid()
--   						and cm.status = 'active'
--   				)
--   			)
--   	);
--   $$;
--   drop policy "evaluations_select_assigned_student" on public.evaluations;
--   create policy "evaluations_select_assigned_student" on public.evaluations
--   	for select to authenticated
--   	using (status = 'published' and public.student_can_read_evaluation(id));
--   commit;

-- Vrai ssi l'évaluation est PUBLIÉE ou ARCHIVÉE et assignée à auth.uid() :
-- nommément, ou à une classe dont il est membre ACTIF.
create or replace function public.student_can_read_evaluation(p_evaluation_id uuid)
returns boolean
language sql
stable
security definer
set search_path to 'public', 'pg_temp'
as $$
	select exists (
		select 1
		from public.evaluations e
		join public.evaluation_assignments ea on ea.evaluation_id = e.id
		where e.id = p_evaluation_id
			and e.status in ('published', 'archived')
			and (
				ea.student_id = auth.uid()
				or exists (
					select 1 from public.class_members cm
					where cm.class_id = ea.class_id
						and cm.student_id = auth.uid()
						and cm.status = 'active'
				)
			)
	);
$$;

revoke execute on function public.student_can_read_evaluation(uuid) from public, anon;
grant execute on function public.student_can_read_evaluation(uuid) to authenticated, service_role;

drop policy "evaluations_select_assigned_student" on public.evaluations;
create policy "evaluations_select_assigned_student" on public.evaluations
	for select to authenticated
	using (status in ('published', 'archived') and public.student_can_read_evaluation(id));
