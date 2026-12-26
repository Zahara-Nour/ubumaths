-- Signaler un problème : phrase courte ou absente acceptée (chantier `un-souci`,
-- phase 0 validée par David le 2026-12-23).
--
-- La description d'un signalement devait compter au moins 20 caractères : un élève qui
-- écrivait « ça marche pas » était refusé. La phrase devient facultative ; vide, elle est
-- gardée vide. Le maximum (5 000 caractères) ne change pas, ni les règles du titre,
-- désormais composé par le serveur.
--
-- Accès : inchangé. L'auteur lit les siens, l'admin les lit tous ; aucune policy touchée.
--
-- Additive : la contrainte s'élargit, aucune ligne existante n'est touchée.
--
-- Rollback (après avoir complété les descriptions trop courtes, sinon la contrainte ne se
-- repose pas) :
--   ALTER TABLE public.bug_reports DROP CONSTRAINT bug_reports_description_check;
--   ALTER TABLE public.bug_reports ADD CONSTRAINT bug_reports_description_check
--     CHECK (char_length(description) >= 20 AND char_length(description) <= 5000);
--   COMMENT ON COLUMN public.bug_reports.description IS
--     'Detailed description with steps to reproduce (20-5000 characters)';

ALTER TABLE public.bug_reports DROP CONSTRAINT bug_reports_description_check;
ALTER TABLE public.bug_reports ADD CONSTRAINT bug_reports_description_check
	CHECK (char_length(description) <= 5000);

COMMENT ON COLUMN public.bug_reports.description IS
	'Phrase de l''auteur, facultative : vide s''il n''a rien écrit.';
