-- Accord des parents : retrait du code du lien gardé en clair (T52), demande créée par le serveur seul (T53)
-- =========================================================================================================
--
-- ⚠️ DESTRUCTIVE : supprime la colonne parental_consents.consent_token. Ce qui est perdu :
-- les codes en clair des demandes créées avant le 2026-12-21. Chacune a déjà son empreinte
-- (consent_token_hash, migration 20261221163158), seule lue par get_consent_info et
-- grant_parental_consent : les liens déjà envoyés continuent de marcher. Aucun code de
-- l'appli ne lit la colonne depuis la v0.166.0. Go de David le 2026-12-21.
--
-- À pousser (db:migrate) seulement APRÈS le deploy:prod qui livre cette PR : avant, la page
-- du prof (v0.166.0) crée encore la demande avec le client de l'utilisateur, que la garde
-- ci-dessous refuse désormais.
--
-- Après :
--   - plus de colonne consent_token (son index, sa contrainte unique et son défaut partent
--     avec elle) ;
--   - plus de trigger parental_consents_token_hash_trg ni de fonction
--     parental_consents_fill_token_hash : une demande s'insère avec son empreinte ;
--   - T53 : la garde Q76 refuse toute création de demande par les rôles de l'API
--     (authenticated, anon). Sinon le prof choisissait l'empreinte, donc connaissait le
--     lien, et pouvait accorder la demande à la place du parent. Le serveur crée la demande
--     par le client service, après avoir vérifié que l'élève est celui du prof.
--
-- Question d'accès : personne ne gagne de lecture. Le prof et l'admin perdent la lecture du
-- code en clair (qu'aucun écran ne montre) et la création directe d'une demande (que seul le
-- serveur fait désormais).
--
-- ROLLBACK (les codes en clair supprimés ne reviennent pas : les anciennes demandes
-- recevraient un code neuf, sans lien envoyé correspondant) :
--   alter table public.parental_consents
--     add column consent_token uuid not null default gen_random_uuid(),
--     add constraint parental_consents_consent_token_key unique (consent_token);
--   create index idx_parental_consents_token on public.parental_consents (consent_token)
--     where status = 'pending'::public.consent_status;
--   recréer parental_consents_fill_token_hash, son trigger et guard_parental_consent_proof
--   telles que dans 20261221163158_consentement_jeton_empreinte.sql.

-- ---------------------------------------------------------------------------
-- 1. La garde Q76, sans la colonne en clair, et sans création par l'API (T53)
-- ---------------------------------------------------------------------------
-- Corps de 20261221163158_consentement_jeton_empreinte.sql : la branche INSERT refuse
-- désormais tout ; la ligne consent_token disparaît de la branche UPDATE.

create or replace function public.guard_parental_consent_proof()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
	if current_user not in ('authenticated', 'anon') then
		return new;
	end if;

	-- T53 : celui qui crée la demande choisit l'empreinte, donc connaît le lien qui l'accorde.
	-- Seul le serveur la crée (client service), et n'envoie le lien qu'au parent.
	if tg_op = 'INSERT' then
		raise exception 'Une demande de consentement n''est créée que par le serveur.'
			using errcode = '42501';
	end if;

	-- Une demande reste attachée à son élève et à son lien : sinon une preuve réelle
	-- pourrait être déplacée vers un autre élève. Le lien, c'est son empreinte :
	-- seul le serveur la change (renvoi du lien, client service).
	if new.consent_ip is distinct from old.consent_ip
		or new.student_id is distinct from old.student_id
		or new.consent_token_hash is distinct from old.consent_token_hash
		or new.consent_user_agent is distinct from old.consent_user_agent
		or new.consent_given_at is distinct from old.consent_given_at
		or (new.status = 'granted'::public.consent_status
			and old.status is distinct from 'granted'::public.consent_status) then
		raise exception 'La preuve du consentement n''est écrite que par le lien envoyé au parent.'
			using errcode = '42501';
	end if;

	return new;
end;
$$;

-- ---------------------------------------------------------------------------
-- 2. Plus de calcul de l'empreinte depuis le code en clair
-- ---------------------------------------------------------------------------

drop trigger if exists parental_consents_token_hash_trg on public.parental_consents;
drop function if exists public.parental_consents_fill_token_hash();

-- ---------------------------------------------------------------------------
-- 3. La colonne en clair
-- ---------------------------------------------------------------------------

drop index if exists public.idx_parental_consents_token;
alter table public.parental_consents drop column if exists consent_token;
