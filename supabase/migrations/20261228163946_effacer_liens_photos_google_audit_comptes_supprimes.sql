-- Efface les liens vers des photos Google restés dans le journal d'audit pour des comptes SUPPRIMÉS
-- (décision de David, 2026-12-28). Suite de 20261228130154, qui passait par les profils existants.
--
-- Question d'accès : personne ne lit rien de plus. En miroir : plus personne ne lit ces liens.
--
-- Effacées : les clés avatar_url et google_avatar_url des lignes d'audit de `profiles` qui portent un
-- lien Google et dont le profil n'existe plus (3 lignes en production). Les lignes restent.
-- Les lignes d'un compte existant ne sont pas touchées.
--
-- ⛔ DESTRUCTIVE, sans rollback : les adresses ne sont gardées nulle part.

update public.audit_logs a
set
	old_values = a.old_values - 'avatar_url' - 'google_avatar_url',
	new_values = a.new_values - 'avatar_url' - 'google_avatar_url'
where a.table_name = 'profiles'
	and a.record_id is not null
	and not exists (select 1 from public.profiles p where p.id = a.record_id)
	and (
		a.old_values ->> 'avatar_url' ~* '^https?://[^/]*\.googleusercontent\.com/'
		or a.old_values ->> 'google_avatar_url' ~* '^https?://[^/]*\.googleusercontent\.com/'
		or a.new_values ->> 'avatar_url' ~* '^https?://[^/]*\.googleusercontent\.com/'
		or a.new_values ->> 'google_avatar_url' ~* '^https?://[^/]*\.googleusercontent\.com/'
	);
