-- D37 : le prof envoie une notification à son nom à tout élève, hors-classe compris
-- (lot `ecarts-carnet-notifications-2`, décision de David du 2026-11-24).
--
-- Mono-professeur : chaque élève est un élève du prof (`is_my_student`). La
-- policy d'insertion du prof n'acceptait en ciblage nominatif qu'un élève
-- d'adhésion active (L83, 20261128163026) : un élève hors-classe (aucune
-- classe active, rubrique « Non assignés ») ne pouvait pas être visé. Elle
-- accepte désormais tout compte de rôle élève ; un prof, un admin ou un
-- identifiant inconnu restent refusés, comme une liste vide ou absente (déjà
-- refusée sur NULL ; une liste vide passait le `<@`). Le ciblage par classe ne
-- change pas.
--
-- Question d'accès (tranchée par David le 2026-12-05, « je suis tes recos ») :
-- un élève hors-classe peut lire une notification que le prof lui adresse à
-- son nom (la lecture passe déjà par « Users can view notifications targeting
-- them » : `auth.uid() = any(target_user_ids)`). Rien d'autre : ni les
-- notifications de classe, ni celles d'un autre élève.
--
-- Additive : une policy élargie, aucune table, aucune donnée.
--
-- Rollback : rejouer, telle quelle, la section 2 de
-- 20261128163026_avertissement_adhesion_active_compteur_lien_parent.sql
-- (`alter policy "Teachers can create notifications for their classes"`).

alter policy "Teachers can create notifications for their classes" on public.notifications
	with check (
		(select p.role::text from public.profiles p where p.id = auth.uid()) = 'teacher'
		and (
			(
				target_type = 'classes'
				and target_class_ids <@ (
					select array_agg(c.id) from public.classes c
					where public.is_teacher_or_admin()
				)
			)
			or (
				target_type = 'users'
				-- Au moins un destinataire : `not exists` est vrai sur NULL ou vide
				and coalesce(cardinality(target_user_ids), 0) > 0
				and not exists (
					select 1
					from unnest(target_user_ids) as cible(id)
					where not exists (
						select 1 from public.profiles e
						where e.id = cible.id
							and e.role = 'student'
					)
				)
			)
		)
	);
