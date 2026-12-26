-- Temps des changements de page (`NAV`) dans la table des mesures de performance
-- (chantier `web-vitals-nav`, phase 0 validée par David le 2026-12-20).
--
-- LCP, FCP et TTFB ne mesurent que la page d'arrivée d'une visite. `NAV`, indicateur à
-- nous (pas à Google), est le temps d'un changement de page dans le site, du clic à la
-- page affichée avec ses données du serveur. Le navigateur n'en envoie qu'UN par visite,
-- tiré au hasard, et le serveur n'en garde qu'un par envoi : plusieurs, écrits ensemble,
-- laisseraient lire le parcours d'une visite. Les lignes d'un même envoi restent reliables
-- par qui lit la base (même transaction) : au plus quatre pages génériques par visite.
--
-- Accès : inchangé. Qui lit (l'admin seul) et qui écrit (le serveur seul, quatre colonnes)
-- restent les mêmes ; seule la liste des indicateurs acceptés s'allonge. Valeur bornée
-- comme les autres durées (0 à 600 000 ms, contrainte `web_vital_samples_value_check`).
--
-- Additive : aucune ligne existante n'est touchée.
--
-- Rollback (après avoir retiré les lignes `NAV`, sinon la contrainte ne se repose pas) :
--   DELETE FROM public.web_vital_samples WHERE metric = 'NAV';
--   ALTER TABLE public.web_vital_samples DROP CONSTRAINT web_vital_samples_metric_check;
--   ALTER TABLE public.web_vital_samples ADD CONSTRAINT web_vital_samples_metric_check
--     CHECK (metric IN ('LCP', 'FCP', 'TTFB', 'INP', 'CLS'));

ALTER TABLE public.web_vital_samples DROP CONSTRAINT web_vital_samples_metric_check;
ALTER TABLE public.web_vital_samples ADD CONSTRAINT web_vital_samples_metric_check
	CHECK (metric IN ('LCP', 'FCP', 'TTFB', 'INP', 'CLS', 'NAV'));

COMMENT ON COLUMN public.web_vital_samples.value IS
	'Millisecondes pour LCP, FCP, TTFB, INP et NAV ; sans unité pour CLS.';
COMMENT ON COLUMN public.web_vital_samples.metric IS
	'LCP, FCP, TTFB, INP, CLS (Google) ; NAV (à nous) : temps d''un changement de page '
	'dans le site, une mesure par visite au plus.';
