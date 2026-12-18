-- V265 — copie de l'élève d'un carnet assigné non verrouillé
-- ==========================================================
--
-- Décisions de David (2026-12-18) : à l'ouverture d'un carnet assigné dont
-- l'assignation n'est pas en lecture seule, l'élève travaille dans une copie
-- enregistrée à lui, créée la première fois et retrouvée ensuite. Cette
-- migration ajoute le lien copie → carnet d'origine.
--
-- Question d'accès : qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
-- Personne. Aucune policy n'est touchée : l'élève crée déjà ses propres
-- carnets (« Users can insert own notebooks with limit »), le prof lit déjà
-- ceux de ses élèves (« Teachers can read student notebooks »). La copie est
-- un carnet de l'élève comme un autre ; elle compte dans la limite de 50.
--
-- Additive : une colonne nullable, une clé étrangère, un index unique partiel.
--
-- Clé étrangère `ON DELETE SET NULL` : le prof supprime son carnet, la copie
-- de l'élève reste à l'élève, simplement déliée. L'action de la clé étrangère
-- passe sans la RLS (elle s'exécute avec les droits du propriétaire de la
-- table), comme toute action référentielle.
--
-- Rollback :
--   DROP INDEX IF EXISTS public.python_notebooks_copie_eleve_unique;
--   ALTER TABLE public.python_notebooks DROP COLUMN IF EXISTS source_notebook_id;

ALTER TABLE public.python_notebooks
	ADD COLUMN source_notebook_id uuid
		REFERENCES public.python_notebooks (id) ON DELETE SET NULL;

COMMENT ON COLUMN public.python_notebooks.source_notebook_id IS
	'Carnet d''origine quand ce carnet est la copie d''un élève d''un carnet assigné non verrouillé (V265). NULL sinon.';

-- Une seule copie par élève et carnet d'origine ; sert aussi la recherche de
-- la copie à l'ouverture (author_id, source_notebook_id).
CREATE UNIQUE INDEX python_notebooks_copie_eleve_unique
	ON public.python_notebooks (author_id, source_notebook_id)
	WHERE source_notebook_id IS NOT NULL;

-- Sert le `ON DELETE SET NULL` (recherche des copies d'un carnet supprimé).
CREATE INDEX python_notebooks_source_notebook_id_idx
	ON public.python_notebooks (source_notebook_id)
	WHERE source_notebook_id IS NOT NULL;
