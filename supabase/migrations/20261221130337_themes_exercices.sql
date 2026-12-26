-- ============================================================================
-- Thèmes d'exercice (ADR 0058, chantier annales-bac, PR 2)
-- ============================================================================
--
-- Un thème dit de quoi parle un exercice, comme le dirait un prof qui le
-- feuillette (« Logarithme », « Convexité »). Liste fermée, à part de l'arbre,
-- 59 thèmes en 10 groupes ; plusieurs thèmes par exercice.
--
--   exercise_theme_groups  la liste des groupes (servent au filtre : OU dans un
--                          groupe, ET entre groupes) ;
--   exercise_themes        la liste des thèmes ;
--   exercise_theme_links   exercice ↔ thème, les thèmes CHOISIS (le filtre ne
--                          lit qu'eux) ;
--   exercise_theme_nodes   la correspondance thème ↔ nœud de l'arbre, qui sert
--                          seulement à PROPOSER des thèmes d'après les nœuds
--                          d'un exercice.
--
-- Correspondance DÉPLIÉE (David, 2026-12-21) : la table validée
-- (`docs/wip/annales-bac-table-themes.md`) dit « un nœud = lui et tout ce qui
-- est rangé dessous », avec des exceptions (« sauf ») ; elle est lue une fois
-- ici et écrite à raison d'une ligne par nœud et par thème. Un nœud ajouté plus
-- tard à l'arbre ne propose rien tant qu'on ne l'ajoute pas. « Géométrie sans
-- coordonnées » n'a pas de nœud : c'est une règle du code de proposition.
--
-- QUESTION D'ACCÈS (tranchée par David le 2026-12-21) — qui pourra lire quoi,
-- qu'il ne pouvait pas lire avant ?
--   - groupes, thèmes, correspondance : listes de référence sans donnée
--     personnelle, lisibles par tous, même sans compte (comme l'arbre) ; écrites
--     par l'admin seul ;
--   - thèmes d'un exercice : lus quand on peut lire l'exercice, écrits par le
--     prof auteur de l'exercice (mêmes policies que ses nœuds,
--     `exercise_classifications`) ;
--   - aucune donnée d'élève n'est lue en plus.
--
-- Additive : aucune table existante modifiée.
--
-- ROLLBACK :
--   drop table if exists public.exercise_theme_links;
--   drop table if exists public.exercise_theme_nodes;
--   drop table if exists public.exercise_themes;
--   drop table if exists public.exercise_theme_groups;
--   drop function if exists public.exercise_theme_links_active_theme();
-- ============================================================================

-- ============================================================================
-- 1. Tables
-- ============================================================================

create table public.exercise_theme_groups (
	id uuid primary key default gen_random_uuid(),
	key text not null unique,
	name text not null,
	position integer not null,
	created_at timestamptz not null default now(),

	constraint exercise_theme_groups_key_format check (key ~ '^[a-z0-9]+(-[a-z0-9]+)*$'),
	constraint exercise_theme_groups_name_not_blank check (btrim(name) <> '')
);

comment on table public.exercise_theme_groups is
	'Groupes de thèmes d''exercice (ADR 0058) : OU dans un groupe, ET entre groupes au filtre. Lecture publique, écriture admin.';

create table public.exercise_themes (
	id uuid primary key default gen_random_uuid(),
	key text not null unique,
	group_id uuid not null references public.exercise_theme_groups (id) on delete restrict,
	name text not null,
	position integer not null,
	archived_at timestamptz null,
	created_at timestamptz not null default now(),

	constraint exercise_themes_key_format check (key ~ '^[a-z0-9]+(-[a-z0-9]+)*$'),
	constraint exercise_themes_name_not_blank check (btrim(name) <> '')
);

comment on table public.exercise_themes is
	'Thèmes d''exercice (ADR 0058) : de quoi parle un exercice. Liste fermée, à part de l''arbre. Un nom se comprend sans son groupe. Lecture publique, écriture admin.';
comment on column public.exercise_themes.key is
	'Identifiant stable lu par le code (ex. la règle « Géométrie sans coordonnées »).';
comment on column public.exercise_themes.archived_at is
	'Thème retiré des listes : il ne se coche plus, ceux déjà posés restent.';

-- Nom unique, casse ignorée : un nom paraît seul sur la carte d'un exercice.
create unique index exercise_themes_name_key on public.exercise_themes (lower(name));
create index exercise_themes_group_id_idx on public.exercise_themes (group_id);

create table public.exercise_theme_links (
	exercise_id uuid not null references public.exercises (id) on delete cascade,
	theme_id uuid not null references public.exercise_themes (id) on delete restrict,
	created_at timestamptz not null default now(),
	primary key (exercise_id, theme_id)
);

comment on table public.exercise_theme_links is
	'Thèmes choisis d''un exercice (ADR 0058). Le filtre Thèmes ne lit qu''eux.';

-- « Quels exercices de ce thème ? » (filtre) et vérification de la FK RESTRICT.
create index exercise_theme_links_theme_id_idx on public.exercise_theme_links (theme_id);

create table public.exercise_theme_nodes (
	theme_id uuid not null references public.exercise_themes (id) on delete cascade,
	node_id uuid not null references public.classification_nodes (id) on delete cascade,
	primary key (theme_id, node_id)
);

comment on table public.exercise_theme_nodes is
	'Correspondance thème ↔ nœud de l''arbre, dépliée (une ligne par nœud). Sert seulement à proposer des thèmes d''après les nœuds d''un exercice (ADR 0058).';

-- « Quels thèmes proposent les nœuds de cet exercice ? »
create index exercise_theme_nodes_node_id_idx on public.exercise_theme_nodes (node_id);

-- Un thème archivé ne se coche plus (le serveur le refuse d'abord, en 400) ;
-- un lien déjà posé reste.
create function public.exercise_theme_links_active_theme()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
	if exists (
		select 1 from public.exercise_themes t
		where t.id = new.theme_id and t.archived_at is not null
	) then
		raise exception 'exercise theme is archived'
			using errcode = '23514';
	end if;
	return new;
end;
$$;

revoke execute on function public.exercise_theme_links_active_theme() from public, anon, authenticated;

create trigger exercise_theme_links_active_theme
	before insert or update of theme_id on public.exercise_theme_links
	for each row execute function public.exercise_theme_links_active_theme();

-- ============================================================================
-- 2. Droits et policies
-- ============================================================================

alter table public.exercise_theme_groups enable row level security;
alter table public.exercise_themes enable row level security;
alter table public.exercise_theme_links enable row level security;
alter table public.exercise_theme_nodes enable row level security;

revoke all on public.exercise_theme_groups from public, anon, authenticated;
revoke all on public.exercise_themes from public, anon, authenticated;
revoke all on public.exercise_theme_links from public, anon, authenticated;
revoke all on public.exercise_theme_nodes from public, anon, authenticated;

grant select on public.exercise_theme_groups to anon, authenticated;
grant select on public.exercise_themes to anon, authenticated;
grant select on public.exercise_theme_nodes to anon, authenticated;
grant select on public.exercise_theme_links to anon, authenticated;
grant insert, update, delete on public.exercise_theme_groups to authenticated;
grant insert, update, delete on public.exercise_themes to authenticated;
grant insert, update, delete on public.exercise_theme_nodes to authenticated;
grant insert, delete on public.exercise_theme_links to authenticated;

grant all on public.exercise_theme_groups to service_role;
grant all on public.exercise_themes to service_role;
grant all on public.exercise_theme_links to service_role;
grant all on public.exercise_theme_nodes to service_role;

-- Listes de référence : lecture publique, écriture admin (comme l'arbre).

create policy "Anyone can read exercise theme groups"
	on public.exercise_theme_groups for select
	to anon, authenticated
	using (true);

create policy "Admins can insert exercise theme groups"
	on public.exercise_theme_groups for insert
	to authenticated
	with check (public.is_admin());

create policy "Admins can update exercise theme groups"
	on public.exercise_theme_groups for update
	to authenticated
	using (public.is_admin())
	with check (public.is_admin());

create policy "Admins can delete exercise theme groups"
	on public.exercise_theme_groups for delete
	to authenticated
	using (public.is_admin());

create policy "Anyone can read exercise themes"
	on public.exercise_themes for select
	to anon, authenticated
	using (true);

create policy "Admins can insert exercise themes"
	on public.exercise_themes for insert
	to authenticated
	with check (public.is_admin());

create policy "Admins can update exercise themes"
	on public.exercise_themes for update
	to authenticated
	using (public.is_admin())
	with check (public.is_admin());

create policy "Admins can delete exercise themes"
	on public.exercise_themes for delete
	to authenticated
	using (public.is_admin());

create policy "Anyone can read exercise theme nodes"
	on public.exercise_theme_nodes for select
	to anon, authenticated
	using (true);

create policy "Admins can insert exercise theme nodes"
	on public.exercise_theme_nodes for insert
	to authenticated
	with check (public.is_admin());

create policy "Admins can update exercise theme nodes"
	on public.exercise_theme_nodes for update
	to authenticated
	using (public.is_admin())
	with check (public.is_admin());

create policy "Admins can delete exercise theme nodes"
	on public.exercise_theme_nodes for delete
	to authenticated
	using (public.is_admin());

-- Thèmes d'un exercice : mêmes règles que ses nœuds (`exercise_classifications`).
-- `exercises` (pas de SECURITY DEFINER) : on voit les thèmes exactement quand on
-- voit l'exercice (public, auteur, élève affecté).

create policy "Read theme links of readable exercises"
	on public.exercise_theme_links for select
	to anon, authenticated
	using (
		exists (
			select 1 from public.exercises e
			where e.id = exercise_theme_links.exercise_id
		)
	);

-- Écriture : rôle teacher ET auteur de l'exercice, sans l'élargir (l'admin n'y
-- figure pas, comme pour les nœuds). Pas d'UPDATE : un lien se pose ou se retire.

create policy "Teachers can insert theme links of own exercises"
	on public.exercise_theme_links for insert
	to authenticated
	with check (
		exists (
			select 1 from public.profiles p
			where p.id = auth.uid() and p.role = 'teacher'::public.user_role
		)
		and exists (
			select 1 from public.exercises e
			where e.id = exercise_theme_links.exercise_id
				and e.created_by = auth.uid()
		)
	);

create policy "Teachers can delete theme links of own exercises"
	on public.exercise_theme_links for delete
	to authenticated
	using (
		exists (
			select 1 from public.profiles p
			where p.id = auth.uid() and p.role = 'teacher'::public.user_role
		)
		and exists (
			select 1 from public.exercises e
			where e.id = exercise_theme_links.exercise_id
				and e.created_by = auth.uid()
		)
	);

-- ============================================================================
-- 3. Groupes et thèmes (liste validée par David le 2026-12-21)
-- ============================================================================

insert into public.exercise_theme_groups (key, name, position) values
	('analyse', 'Analyse', 1),
	('calcul-algebre', 'Calcul et algèbre', 2),
	('arithmetique', 'Arithmétique', 3),
	('complexes', 'Nombres complexes', 4),
	('matrices', 'Matrices', 5),
	('graphes', 'Graphes', 6),
	('probabilites-statistiques', 'Probabilités et statistiques', 7),
	('geometrie-ou', 'Géométrie : où', 8),
	('geometrie-avec-quoi', 'Géométrie : avec quoi', 9),
	('geometrie-pour-quoi', 'Géométrie : pour faire quoi', 10);

insert into public.exercise_themes (key, group_id, name, position)
select v.key, g.id, v.name, v.position
from (values
	('analyse', 'generalites-fonctions', 'Généralités sur les fonctions', 1),
	('analyse', 'fonctions-reference', 'Fonctions de référence', 2),
	('analyse', 'fonctions-affines', 'Fonctions affines', 3),
	('analyse', 'second-degre', 'Second degré', 4),
	('analyse', 'derivation', 'Dérivation', 5),
	('analyse', 'optimisation', 'Optimisation', 6),
	('analyse', 'exponentielle', 'Exponentielle', 7),
	('analyse', 'logarithme', 'Logarithme', 8),
	('analyse', 'fonctions-trigonometriques', 'Fonctions trigonométriques', 9),
	('analyse', 'cercle-trigonometrique', 'Cercle trigonométrique', 10),
	('analyse', 'suites', 'Suites', 11),
	('analyse', 'recurrence', 'Récurrence', 12),
	('analyse', 'limites-suites', 'Limites de suites', 13),
	('analyse', 'limites-fonctions', 'Limites de fonctions', 14),
	('analyse', 'continuite-tvi', 'Continuité et TVI', 15),
	('analyse', 'convexite', 'Convexité', 16),
	('analyse', 'primitives', 'Primitives', 17),
	('analyse', 'calcul-integral', 'Calcul intégral', 18),
	('analyse', 'equations-differentielles', 'Équations différentielles', 19),
	('calcul-algebre', 'calcul-numerique', 'Calcul numérique', 1),
	('calcul-algebre', 'calcul-litteral', 'Calcul littéral', 2),
	('calcul-algebre', 'equations-inequations', 'Équations et inéquations', 3),
	('calcul-algebre', 'reels-intervalles', 'Nombres réels et intervalles', 4),
	('calcul-algebre', 'pourcentages-evolutions', 'Pourcentages et évolutions', 5),
	('calcul-algebre', 'logique-raisonnement', 'Logique et raisonnement', 6),
	('arithmetique', 'divisibilite', 'Divisibilité et division euclidienne', 1),
	('arithmetique', 'nombres-premiers', 'Nombres premiers', 2),
	('arithmetique', 'congruences', 'Congruences', 3),
	('arithmetique', 'pgcd-bezout-gauss', 'PGCD, Bézout et Gauss', 4),
	('complexes', 'complexes-forme-algebrique', 'Complexes : forme algébrique', 1),
	('complexes', 'complexes-module-argument', 'Complexes : module, argument, forme exponentielle', 2),
	('complexes', 'complexes-equations', 'Complexes : équations polynomiales', 3),
	('complexes', 'complexes-geometrie', 'Complexes et géométrie', 4),
	('matrices', 'calcul-matriciel', 'Calcul matriciel', 1),
	('matrices', 'systemes-matrices', 'Systèmes linéaires et matrices', 2),
	('matrices', 'suites-matrices', 'Suites et matrices', 3),
	('graphes', 'graphes-connexite', 'Graphes : vocabulaire et connexité', 1),
	('graphes', 'matrice-adjacence', 'Matrice d''adjacence et chemins', 2),
	('graphes', 'chaines-markov', 'Chaînes de Markov', 3),
	('probabilites-statistiques', 'statistiques', 'Statistiques', 1),
	('probabilites-statistiques', 'statistiques-deux-variables', 'Statistiques à deux variables', 2),
	('probabilites-statistiques', 'echantillonnage', 'Échantillonnage', 3),
	('probabilites-statistiques', 'probabilites-simples', 'Probabilités simples', 4),
	('probabilites-statistiques', 'probabilites-conditionnelles', 'Probabilités conditionnelles', 5),
	('probabilites-statistiques', 'variables-aleatoires', 'Variables aléatoires', 6),
	('probabilites-statistiques', 'loi-binomiale', 'Loi binomiale', 7),
	('probabilites-statistiques', 'loi-geometrique', 'Loi géométrique', 8),
	('probabilites-statistiques', 'loi-exponentielle', 'Loi exponentielle', 9),
	('probabilites-statistiques', 'loi-poisson', 'Loi de Poisson', 10),
	('probabilites-statistiques', 'loi-uniforme-continue', 'Loi uniforme continue', 11),
	('probabilites-statistiques', 'denombrement', 'Dénombrement', 12),
	('probabilites-statistiques', 'concentration', 'Concentration et loi des grands nombres', 13),
	('geometrie-ou', 'geometrie-plane', 'Géométrie plane', 1),
	('geometrie-ou', 'geometrie-espace', 'Géométrie dans l''espace', 2),
	('geometrie-avec-quoi', 'geometrie-avec-coordonnees', 'Géométrie avec coordonnées', 1),
	('geometrie-avec-quoi', 'geometrie-sans-coordonnees', 'Géométrie sans coordonnées', 2),
	('geometrie-pour-quoi', 'geometrie-configurations', 'Géométrie : configurations', 1),
	('geometrie-pour-quoi', 'geometrie-transformations', 'Géométrie : transformations', 2),
	('geometrie-pour-quoi', 'geometrie-mesures', 'Géométrie : mesures', 3)
) as v (group_key, key, name, position)
join public.exercise_theme_groups g on g.key = v.group_key;

-- ============================================================================
-- 4. Correspondance thème ↔ nœuds, dépliée
-- ============================================================================
--
-- Chaque ligne de la table validée : un chemin de l'arbre (noms séparés par
-- « › ») et sa portée : 'tree' = le nœud et toute sa descendance, 'self' = le
-- nœud seul. Les exceptions « sauf » retirent un nœud et sa descendance pour un
-- thème. Seuls les notions et sous-notions sont gardées (un exercice ne se
-- range pas sur une branche). Un chemin introuvable ou ambigu arrête la
-- migration.

create temporary table theme_node_rules (
	theme_key text not null,
	path text not null,
	scope text not null check (scope in ('tree', 'self'))
);

create temporary table theme_node_exceptions (
	theme_key text not null,
	path text not null
);

insert into theme_node_rules (theme_key, path, scope) values
	-- Analyse
	('generalites-fonctions', 'Fonctions › Généralités sur les fonctions', 'tree'),
	('fonctions-reference', 'Fonctions › Fonction carré', 'tree'),
	('fonctions-reference', 'Fonctions › Fonction inverse', 'tree'),
	('fonctions-reference', 'Fonctions › Fonction racine carrée', 'tree'),
	('fonctions-reference', 'Fonctions › Fonction cube', 'tree'),
	('fonctions-reference', 'Fonctions › Fonction valeur absolue', 'tree'),
	('fonctions-affines', 'Fonctions › Fonctions affines', 'tree'),
	('second-degre', 'Fonctions › Second degré', 'tree'),
	('second-degre', 'Algèbre › Équations : second degré', 'tree'),
	('second-degre', 'Algèbre › Inéquations : second degré', 'tree'),
	('second-degre', 'Géométrie › Géométrie repérée › parabole', 'tree'),
	('second-degre', 'Nombres complexes › Équations polynomiales › degré 3 et factorisation', 'tree'),
	('derivation', 'Fonctions › Dérivation', 'tree'),
	('optimisation', 'Fonctions › Généralités sur les fonctions › extremums', 'tree'),
	('optimisation', 'Fonctions › Dérivation › variations et extremums', 'tree'),
	('exponentielle', 'Fonctions › Fonction exponentielle', 'tree'),
	('logarithme', 'Fonctions › Logarithmes', 'tree'),
	('fonctions-trigonometriques', 'Fonctions › Fonctions trigonométriques', 'tree'),
	('cercle-trigonometrique', 'Fonctions › Fonctions trigonométriques › cercle et radians', 'tree'),
	('cercle-trigonometrique', 'Fonctions › Fonctions trigonométriques › cosinus et sinus d''un réel', 'tree'),
	('cercle-trigonometrique', 'Fonctions › Fonctions trigonométriques › angles associés', 'tree'),
	('suites', 'Suites › Généralités sur les suites', 'tree'),
	('suites', 'Suites › Suites arithmétiques', 'tree'),
	('suites', 'Suites › Suites géométriques', 'tree'),
	('suites', 'Suites › Modèles d''évolution', 'tree'),
	('suites', 'Suites › Suites récurrentes', 'tree'),
	('suites', 'Suites › Suites arithmético-géométriques', 'tree'),
	('recurrence', 'Suites › Raisonnement par récurrence', 'tree'),
	('limites-suites', 'Suites › Limites de suites', 'tree'),
	('limites-fonctions', 'Fonctions › Limites de fonctions', 'tree'),
	('continuite-tvi', 'Fonctions › Continuité', 'tree'),
	('convexite', 'Fonctions › Convexité', 'tree'),
	('primitives', 'Équations différentielles › y′ = f › primitives : notion', 'tree'),
	('primitives', 'Équations différentielles › y′ = f › primitives des fonctions de référence', 'tree'),
	('primitives', 'Équations différentielles › y′ = f › forme (v′∘u)×u′', 'tree'),
	('calcul-integral', 'Intégration', 'tree'),
	('equations-differentielles', 'Équations différentielles › Généralités', 'tree'),
	('equations-differentielles', 'Équations différentielles › y′ = ay', 'tree'),
	('equations-differentielles', 'Équations différentielles › y′ = ay + b', 'tree'),
	('equations-differentielles', 'Équations différentielles › y′ = ay + f', 'tree'),
	('equations-differentielles', 'Équations différentielles › y′ = f', 'self'),
	-- Calcul et algèbre
	('calcul-numerique', 'Nombres et calculs › Fractions : sens et écritures', 'tree'),
	('calcul-numerique', 'Nombres et calculs › Fractions : calculs', 'tree'),
	('calcul-numerique', 'Nombres et calculs › Puissances : sens et écritures', 'tree'),
	('calcul-numerique', 'Nombres et calculs › Puissances : calculs', 'tree'),
	('calcul-numerique', 'Nombres et calculs › Racines carrées : sens et écritures', 'tree'),
	('calcul-numerique', 'Nombres et calculs › Racines carrées : calculs', 'tree'),
	('calcul-numerique', 'Nombres et calculs › Relatifs : calculs', 'tree'),
	('calcul-numerique', 'Nombres et calculs › Entiers : priorités opératoires', 'tree'),
	('calcul-numerique', 'Nombres et calculs › Décimaux : numération › arrondis et ordres de grandeur', 'tree'),
	('calcul-numerique', 'Nombres et calculs › Décimaux : numération › encadrement', 'tree'),
	('calcul-litteral', 'Algèbre › Calcul littéral', 'tree'),
	('equations-inequations', 'Algèbre › Équations : premier degré', 'tree'),
	('equations-inequations', 'Algèbre › Équations : produit et quotient', 'tree'),
	('equations-inequations', 'Algèbre › Inéquations : premier degré', 'tree'),
	('equations-inequations', 'Algèbre › Inéquations : produit et quotient', 'tree'),
	('equations-inequations', 'Algèbre › Inégalités', 'tree'),
	('equations-inequations', 'Géométrie › Géométrie repérée › intersection de deux droites', 'tree'),
	('reels-intervalles', 'Ensembles › Ensembles de nombres', 'tree'),
	('reels-intervalles', 'Fonctions › Fonction valeur absolue › définition et distance', 'tree'),
	('pourcentages-evolutions', 'Proportionnalité › Pourcentages', 'tree'),
	('pourcentages-evolutions', 'Proportionnalité › Évolutions', 'tree'),
	('logique-raisonnement', 'Logique', 'tree'),
	-- Arithmétique
	('divisibilite', 'Arithmétique › Divisibilité', 'tree'),
	('divisibilite', 'Nombres et calculs › Entiers : division › division euclidienne', 'tree'),
	('nombres-premiers', 'Arithmétique › Nombres premiers', 'tree'),
	('congruences', 'Arithmétique › Congruences', 'tree'),
	('pgcd-bezout-gauss', 'Arithmétique › PGCD, Bézout et Gauss', 'tree'),
	-- Nombres complexes
	('complexes-forme-algebrique', 'Nombres complexes › Forme algébrique', 'tree'),
	('complexes-module-argument', 'Nombres complexes › Module et argument', 'tree'),
	('complexes-module-argument', 'Nombres complexes › Formes trigo. et exponentielle', 'tree'),
	('complexes-equations', 'Nombres complexes › Équations polynomiales', 'tree'),
	('complexes-geometrie', 'Nombres complexes › Interprétation géométrique', 'tree'),
	-- Matrices
	('calcul-matriciel', 'Matrices › Calcul matriciel', 'tree'),
	('calcul-matriciel', 'Matrices › Transformations du plan', 'tree'),
	('systemes-matrices', 'Matrices › Systèmes linéaires', 'tree'),
	('suites-matrices', 'Matrices › Suites et matrices', 'tree'),
	-- Graphes
	('graphes-connexite', 'Graphes › Vocabulaire des graphes', 'tree'),
	('graphes-connexite', 'Graphes › Chaînes et connexité', 'tree'),
	('matrice-adjacence', 'Graphes › Matrice d''adjacence', 'tree'),
	('chaines-markov', 'Graphes › Chaînes de Markov', 'tree'),
	-- Probabilités et statistiques
	('statistiques', 'Statistiques › Représenter des données', 'tree'),
	('statistiques', 'Statistiques › Indicateurs', 'tree'),
	('statistiques', 'Statistiques › Tableaux croisés', 'tree'),
	('statistiques-deux-variables', 'Statistiques › Statistique à deux variables', 'tree'),
	('echantillonnage', 'Statistiques › Échantillonnage', 'tree'),
	('echantillonnage', 'Probabilités › Loi binomiale › intervalle de fluctuation', 'tree'),
	('probabilites-simples', 'Probabilités › Expériences aléatoires', 'tree'),
	('probabilites-simples', 'Probabilités › Autres lois › loi uniforme discrète', 'tree'),
	('probabilites-conditionnelles', 'Probabilités › Probabilités conditionnelles', 'tree'),
	('variables-aleatoires', 'Probabilités › Variables aléatoires', 'tree'),
	('variables-aleatoires', 'Probabilités › Sommes et concentration › espérance et variance d''une somme', 'tree'),
	('loi-binomiale', 'Probabilités › Loi binomiale', 'tree'),
	('loi-geometrique', 'Probabilités › Autres lois › loi géométrique', 'tree'),
	('loi-geometrique', 'Probabilités › Autres lois › absence de mémoire', 'tree'),
	('loi-exponentielle', 'Probabilités › Autres lois › loi exponentielle', 'tree'),
	('loi-exponentielle', 'Probabilités › Autres lois › absence de mémoire', 'tree'),
	('loi-exponentielle', 'Probabilités › Autres lois › densité et aire', 'tree'),
	('loi-exponentielle', 'Probabilités › Autres lois › fonction de répartition', 'tree'),
	('loi-exponentielle', 'Probabilités › Autres lois › espérance et variance', 'tree'),
	('loi-poisson', 'Probabilités › Autres lois › loi de Poisson', 'tree'),
	('loi-uniforme-continue', 'Probabilités › Autres lois › loi uniforme continue', 'tree'),
	('loi-uniforme-continue', 'Probabilités › Autres lois › densité et aire', 'tree'),
	('loi-uniforme-continue', 'Probabilités › Autres lois › fonction de répartition', 'tree'),
	('loi-uniforme-continue', 'Probabilités › Autres lois › espérance et variance', 'tree'),
	('denombrement', 'Dénombrement', 'tree'),
	('denombrement', 'Ensembles › Opérations sur les ensembles', 'tree'),
	('denombrement', 'Ensembles › Cardinal et produit cartésien', 'tree'),
	('concentration', 'Probabilités › Sommes et concentration', 'tree'),
	-- Géométrie : où
	('geometrie-plane', 'Géométrie › Vecteurs', 'tree'),
	('geometrie-plane', 'Géométrie › Géométrie repérée', 'tree'),
	('geometrie-plane', 'Géométrie › Produit scalaire', 'tree'),
	('geometrie-plane', 'Géométrie › Figures planes', 'tree'),
	('geometrie-plane', 'Géométrie › Théorème de Pythagore', 'tree'),
	('geometrie-plane', 'Géométrie › Théorème de Thalès', 'tree'),
	('geometrie-plane', 'Géométrie › Trigonométrie du triangle rectangle', 'tree'),
	('geometrie-plane', 'Géométrie › Symétrie axiale', 'tree'),
	('geometrie-plane', 'Géométrie › Symétrie centrale', 'tree'),
	('geometrie-plane', 'Géométrie › Translations', 'tree'),
	('geometrie-plane', 'Géométrie › Rotations', 'tree'),
	('geometrie-plane', 'Géométrie › Homothéties', 'tree'),
	('geometrie-plane', 'Géométrie › Triangles semblables', 'tree'),
	('geometrie-plane', 'Nombres complexes › Interprétation géométrique', 'tree'),
	('geometrie-espace', 'Géométrie › Espace', 'tree'),
	('geometrie-espace', 'Géométrie › Orthogonalité et distances dans l''espace', 'tree'),
	('geometrie-espace', 'Géométrie › Solides', 'tree'),
	('geometrie-espace', 'Géométrie › Repérage dans l''espace', 'tree'),
	-- Géométrie : avec quoi (« sans coordonnées » : règle du code, pas de nœud)
	('geometrie-avec-coordonnees', 'Géométrie › Vecteurs › coordonnées', 'tree'),
	('geometrie-avec-coordonnees', 'Géométrie › Géométrie repérée', 'tree'),
	('geometrie-avec-coordonnees', 'Géométrie › Espace › coordonnées', 'tree'),
	('geometrie-avec-coordonnees', 'Géométrie › Espace › représentation paramétrique', 'tree'),
	('geometrie-avec-coordonnees', 'Géométrie › Orthogonalité et distances dans l''espace › vecteur normal et équation cartésienne', 'tree'),
	('geometrie-avec-coordonnees', 'Géométrie › Repérage dans l''espace', 'tree'),
	-- Géométrie : pour faire quoi
	('geometrie-configurations', 'Géométrie › Figures planes', 'tree'),
	('geometrie-configurations', 'Géométrie › Espace › colinéarité et alignement', 'tree'),
	('geometrie-configurations', 'Géométrie › Espace › coplanarité et décomposition', 'tree'),
	('geometrie-configurations', 'Géométrie › Espace › positions relatives et intersections', 'tree'),
	('geometrie-configurations', 'Géométrie › Orthogonalité et distances dans l''espace › orthogonalité de droites et plans', 'tree'),
	('geometrie-configurations', 'Géométrie › Produit scalaire › lieux de points', 'tree'),
	('geometrie-configurations', 'Géométrie › Vecteurs › colinéarité', 'tree'),
	('geometrie-transformations', 'Géométrie › Symétrie axiale', 'tree'),
	('geometrie-transformations', 'Géométrie › Symétrie centrale', 'tree'),
	('geometrie-transformations', 'Géométrie › Translations', 'tree'),
	('geometrie-transformations', 'Géométrie › Rotations', 'tree'),
	('geometrie-transformations', 'Géométrie › Homothéties', 'tree'),
	('geometrie-transformations', 'Géométrie › Agrandissement et réduction', 'tree'),
	('geometrie-transformations', 'Matrices › Transformations du plan', 'tree'),
	('geometrie-mesures', 'Géométrie › Théorème de Pythagore', 'tree'),
	('geometrie-mesures', 'Géométrie › Théorème de Thalès', 'tree'),
	('geometrie-mesures', 'Géométrie › Trigonométrie du triangle rectangle', 'tree'),
	('geometrie-mesures', 'Géométrie › Produit scalaire › angles et longueurs', 'tree'),
	('geometrie-mesures', 'Géométrie › Orthogonalité et distances dans l''espace › projeté orthogonal', 'tree'),
	('geometrie-mesures', 'Géométrie › Orthogonalité et distances dans l''espace › angles', 'tree'),
	('geometrie-mesures', 'Géométrie › Géométrie repérée › milieu et distance', 'tree'),
	('geometrie-mesures', 'Géométrie › Vecteurs › norme', 'tree'),
	('geometrie-mesures', 'Grandeurs et mesures › Aires', 'tree'),
	('geometrie-mesures', 'Grandeurs et mesures › Volumes', 'tree'),
	('geometrie-mesures', 'Grandeurs et mesures › Périmètres', 'tree'),
	('geometrie-mesures', 'Grandeurs et mesures › Angles', 'tree');

insert into theme_node_exceptions (theme_key, path) values
	-- « Fonctions trigonométriques, sauf ses trois sous-notions du Cercle trigonométrique »
	('fonctions-trigonometriques', 'Fonctions › Fonctions trigonométriques › cercle et radians'),
	('fonctions-trigonometriques', 'Fonctions › Fonctions trigonométriques › cosinus et sinus d''un réel'),
	('fonctions-trigonometriques', 'Fonctions › Fonctions trigonométriques › angles associés'),
	-- « Sommes et concentration (sauf espérance et variance d'une somme) »
	('concentration', 'Probabilités › Sommes et concentration › espérance et variance d''une somme');

do $migration$
declare
	missing text;
begin
	-- Chemins de l'arbre actif (le même en local et en prod, vérifié le 2026-12-21).
	create temporary table theme_node_paths as
	with recursive t as (
		select n.id, n.kind, n.name::text as path, array[n.id] as lineage
		from public.classification_nodes n
		where n.parent_id is null and n.archived_at is null
		union all
		select c.id, c.kind, t.path || ' › ' || c.name, t.lineage || c.id
		from public.classification_nodes c
		join t on c.parent_id = t.id
		where c.archived_at is null
	)
	select id, kind, path, lineage from t;

	select string_agg(p, ' | ') into missing
	from (
		select r.path as p from theme_node_rules r
		union
		select e.path from theme_node_exceptions e
	) all_paths
	where (select count(*) from theme_node_paths tp where tp.path = all_paths.p) <> 1;

	if missing is not null then
		raise exception 'Chemins de l''arbre introuvables ou ambigus : %', missing;
	end if;

	select string_agg(distinct k, ', ') into missing
	from (
		select theme_key as k from theme_node_rules
		union
		select theme_key from theme_node_exceptions
	) keys
	where not exists (select 1 from public.exercise_themes t where t.key = keys.k);

	if missing is not null then
		raise exception 'Thèmes inconnus : %', missing;
	end if;

	insert into public.exercise_theme_nodes (theme_id, node_id)
	select distinct th.id, target.id
	from theme_node_rules r
	join public.exercise_themes th on th.key = r.theme_key
	join theme_node_paths root on root.path = r.path
	join theme_node_paths target
		on (r.scope = 'self' and target.id = root.id)
		or (r.scope = 'tree' and root.id = any (target.lineage))
	where target.kind in ('notion', 'subnotion')
		and not exists (
			select 1
			from theme_node_exceptions x
			join theme_node_paths xp on xp.path = x.path
			where x.theme_key = r.theme_key
				and xp.id = any (target.lineage)
		);
end;
$migration$;

drop table theme_node_paths;
drop table theme_node_rules;
drop table theme_node_exceptions;
