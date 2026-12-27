-- ============================================================================
-- Cours particuliers : classe visée par l'invitation, plus d'inscription par code
-- ============================================================================
-- Chantier `parcours-inscription` (docs/wip/parcours-inscription-progress.md), PR 2.
--
-- 1. `private_lesson_invitations.target_class_id` : l'admin choisit une classe existante
--    pour un petit groupe (décision D8) ; null = une classe neuve au nom de l'enfant.
--    Classe supprimée avant le clic du parent : null, donc une classe neuve.
-- 2. École de cours particuliers : aucun code de classe n'inscrit (D8). La garde est dans
--    `resolve_open_class_by_code`, seul passage du code à la classe (inscription de l'élève,
--    inscription par le parent, trigger `handle_new_user`) : elle tient même si
--    `registration_open` est remis à vrai. Les classes encore ouvertes sont fermées, pour
--    que l'écran dise vrai.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-27) : personne ne lit rien de nouveau (la
-- colonne se lit comme le reste de l'invitation : prof et admin, qui lisent déjà les
-- classes). En miroir : un élève qui a le code d'une classe d'Akadada ne peut plus s'y
-- inscrire ; les élèves déjà dans ces classes gardent tout.
--
-- ADDITIVE : une colonne, un corps de fonction, un réglage de classe remis à faux.
--
-- ROLLBACK :
--   rejouer le corps de `resolve_open_class_by_code` de 20260825170000 (avec
--   `set search_path = public, pg_temp`) ;
--   alter table public.private_lesson_invitations drop column if exists target_class_id;
--   (les inscriptions fermées se rouvrent classe par classe, dans « Mes classes »)
-- ============================================================================

-- ---------------------------------------------------------------------------
-- 1. Classe visée
-- ---------------------------------------------------------------------------
alter table public.private_lesson_invitations
	add column if not exists target_class_id uuid references public.classes(id) on delete set null;

comment on column public.private_lesson_invitations.target_class_id is
	'Classe existante choisie par l''admin (petit groupe) ; null = une classe neuve au nom de l''enfant.';

-- Droits par colonne, comme le reste de la table (jamais l'empreinte du lien).
grant select (target_class_id) on public.private_lesson_invitations to authenticated;

-- ---------------------------------------------------------------------------
-- 2. Aucune inscription par code dans l'école de cours particuliers
-- ---------------------------------------------------------------------------
-- Signature identique : `create or replace` garde les droits (service_role seul).
create or replace function public.resolve_open_class_by_code(p_code text)
returns uuid
language sql
security definer
set search_path = public, pg_temp
as $$
	select c.id
	from public.classes c
	where upper(c.join_code) = upper(btrim(p_code))
		and c.is_active
		and c.registration_open
		and not exists (
			select 1 from public.schools s
			where s.id = c.school_id and s.is_private_lessons
		)
	limit 1;
$$;

comment on function public.resolve_open_class_by_code(text) is
	'Rend l''id de la classe du code (casse et espaces ignorés) si elle est active, inscriptions ouvertes, et hors de l''école de cours particuliers ; sinon null. Service role seul.';

update public.classes c
set registration_open = false
from public.schools s
where s.id = c.school_id
	and s.is_private_lessons
	and c.registration_open;
