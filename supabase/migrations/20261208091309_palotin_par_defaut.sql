-- Palotin tiré au hasard dès la création du compte élève (chantier `palotin-par-defaut`).
--
-- Besoin (décidé par David le 2026-12-08, docs/wip/palotin-par-defaut-progress.md) : l'élève
-- qui vient de s'inscrire n'est plus arrêté par le quiz du Palotin. Il reçoit un Palotin tiré
-- au hasard (Giron, Pile, Cotice) ; un bandeau du tableau de bord l'invite à le choisir, et il
-- peut le fermer. Choisir depuis le bandeau est gratuit et ne compte pas comme un changement.
--
-- Deux dates neuves sur la fiche du Palotin :
--   - `chosen_at` : vide = tiré au hasard, pas encore choisi par l'élève ;
--   - `choice_reminder_dismissed_at` : bandeau fermé (retenu en base, tous appareils).
--
-- Question d'accès (tranchée par David le 2026-12-08, « je te suis » sur la recommandation) :
-- l'élève (sa ligne) et le prof (ses élèves) lisent ces deux dates, par les policies SELECT
-- existantes de `student_buddies`, comme le reste de la fiche. Le prof voit donc si un élève
-- a choisi son Palotin ou l'a reçu au hasard. Personne d'autre ne gagne de lecture. Aucune
-- policy d'écriture n'est ajoutée : seul le serveur (client service) écrit la table, depuis
-- 20261017090100.
--
-- Données existantes :
--   - les élèves qui ont déjà un Palotin l'ont choisi par le quiz : `chosen_at` = date de
--     création de la ligne, pas de bandeau ;
--   - les élèves sans Palotin (22 en prod le 2026-12-08) en reçoivent un au hasard, avec le
--     bandeau, comme les nouveaux (décision B de David).
--
-- Qui gagne quoi : l'élève sans Palotin en reçoit un ; le prof lit deux dates de plus sur la
-- fiche de ses élèves. Qui perd quoi : rien.
--
-- Rollback (perte : quel Palotin a été tiré ou choisi reste, seules les deux dates partent ;
-- les Palotins tirés restent attribués) :
--   DROP TRIGGER IF EXISTS trigger_assign_default_palotin ON public.profiles;
--   DROP FUNCTION IF EXISTS public.assign_default_palotin();
--   ALTER TABLE public.student_buddies
--     DROP COLUMN IF EXISTS chosen_at,
--     DROP COLUMN IF EXISTS choice_reminder_dismissed_at;

ALTER TABLE public.student_buddies
  ADD COLUMN chosen_at timestamptz,
  ADD COLUMN choice_reminder_dismissed_at timestamptz;

COMMENT ON COLUMN public.student_buddies.chosen_at IS
  'Palotin choisi par l''élève (quiz ou changement) ; vide = tiré au hasard à la création du compte (2026-12-08).';
COMMENT ON COLUMN public.student_buddies.choice_reminder_dismissed_at IS
  'Bandeau « choisis ton Palotin » fermé par l''élève (2026-12-08).';

-- Les Palotins existants ont été choisis par le quiz.
UPDATE public.student_buddies SET chosen_at = created_at WHERE chosen_at IS NULL;

-- Un Palotin tiré au hasard pour un profil élève neuf. ⚠️ `handle_new_user` crée TOUT profil en
-- élève (rôle écrit en dur), un prof ou un admin n'est promu qu'ensuite : il garde une ligne
-- `student_buddies` inutile, sans effet (aucun écran prof ne lit son propre Palotin), comme sa ligne
-- `game_players` (même trigger AFTER INSERT, `create_game_profile_for_new_user`). SECURITY DEFINER : la ligne est écrite
-- quel que soit le chemin de création du profil (inscription, parent, import, admin), alors
-- qu'aucun rôle connecté n'a le droit d'écrire `student_buddies`. Fonction de trigger seulement
-- (Postgres refuse de l'appeler hors déclencheur) ; elle n'écrit que la ligne du profil inséré.
CREATE FUNCTION public.assign_default_palotin()
RETURNS trigger
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, pg_temp
AS $$
BEGIN
  IF NEW.role = 'student' THEN
    INSERT INTO public.student_buddies (student_id, palotin_type)
    VALUES (NEW.id, (ARRAY['giron', 'pile', 'cotice'])[1 + floor(random() * 3)::int])
    ON CONFLICT (student_id) DO NOTHING;
  END IF;
  RETURN NEW;
END;
$$;

ALTER FUNCTION public.assign_default_palotin() OWNER TO postgres;
REVOKE ALL ON FUNCTION public.assign_default_palotin() FROM PUBLIC, anon, authenticated;

COMMENT ON FUNCTION public.assign_default_palotin() IS
  'Palotin tiré au hasard pour un profil élève neuf (chantier palotin-par-defaut, 2026-12-08).';

CREATE TRIGGER trigger_assign_default_palotin
  AFTER INSERT ON public.profiles
  FOR EACH ROW EXECUTE FUNCTION public.assign_default_palotin();

-- Rattrapage : les élèves sans Palotin en reçoivent un, tiré pour chacun.
INSERT INTO public.student_buddies (student_id, palotin_type)
SELECT p.id, (ARRAY['giron', 'pile', 'cotice'])[1 + floor(random() * 3)::int]
FROM public.profiles p
WHERE p.role = 'student'
  AND NOT EXISTS (SELECT 1 FROM public.student_buddies b WHERE b.student_id = p.id)
ON CONFLICT (student_id) DO NOTHING;
