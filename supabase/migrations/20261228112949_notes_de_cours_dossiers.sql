-- ============================================================================
-- « Notes de cours » : le dossier Google Drive d'une classe
-- ============================================================================
-- Les notes manuscrites du professeur restent dans SON Google Drive. La base ne
-- garde que deux choses : quel dossier va avec quelle classe, et quelles notes
-- sont masquées.
--
-- QUESTION D'ACCÈS (validée par David le 2026-12-28) : l'élève ACTIF d'une classe
-- pourra lire les PDF du dossier associé à cette classe. Personne d'autre, à part
-- le professeur et l'admin ; le lien du cours sans compte ne les montre pas.
--
-- Ces deux tables, elles, ne sont lisibles QUE par le professeur et l'admin :
-- l'élève passe par le serveur, qui vérifie son inscription active avant de lire
-- le dossier avec le client service.
--
-- ADDITIVE : deux tables neuves, aucune donnée touchée.
--
-- ROLLBACK :
--   drop table if exists public.class_note_hidden_files;
--   drop table if exists public.class_note_folders;
--   (perd les associations et les masquages ; aucun fichier de Drive n'est touché)
-- ============================================================================

create table if not exists public.class_note_folders (
	-- Une classe a au plus un dossier.
	class_id uuid primary key references public.classes(id) on delete cascade,
	-- Un dossier ne va qu'à une classe : sinon un élève lirait les notes d'un autre.
	drive_folder_id text not null unique,
	folder_name text not null,
	created_at timestamptz not null default now(),
	constraint class_note_folders_drive_id_format
		check (drive_folder_id ~ '^[A-Za-z0-9_-]{10,200}$'),
	constraint class_note_folders_name_length
		check (char_length(folder_name) between 1 and 500)
);

comment on table public.class_note_folders is
	'Dossier Google Drive des « Notes de cours » d''une classe. Les PDF restent dans Drive.';

-- Rattachée au dossier : dissocier le dossier efface ses masquages.
create table if not exists public.class_note_hidden_files (
	class_id uuid not null references public.class_note_folders(class_id) on delete cascade,
	drive_file_id text not null,
	created_at timestamptz not null default now(),
	primary key (class_id, drive_file_id),
	constraint class_note_hidden_files_drive_id_format
		check (drive_file_id ~ '^[A-Za-z0-9_-]{10,200}$')
);

comment on table public.class_note_hidden_files is
	'Notes de cours que le professeur a masquées aux élèves de la classe.';

alter table public.class_note_folders enable row level security;
alter table public.class_note_hidden_files enable row level security;

drop policy if exists "Teachers and admins manage note folders" on public.class_note_folders;
create policy "Teachers and admins manage note folders"
	on public.class_note_folders for all
	to authenticated
	using (public.is_teacher_or_admin())
	with check (public.is_teacher_or_admin());

drop policy if exists "Teachers and admins manage hidden notes" on public.class_note_hidden_files;
create policy "Teachers and admins manage hidden notes"
	on public.class_note_hidden_files for all
	to authenticated
	using (public.is_teacher_or_admin())
	with check (public.is_teacher_or_admin());

-- Le baseline accorde tout par défaut à `anon` et `authenticated`, TRUNCATE
-- compris (qui ignore la RLS) : retirer, puis ne rendre que l'utile.
revoke all on public.class_note_folders from public, anon, authenticated;
revoke all on public.class_note_hidden_files from public, anon, authenticated;
grant select, insert, update, delete on public.class_note_folders to authenticated;
grant select, insert, delete on public.class_note_hidden_files to authenticated;
grant all on public.class_note_folders to service_role;
grant all on public.class_note_hidden_files to service_role;
