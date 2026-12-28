-- Efface les liens vers les photos Google des élèves (décision de David, 2026-12-28).
--
-- Plus affichées depuis la 0.188.0 (#4774) : données d'élèves mineurs devenues inutiles
-- (minimisation, RGPD art. 5.1.c). Seuls des LIENS sont en base, jamais les images.
--
-- Question d'accès : personne ne lit rien de plus. En miroir : plus personne ne lit ces liens.
--
-- Effacés, pour les profils de rôle « élève » seulement :
--   1. profiles.avatar_url et google_avatar_url, si l'adresse est servie par Google ;
--   2. auth.users.raw_user_meta_data et auth.identities.identity_data : clés avatar_url, picture ;
--   3. audit_logs : ces deux colonnes de profil dans les anciennes et nouvelles valeurs. APRÈS le
--      point 1, dont le déclencheur `audit_profiles` recopie l'ancienne valeur. Les lignes restent.
-- Un avatar de la boutique, porté ou non, n'est pas touché.
--
-- ⛔ DESTRUCTIVE, sans rollback : les adresses ne sont gardées nulle part.
-- Un seul bloc : tout passe, ou rien.

do $$
declare
	v_google constant text := '^https?://[^/]*\.googleusercontent\.com/';
	v_restants integer;
begin
	update public.profiles
	set
		avatar_url = case when avatar_url ~* v_google then null else avatar_url end,
		google_avatar_url = null
	where role = 'student'
		and (avatar_url ~* v_google or google_avatar_url is not null);

	update auth.users u
	set raw_user_meta_data = u.raw_user_meta_data - 'avatar_url' - 'picture'
	from public.profiles p
	where p.id = u.id
		and p.role = 'student'
		and (u.raw_user_meta_data ->> 'avatar_url' ~* v_google or u.raw_user_meta_data ->> 'picture' ~* v_google);

	update auth.identities i
	set identity_data = i.identity_data - 'avatar_url' - 'picture'
	from public.profiles p
	where p.id = i.user_id
		and p.role = 'student'
		and (i.identity_data ->> 'avatar_url' ~* v_google or i.identity_data ->> 'picture' ~* v_google);

	update public.audit_logs a
	set
		old_values = a.old_values - 'avatar_url' - 'google_avatar_url',
		new_values = a.new_values - 'avatar_url' - 'google_avatar_url'
	from public.profiles p
	where p.id = a.record_id
		and p.role = 'student'
		and a.table_name = 'profiles'
		and (
			a.old_values ->> 'avatar_url' ~* v_google
			or a.old_values ->> 'google_avatar_url' ~* v_google
			or a.new_values ->> 'avatar_url' ~* v_google
			or a.new_values ->> 'google_avatar_url' ~* v_google
		);

	select count(*) into v_restants
	from public.profiles p
	left join auth.users u on u.id = p.id
	where p.role = 'student'
		and (
			p.avatar_url ~* v_google
			or p.google_avatar_url is not null
			or u.raw_user_meta_data::text ~* 'googleusercontent'
			or exists (
				select 1 from auth.identities i
				where i.user_id = p.id and i.identity_data::text ~* 'googleusercontent'
			)
			or exists (
				select 1 from public.audit_logs a
				where a.record_id = p.id
					and concat(a.old_values::text, a.new_values::text) ~* 'googleusercontent'
			)
		);
	if v_restants > 0 then
		raise exception 'Il reste des liens de photos Google (% eleves)', v_restants;
	end if;
end;
$$;
