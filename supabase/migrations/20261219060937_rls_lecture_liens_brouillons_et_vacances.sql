-- ============================================================================
-- Lot d'écarts rls-lecture : T45, L205 (liens des brouillons), L204 (vacances)
-- ============================================================================
--
-- Questions d'accès tranchées par David le 2026-12-19
-- (docs/wip/ecarts-rls-lecture-progress.md, § Phase 0).
--
-- 1. question_template_points (T45, L205)
--
--    La policy `question_template_points_read_authenticated` était `using (true)`
--    pour tout compte connecté : un élève lisait le lien modèle ↔ point d'un
--    BROUILLON (il voyait qu'un brouillon existait et à quel point il se
--    rattachait, jamais son contenu).
--
--    QUI NE LIT PLUS QUOI : l'élève (et tout compte connecté qui n'est ni prof
--    ni admin) ne lit plus que les liens des modèles PUBLIÉS, comme il ne lit
--    déjà que les modèles publiés (`Students can view published templates`) et
--    comme le visiteur anonyme (`Anon lit les points des modeles publies`).
--    Le prof et l'admin lisent toujours tout, par `Teachers manage question
--    template tags` (for all, is_teacher_or_admin()) et `Admins can manage all
--    question_template_points`, inchangées.
--
--    Effet visible : sur la page d'une notion, un point dont tous les modèles
--    sont en brouillon ne s'affiche plus « à s'entraîner » chez l'élève
--    (student-progression.ts, `trainable`) ; aucune question ne pouvait en sortir.
--
-- 2. school_holidays (L204)
--
--    Le baseline donnait GRANT ALL à anon : la RLS était la seule barrière.
--    QUI NE LIT PLUS QUOI : personne. anon ne lisait aucune ligne (aucune policy
--    ne le laisse passer) et le code ne lit jamais la table sans session. Les deux
--    policies de l'admin, en `{public}`, passent `to authenticated`, comme celles
--    du prof et de l'élève. authenticated garde ses droits : l'admin écrit les
--    vacances avec le client de l'utilisateur
--    (dashboard/admin/schools/[schoolId]/organisation/+page.server.ts).
--
-- Aucune donnée touchée. Tests : tests/integration/rls-lecture-ecarts.test.ts.
--
-- ROLLBACK :
--   alter policy "question_template_points_read_authenticated"
--     on public.question_template_points using (true);
--   -- Pas de TRUNCATE : retiré à anon par 20260910160000, il contourne la RLS.
--   grant select, insert, update, delete, references, trigger
--     on table public.school_holidays to anon;
--   alter policy "Admins can create school holidays" on public.school_holidays to public;
--   alter policy "Admins can manage school holidays" on public.school_holidays to public;
-- ============================================================================

-- 1. Les liens des brouillons ne sont plus lus que par le prof et l'admin.
alter policy "question_template_points_read_authenticated"
	on public.question_template_points
	using (
		exists (
			select 1
			from public.question_templates t
			where t.id = question_template_points.template_id
				and t.status = 'published'
		)
	);

-- 2. Les vacances : plus aucun droit pour le visiteur anonyme.
revoke all on table public.school_holidays from anon;

alter policy "Admins can create school holidays"
	on public.school_holidays
	to authenticated;

alter policy "Admins can manage school holidays"
	on public.school_holidays
	to authenticated;
