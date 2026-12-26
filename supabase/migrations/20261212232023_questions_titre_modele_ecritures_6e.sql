-- ============================================================================
-- Rubrique « Nombres entiers et décimaux » de 6e (idées reprises d'ailleurs) : renommer le modèle
-- c178356b, N5 du lot neuf B, publié en 6e sur le point 6-106.
--   avant : « Compléter un tableau d'écritures : décimal, fraction, pourcentage »
--   après : « Écrire un nombre en décimal, en fraction et en pourcentage »
-- Titre proposé le 2026-11-23 et retenu par David (journal
-- docs/archive/wip/idees-6e-entiers-decimaux/idees-6e-entiers-decimaux-progress.md) ; renommage
-- par migration demandé par David le 2026-12-13.
-- ============================================================================
-- Seul le titre change : ni contenu, ni nœud, ni point, ni statut. `updated_at` avance (trigger
-- update_question_templates_updated_at), comme pour un renommage dans l'éditeur.
--
-- Garde : le titre doit être EXACTEMENT celui relevé en prod le 2026-12-13 (lecture seule), sinon
-- un titre saisi depuis serait écrasé : la migration refuse. Déjà au nouveau titre (renommé dans
-- l'éditeur entre-temps) : rien à faire, un notice le dit. Modèle absent (base locale, CI) :
-- sauté, un notice le dit ; jamais en prod.
--
-- Accès : aucune règle d'accès ne change ; qui lisait le modèle lit son nouveau titre.
-- Données d'élèves : aucune n'est touchée (le titre n'est copié dans aucune réponse).
-- Prouvée par tests/integration/questions-titre-modele-ecritures-6e.test.ts.
--
-- Rollback (rend le titre d'avant ; refuse si le titre n'est plus celui posé par la migration).
-- ROLLBACK:BEGIN
-- do $retour$
-- declare v_titre text;
-- begin
-- 	select title into v_titre from public.question_templates
-- 	 where id = 'c178356b-4366-4d0e-ad9b-c286269f1ab4';
-- 	if not found then
-- 		raise notice 'c178356b absent, saute';
-- 		return;
-- 	end if;
-- 	if v_titre is distinct from 'Écrire un nombre en décimal, en fraction et en pourcentage' then
-- 		raise exception 'rollback refuse : titre de c178356b modifie depuis la migration';
-- 	end if;
-- 	update public.question_templates
-- 	   set title = 'Compléter un tableau d''écritures : décimal, fraction, pourcentage'
-- 	 where id = 'c178356b-4366-4d0e-ad9b-c286269f1ab4';
-- end $retour$;
-- ROLLBACK:END

do $titre$
declare
	v_titre text;
	v_lignes integer;
begin
	select title into v_titre from public.question_templates
	 where id = 'c178356b-4366-4d0e-ad9b-c286269f1ab4';
	if not found then
		raise notice 'c178356b absent, saute';
		return;
	end if;
	if v_titre = 'Écrire un nombre en décimal, en fraction et en pourcentage' then
		raise notice 'c178356b deja renomme, rien a faire';
		return;
	end if;
	if v_titre is distinct from 'Compléter un tableau d''écritures : décimal, fraction, pourcentage' then
		raise exception 'c178356b : titre inattendu, modifie depuis le releve du 2026-12-13';
	end if;
	update public.question_templates
	   set title = 'Écrire un nombre en décimal, en fraction et en pourcentage'
	 where id = 'c178356b-4366-4d0e-ad9b-c286269f1ab4';
	get diagnostics v_lignes = row_count;
	if v_lignes <> 1 then
		raise exception 'c178356b : % ligne(s) renommee(s) au lieu d''une', v_lignes;
	end if;
end $titre$;
