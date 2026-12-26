-- ============================================================================
-- Champs des exercices existants complétés (annales-bac, PR 7, lot 7d)
-- ============================================================================
--
-- 1. 41 corrections écrites, à la place d'un caractère de remplissage (« * » ou « a »), et leur version
--    anglaise pour les 32 exercices dont l'énoncé est déjà traduit (modèle validé par David, 2026-12-23).
-- 2. 26 titres manquants, français et anglais ; 4 titres dont une faute est corrigée.
-- 3. 29 catégories remises d'accord avec l'ADR 0058 ; format « QCM » d'un exercice.
-- 4. Tag `python` de 10 exercices dont l'énoncé contient du Python.
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
--   Aucune règle ne change, mais une vraie correction remplace un caractère : l'élève qui a l'un de ces
--   exercices dans une fiche la lira une fois la correction libérée, par la page. L'API ne la donne pas
--   avant (`20261222131834_corrections_fiches_base.sql`) : aucun des 41 n'est public ni donné seul.
--   Aucune donnée d'élève. Énoncés inchangés.
--
-- Un `slug` absent (base locale, CI) est ignoré. Correction, titre, catégorie ou format changés depuis
-- le relevé : tout s'arrête.
-- Prouvée par tests/integration/exercices-champs-7d.test.ts.
--
-- Rollback (d'un seul envoi, entre `begin;` et `commit;`) : remet les valeurs d'avant, même retouchées depuis.
-- Il efface aussi une traduction de titre ou un tag `python` ajoutés depuis à la main sur ces exercices.
-- Après `db:migrate` : compter 41 corrections, 26 titres, 10 tags `python` (un absent passe en silence).
-- ROLLBACK:BEGIN
-- create temp table _rb_corrections (slug text, avant text, anglais boolean);
-- insert into _rb_corrections values
-- 	('algebre-47quwm6p', '*', true),
-- 	('algebre-53uxqfck', '*', true),
-- 	('algebre-5wneqx5n', '*', true),
-- 	('algebre-6hp8zggm', '*', true),
-- 	('algebre-8ebuzgj4', '*', true),
-- 	('algebre-8hecuwhx', '*', true),
-- 	('algebre-a4daahm8', '*', true),
-- 	('algebre-auwazn7v', '*', true),
-- 	('algebre-bw8t97ns', '*', true),
-- 	('algebre-dd9rkjap', '*', true),
-- 	('algebre-gtkruc9z', '*', true),
-- 	('algebre-h3t6sd9m', '*', true),
-- 	('algebre-k6vxn2sn', '*', true),
-- 	('algebre-krppjatv', '*', true),
-- 	('algebre-mp6edf35', '*', true),
-- 	('algebre-mrtw776c', '*', true),
-- 	('algebre-munwbz9t', '*', true),
-- 	('algebre-ncamrvc8', '*', true),
-- 	('algebre-patzg43c', '*', true),
-- 	('algebre-rwb4wkdh', '*', true),
-- 	('algebre-sbc3uxmt', '*', true),
-- 	('algebre-tb72ap4c', '*', true),
-- 	('algebre-wafe6fg6', '*', true),
-- 	('algebre-wn2yy8vx', '*', true),
-- 	('algebre-x3g99bb6', '*', true),
-- 	('calcul-2dtgsfcp', 'a', true),
-- 	('calcul-2hk6cbfu', 'a', true),
-- 	('calcul-3md2j4x4', 'a', true),
-- 	('calcul-7mpmn8s3', 'a', true),
-- 	('calcul-9s3pvhyw', 'a', true),
-- 	('calcul-bft274su', 'a', true),
-- 	('calcul-mdrban9w', 'a', false),
-- 	('calcul-qc4uxbng', 'a', true),
-- 	('fonctions-5m4hvrqh', 'a', false),
-- 	('fonctions-7arvph38', 'a', false),
-- 	('fonctions-aawtnexm', 'a', false),
-- 	('fonctions-cdjmrrbn', 'a', false),
-- 	('fonctions-qsy9aecf', 'a', false),
-- 	('fonctions-tfjsnp3d', 'a', false),
-- 	('fonctions-vfny77mj', 'a', false),
-- 	('geometrie-vfujj8dm', 'a', false);
-- update public.exercise_versions v
--    set variations = jsonb_set(v.variations, '{0,solution_md}', to_jsonb(r.avant)) #- (case when r.anglais then '{0,translations,en,solution_md}' else '{0,_absent}' end)::text[]
--   from _rb_corrections r join public.exercises e on e.slug = r.slug
--  where v.exercise_id = e.id and v.number = 1;
-- drop table _rb_corrections;
-- update public.exercises set title = null, translations = null where slug = any(array[
-- 	'algebre-47quwm6p', 'algebre-53uxqfck', 'algebre-6hp8zggm',
-- 	'algebre-8ebuzgj4', 'algebre-8hecuwhx', 'algebre-a4daahm8',
-- 	'algebre-auwazn7v', 'algebre-bw8t97ns', 'algebre-dd9rkjap',
-- 	'algebre-gtkruc9z', 'algebre-h3t6sd9m', 'algebre-k6vxn2sn',
-- 	'algebre-krppjatv', 'algebre-mp6edf35', 'algebre-mrtw776c',
-- 	'algebre-munwbz9t', 'algebre-ncamrvc8', 'algebre-patzg43c',
-- 	'algebre-rwb4wkdh', 'algebre-sbc3uxmt', 'algebre-tb72ap4c',
-- 	'algebre-wafe6fg6', 'algebre-wn2yy8vx', 'algebre-x3g99bb6',
-- 	'geometrie-e58m48sh', 'geometrie-zh5qgpeh'
-- ]);
-- create temp table _rb_champs (slug text, categorie text);
-- insert into _rb_champs values
-- 	('algebre-a4daahm8', 'technique'),
-- 	('bac-sgwsgy5r', 'application'),
-- 	('equations-2ebx2uxp', 'application'),
-- 	('fonction-exponentielle-vzfsg8ue', 'application'),
-- 	('fonctions-2hz4w555', 'application'),
-- 	('fonctions-4bx8gr7d', 'application'),
-- 	('fonctions-4demmyu7', 'application'),
-- 	('fonctions-59wvgthf', 'application'),
-- 	('fonctions-6cgcfd8z', 'application'),
-- 	('fonctions-76b52cqf', 'application'),
-- 	('fonctions-7m54n94d', 'application'),
-- 	('fonctions-8bvr3y9c', 'application'),
-- 	('fonctions-8p9jkbcm', 'application'),
-- 	('fonctions-affines-ajtm6h6r', 'technique'),
-- 	('fonctions-affines-wead6aar', 'technique'),
-- 	('fonctions-but4b3h2', 'application'),
-- 	('fonctions-cu6wwhjy', 'application'),
-- 	('fonctions-jqfhrjk5', 'application'),
-- 	('fonctions-kbuu57d8', 'application'),
-- 	('fonctions-s3hxj3tg', 'application'),
-- 	('fonctions-vc2zgpd4', 'application'),
-- 	('geometrie-455y3qdw', 'application'),
-- 	('geometrie-5jg5hvsk', 'application'),
-- 	('geometrie-fy96vsy5', 'application'),
-- 	('geometrie-hehuuubx', 'application'),
-- 	('geometrie-s69z48na', 'application'),
-- 	('geometrie-sap4d8ak', 'application'),
-- 	('suites-22j6ufa5', 'application'),
-- 	('suites-7ugxq7vu', 'application');
-- update public.exercises e set category = c.categorie from _rb_champs c where e.slug = c.slug;
-- drop table _rb_champs;
-- update public.exercises set format = 'classic' where slug = 'calcul-usmurgdr';
-- update public.exercises set title = 'Equations' where slug = 'calcul-f4hwecak';
-- update public.exercises set title = 'Arie d''une figure' where slug = 'fonctions-6r4ujp37';
-- update public.exercises set title = 'Primitive d''une fonction composé (2)' where slug = 'fonctions-aawtnexm';
-- update public.exercises set title = 'Evolution de la population d''une ville' where slug = 'suites-b7c3hfjz';
-- delete from public.resource_tags r using public.exercises e, public.tags t
--  where r.resource_kind = 'exercise' and r.resource_id = e.id and r.tag_id = t.id and t.slug = 'python'
--    and e.slug = any(array[
-- 	'fonction-exponentielle-93x65ada', 'fonctions-trigonometriques-mnnd57gm', 'nombres-jnedqj4z',
-- 	'probabilites-trnxbxuz', 'suites-d7gcpbqh', 'suites-hjhk692s',
-- 	'variables-aleatoires-ahtn9c2s', 'variables-aleatoires-b8ykh8r4', 'variables-aleatoires-qjwvsfvs',
-- 	'variables-aleatoires-spt436dt'
-- ]);
-- ROLLBACK:END

-- ---- 1. Données ------------------------------------------------------------------------------------
create temp table _7d_corrections (slug text primary key, avant text not null, fr text not null, en text);
insert into _7d_corrections (slug, avant, fr, en) values
	('algebre-47quwm6p', '*',
	$txt$1. **Fausse.** Soit ~p~ et ~q~ deux nombres premiers distincts. Si le quotient $\dfrac{p}{q}$ était un entier, ~q~ serait un diviseur de ~p~. Or les seuls diviseurs positifs du nombre premier ~p~ sont ~1~ et ~p~, et ~q~ n'est égal ni à ~1~ (qui n'est pas premier) ni à ~p~. Le quotient n'est donc jamais un entier.
2. **Vraie.** Il suffit d'un exemple : ~2~ et ~5~ sont deux nombres premiers distincts et $\dfrac{2}{5}=0.4$ est un nombre décimal.$txt$,
	$txt$1. **False.** Let ~p~ and ~q~ be two distinct prime numbers. If the quotient $\dfrac{p}{q}$ were an integer, ~q~ would be a divisor of ~p~. But the only positive divisors of the prime number ~p~ are ~1~ and ~p~, and ~q~ is equal neither to ~1~ (which is not prime) nor to ~p~. So the quotient is never an integer.
2. **True.** One example is enough: ~2~ and ~5~ are two distinct prime numbers and $\dfrac{2}{5}=0.4$ is a terminating decimal.$txt$),
	('algebre-53uxqfck', '*',
	$txt$On fait apparaître sous la racine le plus grand carré possible, puis on utilise $\sqrt{ab}=\sqrt{a}\times\sqrt{b}$, pour ~a~ et ~b~ positifs.

1. $\sqrt{8}=\sqrt{4\times2}=2\sqrt{2}$
2. $\sqrt{48}=\sqrt{16\times3}=4\sqrt{3}$
3. $\sqrt{98}=\sqrt{49\times2}=7\sqrt{2}$
4. $\dfrac{-12+\sqrt{36}}{6}=\dfrac{-12+6}{6}=\dfrac{-6}{6}=-1$
5. $\sqrt{27}=\sqrt{9\times3}=3\sqrt{3}$, donc :

   $$\begin{align*}\dfrac{6-\sqrt{27}}{3}&=\dfrac{6-3\sqrt{3}}{3}\\
   &=\dfrac{3(2-\sqrt{3})}{3}\\
   &=2-\sqrt{3}\end{align*}$$
6. $\sqrt{12}=\sqrt{4\times3}=2\sqrt{3}$, donc :

   $$\begin{align*}\dfrac{2+\sqrt{12}}{2}&=\dfrac{2+2\sqrt{3}}{2}\\
   &=\dfrac{2(1+\sqrt{3})}{2}\\
   &=1+\sqrt{3}\end{align*}$$$txt$,
	$txt$Write the number under the root using the largest possible square, then use $\sqrt{ab}=\sqrt{a}\times\sqrt{b}$, for non-negative ~a~ and ~b~.

1. $\sqrt{8}=\sqrt{4\times2}=2\sqrt{2}$
2. $\sqrt{48}=\sqrt{16\times3}=4\sqrt{3}$
3. $\sqrt{98}=\sqrt{49\times2}=7\sqrt{2}$
4. $\dfrac{-12+\sqrt{36}}{6}=\dfrac{-12+6}{6}=\dfrac{-6}{6}=-1$
5. $\sqrt{27}=\sqrt{9\times3}=3\sqrt{3}$, so:

   $$\begin{align*}\dfrac{6-\sqrt{27}}{3}&=\dfrac{6-3\sqrt{3}}{3}\\
   &=\dfrac{3(2-\sqrt{3})}{3}\\
   &=2-\sqrt{3}\end{align*}$$
6. $\sqrt{12}=\sqrt{4\times3}=2\sqrt{3}$, so:

   $$\begin{align*}\dfrac{2+\sqrt{12}}{2}&=\dfrac{2+2\sqrt{3}}{2}\\
   &=\dfrac{2(1+\sqrt{3})}{2}\\
   &=1+\sqrt{3}\end{align*}$$$txt$),
	('algebre-5wneqx5n', '*',
	$txt$1. Entre ~0~ et ~1~, l'unité est partagée en trois parties égales : une graduation représente $\dfrac{1}{3}$. On compte les graduations à partir de ~0~ :

   | Point | Abscisse |
   |:---:|:---:|
   | $K$ | $-1$ |
   | $L$ | $-\dfrac{2}{3}$ |
   | $M$ | $\dfrac{1}{3}$ |
   | $N$ | $\dfrac{3}{2}$ |
   | $O$ | $\dfrac{7}{3}$ |
   | $P$ | $3$ |

   Le point $N$ n'est pas sur une graduation : il est au milieu de celles de $\dfrac{4}{3}$ et de $\dfrac{5}{3}$, donc son abscisse est $\dfrac{1}{2}\left(\dfrac{4}{3}+\dfrac{5}{3}\right)=\dfrac{3}{2}$.
2. On choisit une unité facile à partager, par exemple 20 petits carreaux (on doit pouvoir la partager en quatre et en cinq).

   ```line
   start: -2
   end: 4
   step: 1
   points: A=3, B=-3/2, C=5/4, D=-2/5
   ```

   - $A$ : ~3~ se place sur la graduation ~3~.
   - $B$ : ~-1.5~ est au milieu de ~-2~ et de ~-1~.
   - $C$ : $\dfrac{5}{4}=1+\dfrac{1}{4}$, on partage l'unité entre ~1~ et ~2~ en quatre parties égales et on prend la première graduation après ~1~.
   - $D$ : $\dfrac{-2}{5}=-0.4$, on partage l'unité entre ~-1~ et ~0~ en cinq parties égales et on prend la deuxième graduation à gauche de ~0~.
   - $E$ : $\sqrt{2}$ n'est pas un nombre rationnel, aucune graduation ne le donne : on trace un carré de côté ~1~ ayant pour côté le segment d'extrémités ~0~ et ~1~. D'après le théorème de Pythagore, sa diagonale mesure $\sqrt{1^2+1^2}=\sqrt{2}$. On la reporte au compas à partir de ~0~, vers la droite.

     ```line
     start: 0
     end: 2
     step: 1
     points: E=sqrt(2)
     ```$txt$,
	$txt$1. Between ~0~ and ~1~, the unit is divided into three equal parts: one division represents $\dfrac{1}{3}$. Count the divisions from ~0~:

   | Point | Coordinate |
   |:---:|:---:|
   | $K$ | $-1$ |
   | $L$ | $-\dfrac{2}{3}$ |
   | $M$ | $\dfrac{1}{3}$ |
   | $N$ | $\dfrac{3}{2}$ |
   | $O$ | $\dfrac{7}{3}$ |
   | $P$ | $3$ |

   The point $N$ is not on a division mark: it is halfway between the marks for $\dfrac{4}{3}$ and $\dfrac{5}{3}$, so its coordinate is $\dfrac{1}{2}\left(\dfrac{4}{3}+\dfrac{5}{3}\right)=\dfrac{3}{2}$.
2. Choose a unit that is easy to divide, for example 20 small squares (it must divide into four and into five).

   ```line
   start: -2
   end: 4
   step: 1
   points: A=3, B=-3/2, C=5/4, D=-2/5
   ```

   - $A$: ~3~ is on the mark for ~3~.
   - $B$: ~-1.5~ is halfway between ~-2~ and ~-1~.
   - $C$: $\dfrac{5}{4}=1+\dfrac{1}{4}$, divide the unit between ~1~ and ~2~ into four equal parts and take the first mark after ~1~.
   - $D$: $\dfrac{-2}{5}=-0.4$, divide the unit between ~-1~ and ~0~ into five equal parts and take the second mark to the left of ~0~.
   - $E$: $\sqrt{2}$ is not a rational number, so no division mark gives it: draw a square of side ~1~, one side being the segment from ~0~ to ~1~. By Pythagoras' theorem, its diagonal has length $\sqrt{1^2+1^2}=\sqrt{2}$. Use compasses to mark this length from ~0~, to the right.

     ```line
     start: 0
     end: 2
     step: 1
     points: E=sqrt(2)
     ```$txt$),
	('algebre-6hp8zggm', '*',
	$txt$1. **Fausse.** Contre-exemple : ~2~ et ~5~ sont des entiers naturels, mais $2-5=-3$ n'en est pas un.
2. **Fausse.** Contre-exemple : ~1~ et ~3~ sont des nombres décimaux, mais $\dfrac{1}{3}$ n'en est pas un.
3. **Fausse.** Contre-exemple : $\sqrt{2}$ et ~1~ sont des nombres réels, mais $\dfrac{\sqrt{2}}{1}=\sqrt{2}$ n'est pas rationnel.
4. **Vraie.** Un nombre rationnel s'écrit $\dfrac{a}{b}$, avec ~a~ et ~b~ entiers relatifs et $b\neq0$. Si ~n~ est un entier relatif, $\dfrac{a}{b}\times n=\dfrac{an}{b}$ : c'est le quotient de deux entiers relatifs, donc un nombre rationnel.$txt$,
	$txt$1. **False.** Counter-example: ~2~ and ~5~ are natural numbers, but $2-5=-3$ is not.
2. **False.** Counter-example: ~1~ and ~3~ are terminating decimals, but $\dfrac{1}{3}$ is not.
3. **False.** Counter-example: $\sqrt{2}$ and ~1~ are real numbers, but $\dfrac{\sqrt{2}}{1}=\sqrt{2}$ is not rational.
4. **True.** A rational number can be written $\dfrac{a}{b}$, where ~a~ and ~b~ are integers and $b\neq0$. If ~n~ is an integer, $\dfrac{a}{b}\times n=\dfrac{an}{b}$: this is the quotient of two integers, so it is a rational number.$txt$),
	('algebre-8ebuzgj4', '*',
	$txt$1. L'abscisse est comprise entre ~1~ et ~4~, l'ordonnée entre ~5~ et ~6~ : l'ensemble est l'intérieur d'un rectangle. Les côtés horizontaux sont compris (~5<=y<=6~), sans leurs extrémités ; les côtés verticaux, en tirets, sont exclus (~1<x<4~).

   ```figure
   fenetre: -1 ; 6 ; -1 ; 7
   axes: oui
   grille: 1
   description: Rectangle colorié, d'abscisses entre 1 et 4 et d'ordonnées entre 5 et 6, côtés verticaux en tirets.
   ---
   A = point(1, 5, visible=faux)
   B = point(4, 5, visible=faux)
   C = point(4, 6, visible=faux)
   D = point(1, 6, visible=faux)
   polygone(A, B, C, D, remplissage="bleu", couleur="bleu", trait="tirets", opacite_fond=0.2)
   segment(A, B, couleur="bleu")
   segment(D, C, couleur="bleu")
   ```
2. On résout d'abord les deux encadrements.

   $$\begin{align*}1\leqslant 2x+1\leqslant 4 &\iff 0\leqslant 2x\leqslant 3\\
   &\iff 0\leqslant x\leqslant \dfrac{3}{2}\end{align*}$$

   Pour ~y~, on divise par ~-5~, qui est négatif : les inégalités changent de sens.

   $$\begin{align*}5<2-5y<6 &\iff 3<-5y<4\\
   &\iff -\dfrac{4}{5}<y<-\dfrac{3}{5}\end{align*}$$

   L'ensemble est encore l'intérieur d'un rectangle. Cette fois, les côtés verticaux sont compris, sans leurs extrémités, et les côtés horizontaux, en tirets, sont exclus.

   ```figure
   fenetre: -0.6 ; 2 ; -1.2 ; 0.6
   axes: oui
   grille: 0.2
   graduations: 1
   description: Rectangle d'abscisses entre 0 et 1,5 et d'ordonnées entre -0,8 et -0,6, côtés horizontaux en tirets.
   ---
   A = point(0, -0.8, visible=faux)
   B = point(1.5, -0.8, visible=faux)
   C = point(1.5, -0.6, visible=faux)
   D = point(0, -0.6, visible=faux)
   polygone(A, B, C, D, remplissage="bleu", couleur="bleu", trait="tirets", opacite_fond=0.2)
   segment(A, D, couleur="bleu")
   segment(B, C, couleur="bleu")
   ```$txt$,
	$txt$1. The ~x~-coordinate lies between ~1~ and ~4~, the ~y~-coordinate between ~5~ and ~6~: the set is the inside of a rectangle. The horizontal sides are included (~5<=y<=6~), without their endpoints; the vertical sides, dashed, are excluded (~1<x<4~).

   ```figure
   fenetre: -1 ; 6 ; -1 ; 7
   axes: oui
   grille: 1
   description: Rectangle with x between 1 and 4 and y between 5 and 6, vertical sides dashed.
   ---
   A = point(1, 5, visible=faux)
   B = point(4, 5, visible=faux)
   C = point(4, 6, visible=faux)
   D = point(1, 6, visible=faux)
   polygone(A, B, C, D, remplissage="bleu", couleur="bleu", trait="tirets", opacite_fond=0.2)
   segment(A, B, couleur="bleu")
   segment(D, C, couleur="bleu")
   ```
2. First solve the two double inequalities.

   $$\begin{align*}1\leqslant 2x+1\leqslant 4 &\iff 0\leqslant 2x\leqslant 3\\
   &\iff 0\leqslant x\leqslant \dfrac{3}{2}\end{align*}$$

   For ~y~, divide by ~-5~, which is negative: the inequalities are reversed.

   $$\begin{align*}5<2-5y<6 &\iff 3<-5y<4\\
   &\iff -\dfrac{4}{5}<y<-\dfrac{3}{5}\end{align*}$$

   The set is again the inside of a rectangle. This time, the vertical sides are included, without their endpoints, and the horizontal sides, dashed, are excluded.

   ```figure
   fenetre: -0.6 ; 2 ; -1.2 ; 0.6
   axes: oui
   grille: 0.2
   graduations: 1
   description: Rectangle with x between 0 and 1.5 and y between -0.8 and -0.6, horizontal sides dashed.
   ---
   A = point(0, -0.8, visible=faux)
   B = point(1.5, -0.8, visible=faux)
   C = point(1.5, -0.6, visible=faux)
   D = point(0, -0.6, visible=faux)
   polygone(A, B, C, D, remplissage="bleu", couleur="bleu", trait="tirets", opacite_fond=0.2)
   segment(A, D, couleur="bleu")
   segment(B, C, couleur="bleu")
   ```$txt$),
	('algebre-8hecuwhx', '*',
	$txt$Un crochet tourné vers l'intérieur de l'intervalle comprend la borne ; tourné vers l'extérieur, il l'exclut.

1. $2\in\left]1~;~3\right[$ car ~1<2<3~.
2. $0\in\left[-1~;~2\right[$ car ~-1<=0<2~.
3. $\dfrac{1}{3}\in\left[0~;~3\right]$ car $0\leqslant\dfrac{1}{3}\leqslant3$.
4. $2\notin\left]-2~;~2\right[$ : la borne ~2~ est exclue.
5. $\sqrt{2}\notin\left[-3~;~1\right]$ car $\sqrt{2}\approx1.41$ est supérieur à ~1~.
6. $0\notin\left]0~;~+\infty\right[$ : la borne ~0~ est exclue.
7. $-100\in\left]-\infty~;~1\right[$ car ~-100<1~.
8. $\dfrac{1}{10}\in\left[0.01~;~0.2\right[$ car $\dfrac{1}{10}=0.1$ et $0.01\leqslant0.1<0.2$.$txt$,
	$txt$A bracket turned towards the inside of the interval includes the endpoint; turned outwards, it excludes it.

1. $2\in\left]1~;~3\right[$ because ~1<2<3~.
2. $0\in\left[-1~;~2\right[$ because ~-1<=0<2~.
3. $\dfrac{1}{3}\in\left[0~;~3\right]$ because $0\leqslant\dfrac{1}{3}\leqslant3$.
4. $2\notin\left]-2~;~2\right[$: the endpoint ~2~ is excluded.
5. $\sqrt{2}\notin\left[-3~;~1\right]$ because $\sqrt{2}\approx1.41$ is greater than ~1~.
6. $0\notin\left]0~;~+\infty\right[$: the endpoint ~0~ is excluded.
7. $-100\in\left]-\infty~;~1\right[$ because ~-100<1~.
8. $\dfrac{1}{10}\in\left[0.01~;~0.2\right[$ because $\dfrac{1}{10}=0.1$ and $0.01\leqslant0.1<0.2$.$txt$),
	('algebre-a4daahm8', '*',
	$txt$On raisonne par l'absurde, en admettant que $\pi$ est irrationnel.

Notons $P$ le périmètre du cercle et $d$ son diamètre : $P=\pi d$, avec $d\neq0$. On sait que $P$ est rationnel.

Supposons que $d$ soit rationnel. Alors $\pi=\dfrac{P}{d}$ est le quotient de deux nombres rationnels, donc un nombre rationnel. C'est impossible, car $\pi$ est irrationnel.

**Le diamètre $d$ est donc irrationnel.**$txt$,
	$txt$We argue by contradiction, accepting that $\pi$ is irrational.

Let $P$ be the circumference of the circle and $d$ its diameter: $P=\pi d$, with $d\neq0$. We know that $P$ is rational.

Suppose that $d$ is rational. Then $\pi=\dfrac{P}{d}$ is the quotient of two rational numbers, so it is a rational number. This is impossible, because $\pi$ is irrational.

**So the diameter $d$ is irrational.**$txt$),
	('algebre-auwazn7v', '*',
	$txt$Une fraction irréductible est un nombre décimal lorsque son dénominateur n'a pas d'autres facteurs premiers que ~2~ et ~5~.

1. ~-5~ est un entier : **c'est un nombre décimal.**
2. $\dfrac{5}{7}$ est irréductible et son dénominateur est ~7~ : **ce n'est pas un nombre décimal.**
3. $\dfrac{3}{40}=\dfrac{3}{2^3\times5}=\dfrac{75}{1000}=0.075$ : **c'est un nombre décimal.**
4. $\dfrac{40}{3}$ est irréductible et son dénominateur est ~3~ : **ce n'est pas un nombre décimal.**$txt$,
	$txt$A fraction in its lowest terms is a terminating decimal when its denominator has no prime factors other than ~2~ and ~5~.

1. ~-5~ is an integer: **it is a terminating decimal.**
2. $\dfrac{5}{7}$ is in its lowest terms and its denominator is ~7~: **it is not a terminating decimal.**
3. $\dfrac{3}{40}=\dfrac{3}{2^3\times5}=\dfrac{75}{1000}=0.075$: **it is a terminating decimal.**
4. $\dfrac{40}{3}$ is in its lowest terms and its denominator is ~3~: **it is not a terminating decimal.**$txt$),
	('algebre-bw8t97ns', '*',
	$txt$1. $\begin{aligned}5x-8>0&\iff 5x>8\\&\iff x>\dfrac{8}{5}\end{aligned}$

   ```variation
   variable: x
   domain: -inf, \frac{8}{5}, +inf

   sign: 5x-8
     -inf,\frac{8}{5}: -
     \frac{8}{5}: z
     \frac{8}{5},+inf: +
   ```
2. On divise par ~-3~, négatif : l'inégalité change de sens.

   $$\begin{align*}6-3x>0 &\iff -3x>-6\\
   &\iff x<2\end{align*}$$

   ```variation
   variable: x
   domain: -inf, 2, +inf

   sign: 6-3x
     -inf,2: +
     2: z
     2,+inf: -
   ```
3. On étudie le signe de chaque facteur : $2x-3>0\iff x>\dfrac{3}{2}$ et $7-5x>0\iff x<\dfrac{7}{5}$. De plus, $\dfrac{7}{5}=1.4$ est inférieur à $\dfrac{3}{2}=1.5$. La dernière ligne s'obtient par la règle des signes.

   ```variation
   variable: x
   domain: -inf, \frac{7}{5}, \frac{3}{2}, +inf

   sign: 2x-3
     -inf,\frac{7}{5}: -
     \frac{7}{5},\frac{3}{2}: -
     \frac{3}{2}: z
     \frac{3}{2},+inf: +

   sign: 7-5x
     -inf,\frac{7}{5}: +
     \frac{7}{5}: z
     \frac{7}{5},\frac{3}{2}: -
     \frac{3}{2},+inf: -

   sign: (2x-3)(7-5x)
     -inf,\frac{7}{5}: -
     \frac{7}{5}: z
     \frac{7}{5},\frac{3}{2}: +
     \frac{3}{2}: z
     \frac{3}{2},+inf: -
   ```
4. Pour tout réel ~x~, ~x^2~ est positif ou nul, et on le multiplie par $-\dfrac{1}{2}$, négatif : l'expression est donc négative, et nulle seulement en ~0~.

   ```variation
   variable: x
   domain: -inf, 0, +inf

   sign: -\frac{1}{2}x^2
     -inf,0: -
     0: z
     0,+inf: -
   ```$txt$,
	$txt$1. $\begin{aligned}5x-8>0&\iff 5x>8\\&\iff x>\dfrac{8}{5}\end{aligned}$

   ```variation
   variable: x
   domain: -inf, \frac{8}{5}, +inf

   sign: 5x-8
     -inf,\frac{8}{5}: -
     \frac{8}{5}: z
     \frac{8}{5},+inf: +
   ```
2. Divide by ~-3~, which is negative: the inequality is reversed.

   $$\begin{align*}6-3x>0 &\iff -3x>-6\\
   &\iff x<2\end{align*}$$

   ```variation
   variable: x
   domain: -inf, 2, +inf

   sign: 6-3x
     -inf,2: +
     2: z
     2,+inf: -
   ```
3. Study the sign of each factor: $2x-3>0\iff x>\dfrac{3}{2}$ and $7-5x>0\iff x<\dfrac{7}{5}$. Moreover, $\dfrac{7}{5}=1.4$ is less than $\dfrac{3}{2}=1.5$. The last row follows from the rule of signs.

   ```variation
   variable: x
   domain: -inf, \frac{7}{5}, \frac{3}{2}, +inf

   sign: 2x-3
     -inf,\frac{7}{5}: -
     \frac{7}{5},\frac{3}{2}: -
     \frac{3}{2}: z
     \frac{3}{2},+inf: +

   sign: 7-5x
     -inf,\frac{7}{5}: +
     \frac{7}{5}: z
     \frac{7}{5},\frac{3}{2}: -
     \frac{3}{2},+inf: -

   sign: (2x-3)(7-5x)
     -inf,\frac{7}{5}: -
     \frac{7}{5}: z
     \frac{7}{5},\frac{3}{2}: +
     \frac{3}{2}: z
     \frac{3}{2},+inf: -
   ```
4. For every real number ~x~, ~x^2~ is positive or zero, and it is multiplied by $-\dfrac{1}{2}$, which is negative: so the expression is negative, and zero only at ~0~.

   ```variation
   variable: x
   domain: -inf, 0, +inf

   sign: -\frac{1}{2}x^2
     -inf,0: -
     0: z
     0,+inf: -
   ```$txt$),
	('algebre-dd9rkjap', '*',
	$txt$| Inégalité | Intervalle |
|:---:|:---:|
| ~0<x<=5~ | $x\in\left]0~;~5\right]$ |
| ~-3<x<7~ | $x\in\left]-3~;~7\right[$ |
| ~x<=4~ | $x\in\left]-\infty~;~4\right]$ |
| ~3<=x~ | $x\in\left[3~;~+\infty\right[$ |
| ~-1<x<=1~ | $x\in\left]-1~;~1\right]$ |
| ~x>=2~ | $x\in\left[2~;~+\infty\right[$ |

Les représentations graphiques des quatre premières lignes sont :

1. $x\in\left]0~;~5\right]$

   ```line
   start: -1
   end: 6
   step: 1
   segments: ]0, 5]
   ```
2. $x\in\left]-3~;~7\right[$

   ```line
   start: -4
   end: 8
   step: 1
   segments: ]-3, 7[
   ```
3. $x\in\left]-\infty~;~4\right]$

   ```line
   start: -1
   end: 6
   step: 1
   segments: ]-inf, 4]
   ```
4. $x\in\left[3~;~+\infty\right[$

   ```line
   start: -1
   end: 6
   step: 1
   segments: [3, +inf[
   ```

Pour les deux dernières lignes, on lit le sens des crochets sur le dessin : ~-1~ est exclu, ~1~ et ~2~ sont compris.$txt$,
	$txt$| Inequality | Interval |
|:---:|:---:|
| ~0<x<=5~ | $x\in\left]0~;~5\right]$ |
| ~-3<x<7~ | $x\in\left]-3~;~7\right[$ |
| ~x<=4~ | $x\in\left]-\infty~;~4\right]$ |
| ~3<=x~ | $x\in\left[3~;~+\infty\right[$ |
| ~-1<x<=1~ | $x\in\left]-1~;~1\right]$ |
| ~x>=2~ | $x\in\left[2~;~+\infty\right[$ |

The graphs for the first four rows are:

1. $x\in\left]0~;~5\right]$

   ```line
   start: -1
   end: 6
   step: 1
   segments: ]0, 5]
   ```
2. $x\in\left]-3~;~7\right[$

   ```line
   start: -4
   end: 8
   step: 1
   segments: ]-3, 7[
   ```
3. $x\in\left]-\infty~;~4\right]$

   ```line
   start: -1
   end: 6
   step: 1
   segments: ]-inf, 4]
   ```
4. $x\in\left[3~;~+\infty\right[$

   ```line
   start: -1
   end: 6
   step: 1
   segments: [3, +inf[
   ```

For the last two rows, read the direction of the brackets on the drawing: ~-1~ is excluded, ~1~ and ~2~ are included.$txt$),
	('algebre-gtkruc9z', '*',
	$txt$Plusieurs réponses sont possibles pour les trois premières questions.

1. $x=-1$ convient : c'est un nombre rationnel, mais pas un entier naturel.
2. $x=\dfrac{1}{2}$ convient : c'est un nombre rationnel, mais pas un entier relatif.
3. $x=\sqrt{2}$ convient : c'est un nombre réel, mais pas un nombre rationnel.
4. **C'est impossible** : tout nombre rationnel est un nombre réel ($\mathbb{Q}\subset\mathbb{R}$).$txt$,
	$txt$Several answers are possible for the first three questions.

1. $x=-1$ works: it is a rational number, but not a natural number.
2. $x=\dfrac{1}{2}$ works: it is a rational number, but not an integer.
3. $x=\sqrt{2}$ works: it is a real number, but not a rational number.
4. **This is impossible**: every rational number is a real number ($\mathbb{Q}\subset\mathbb{R}$).$txt$),
	('algebre-h3t6sd9m', '*',
	$txt$La fonction carré est décroissante sur $\left]-\infty~;~0\right]$ et croissante sur $\left[0~;~+\infty\right[$.

1. Sur $\left[-8~;~-3\right[$, les nombres sont négatifs et la fonction carré est décroissante : l'ordre est inversé.

   $$-8\leqslant x<-3 \text{ donc } 64\geqslant x^2>9.$$

   Ainsi, $9<x^2\leqslant64$.
2. Sur $\left]2~;~7\right]$, les nombres sont positifs et la fonction carré est croissante : l'ordre est conservé.

   $$2<x\leqslant7 \text{ donc } 4<x^2\leqslant49.$$
3. L'intervalle $\left[-4~;~2\right[$ contient ~0~, on le partage en deux :
   - si ~-4<=x<=0~, alors $0\leqslant x^2\leqslant16$ ;
   - si ~0<=x<2~, alors $0\leqslant x^2<4$.

   Dans tous les cas, $0\leqslant x^2\leqslant16$.$txt$,
	$txt$The square function is decreasing on $\left]-\infty~;~0\right]$ and increasing on $\left[0~;~+\infty\right[$.

1. On $\left[-8~;~-3\right[$, the numbers are negative and the square function is decreasing: the order is reversed.

   $$-8\leqslant x<-3 \text{ so } 64\geqslant x^2>9.$$

   That is, $9<x^2\leqslant64$.
2. On $\left]2~;~7\right]$, the numbers are positive and the square function is increasing: the order is kept.

   $$2<x\leqslant7 \text{ so } 4<x^2\leqslant49.$$
3. The interval $\left[-4~;~2\right[$ contains ~0~, so split it in two:
   - if ~-4<=x<=0~, then $0\leqslant x^2\leqslant16$;
   - if ~0<=x<2~, then $0\leqslant x^2<4$.

   In every case, $0\leqslant x^2\leqslant16$.$txt$),
	('algebre-k6vxn2sn', '*',
	$txt$1. On distribue ~-3~ :

   $$\begin{align*}A&=x-3(x-7)\\
   &=x-3x+21\\
   &=-2x+21\end{align*}$$
2. On utilise $(a-b)^2=a^2-2ab+b^2$ :

   $$\begin{align*}B&=(3x-2)^2\\
   &=(3x)^2-2\times3x\times2+2^2\\
   &=9x^2-12x+4\end{align*}$$
3. On utilise $(a-b)(a+b)=a^2-b^2$ :

   $$\begin{align*}C&=(2x-5)(2x+5)\\
   &=(2x)^2-5^2\\
   &=4x^2-25\end{align*}$$$txt$,
	$txt$1. Multiply out by ~-3~:

   $$\begin{align*}A&=x-3(x-7)\\
   &=x-3x+21\\
   &=-2x+21\end{align*}$$
2. Use $(a-b)^2=a^2-2ab+b^2$:

   $$\begin{align*}B&=(3x-2)^2\\
   &=(3x)^2-2\times3x\times2+2^2\\
   &=9x^2-12x+4\end{align*}$$
3. Use $(a-b)(a+b)=a^2-b^2$:

   $$\begin{align*}C&=(2x-5)(2x+5)\\
   &=(2x)^2-5^2\\
   &=4x^2-25\end{align*}$$$txt$),
	('algebre-krppjatv', '*',
	$txt$1. ~25~ est positif et ~sqrt(25)=5~, donc :

   $$x^2=25\iff x=-5 \text{ ou } x=5.$$

   L'ensemble des solutions est $S=\{-5~;~5\}$.
2. On isole ~x^2~ :

   $$\begin{align*}3x^2+7=4 &\iff 3x^2=-3\\
   &\iff x^2=-1.\end{align*}$$

   Le carré d'un nombre réel n'est jamais négatif : l'équation n'a pas de solution, $S=\varnothing$.
3. Les nombres dont le carré vaut ~5~ sont $-\sqrt{5}$ et $\sqrt{5}$. La fonction carré est décroissante sur $\left]-\infty~;~0\right]$ et croissante sur $\left[0~;~+\infty\right[$, donc ~x^2~ dépasse ~5~ à l'extérieur de ces deux nombres :

   $$x^2>5\iff x<-\sqrt{5} \text{ ou } x>\sqrt{5}.$$

   $S=\left]-\infty~;~-\sqrt{5}\right[\cup\left]\sqrt{5}~;~+\infty\right[$.
4. On isole ~x^2~, en changeant le sens de l'inégalité quand on divise par ~-5~, qui est négatif :

   $$\begin{align*}6-5x^2\geqslant 1 &\iff -5x^2\geqslant -5\\
   &\iff x^2\leqslant 1\\
   &\iff -1\leqslant x\leqslant 1.\end{align*}$$

   $S=\left[-1~;~1\right]$.$txt$,
	$txt$1. ~25~ is positive and ~sqrt(25)=5~, so:

   $$x^2=25\iff x=-5 \text{ or } x=5.$$

   The solution set is $S=\{-5~;~5\}$.
2. Isolate ~x^2~:

   $$\begin{align*}3x^2+7=4 &\iff 3x^2=-3\\
   &\iff x^2=-1.\end{align*}$$

   The square of a real number is never negative: the equation has no solution, $S=\varnothing$.
3. The numbers whose square is ~5~ are $-\sqrt{5}$ and $\sqrt{5}$. The square function is decreasing on $\left]-\infty~;~0\right]$ and increasing on $\left[0~;~+\infty\right[$, so ~x^2~ is greater than ~5~ outside these two numbers:

   $$x^2>5\iff x<-\sqrt{5} \text{ or } x>\sqrt{5}.$$

   $S=\left]-\infty~;~-\sqrt{5}\right[\cup\left]\sqrt{5}~;~+\infty\right[$.
4. Isolate ~x^2~, reversing the inequality when dividing by ~-5~, which is negative:

   $$\begin{align*}6-5x^2\geqslant 1 &\iff -5x^2\geqslant -5\\
   &\iff x^2\leqslant 1\\
   &\iff -1\leqslant x\leqslant 1.\end{align*}$$

   $S=\left[-1~;~1\right]$.$txt$),
	('algebre-mp6edf35', '*',
	$txt$On utilise partout l'identité $a^2-b^2=(a-b)(a+b)$.

1. $A=x^2-6^2=(x-6)(x+6)$
2. $B=(3x)^2-5^2=(3x-5)(3x+5)$
3. $C=1^2-(2y)^2=(1-2y)(1+2y)$
4. $\begin{aligned}D&=(-2x+1)^2-2^2\\&=(-2x+1-2)(-2x+1+2)\\&=(-2x-1)(-2x+3)\end{aligned}$
5. $\begin{aligned}E&=5^2-(2x+5)^2\\&=\left(5-(2x+5)\right)\left(5+(2x+5)\right)\\&=-2x(2x+10)\\&=-4x(x+5)\end{aligned}$
6. $\begin{aligned}F&=\left(\sqrt{7}\right)^2-(x+1)^2\\&=\left(\sqrt{7}-(x+1)\right)\\&\quad\times\left(\sqrt{7}+(x+1)\right)\\&=\left(\sqrt{7}-x-1\right)\left(\sqrt{7}+x+1\right)\end{aligned}$
7. $\begin{aligned}G&=\left((2x-3)-(x+1)\right)\\&\quad\times\left((2x-3)+(x+1)\right)\\&=(x-4)(3x-2)\end{aligned}$
8. $\begin{aligned}H&=\left((3x+1)-(x-7)\right)\\&\quad\times\left((3x+1)+(x-7)\right)\\&=(2x+8)(4x-6)\\&=4(x+4)(2x-3)\end{aligned}$$txt$,
	$txt$Use the identity $a^2-b^2=(a-b)(a+b)$ throughout.

1. $A=x^2-6^2=(x-6)(x+6)$
2. $B=(3x)^2-5^2=(3x-5)(3x+5)$
3. $C=1^2-(2y)^2=(1-2y)(1+2y)$
4. $\begin{aligned}D&=(-2x+1)^2-2^2\\&=(-2x+1-2)(-2x+1+2)\\&=(-2x-1)(-2x+3)\end{aligned}$
5. $\begin{aligned}E&=5^2-(2x+5)^2\\&=\left(5-(2x+5)\right)\left(5+(2x+5)\right)\\&=-2x(2x+10)\\&=-4x(x+5)\end{aligned}$
6. $\begin{aligned}F&=\left(\sqrt{7}\right)^2-(x+1)^2\\&=\left(\sqrt{7}-(x+1)\right)\\&\quad\times\left(\sqrt{7}+(x+1)\right)\\&=\left(\sqrt{7}-x-1\right)\left(\sqrt{7}+x+1\right)\end{aligned}$
7. $\begin{aligned}G&=\left((2x-3)-(x+1)\right)\\&\quad\times\left((2x-3)+(x+1)\right)\\&=(x-4)(3x-2)\end{aligned}$
8. $\begin{aligned}H&=\left((3x+1)-(x-7)\right)\\&\quad\times\left((3x+1)+(x-7)\right)\\&=(2x+8)(4x-6)\\&=4(x+4)(2x-3)\end{aligned}$$txt$),
	('algebre-mrtw776c', '*',
	$txt$On simplifie d'abord chaque nombre.

1. $\dfrac{1}{2}+\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{3}{6}+\dfrac{2}{6}+\dfrac{1}{6}=\dfrac{6}{6}=1$ : le plus petit ensemble est $\mathbb{N}$.
2. $\sqrt{16}-\sqrt{25}=4-5=-1$ : c'est un entier négatif, le plus petit ensemble est $\mathbb{Z}$.
3. $\dfrac{91}{7}=\dfrac{7\times13}{7}=13$ : le plus petit ensemble est $\mathbb{N}$.
4. $\dfrac{34}{2}-\sqrt{289}=17-17=0$ : le plus petit ensemble est $\mathbb{N}$.$txt$,
	$txt$First simplify each number.

1. $\dfrac{1}{2}+\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{3}{6}+\dfrac{2}{6}+\dfrac{1}{6}=\dfrac{6}{6}=1$: the smallest set is $\mathbb{N}$.
2. $\sqrt{16}-\sqrt{25}=4-5=-1$: this is a negative integer, the smallest set is $\mathbb{Z}$.
3. $\dfrac{91}{7}=\dfrac{7\times13}{7}=13$: the smallest set is $\mathbb{N}$.
4. $\dfrac{34}{2}-\sqrt{289}=17-17=0$: the smallest set is $\mathbb{N}$.$txt$),
	('algebre-munwbz9t', '*',
	$txt$1. Le plus grand côté mesure ~5~. On a $3^2+4^2=9+16=25$ et $5^2=25$, donc $3^2+4^2=5^2$ : d'après la réciproque du théorème de Pythagore, le triangle est rectangle et son hypoténuse mesure ~5~, un nombre entier. Les côtés de l'angle droit, ~3~ et ~4~, sont des entiers consécutifs. **Ce triangle est donc rectangle presque isocèle.**
2. Notons ~n~ et ~n+1~ les côtés de l'angle droit, avec ~n~ entier supérieur ou égal à ~1~. D'après le théorème de Pythagore, l'hypoténuse ~c~ vérifie $c^2=n^2+(n+1)^2$. Le triangle convient si ce nombre est le carré d'un entier.

   L'algorithme essaie toutes les valeurs de ~n~ de ~1~ à ~1000~. Pour chacune, il augmente ~c~ de ~1~ en ~1~ tant que ~c^2~ est trop petit, puis regarde si ~c^2~ est égal au nombre cherché.

   ```python
   c = 1
   for n in range(1, 1001):
       s = n**2 + (n + 1)**2
       while c**2 < s:
           c = c + 1
       if c**2 == s:
           print(n, n + 1, c)
   ```

   Il n'est pas utile de remettre ~c~ à ~1~ pour chaque ~n~ : quand ~n~ augmente, l'hypoténuse augmente aussi.

   Le programme affiche quatre triangles :

   | Côtés de l'angle droit | Hypoténuse |
   |:---:|:---:|
   | ~3~ et ~4~ | ~5~ |
   | ~20~ et ~21~ | ~29~ |
   | ~119~ et ~120~ | ~169~ |
   | ~696~ et ~697~ | ~985~ |

   On vérifie le deuxième : $20^2+21^2=400+441=841=29^2$.$txt$,
	$txt$1. The longest side is ~5~. We have $3^2+4^2=9+16=25$ and $5^2=25$, so $3^2+4^2=5^2$: by the converse of Pythagoras' theorem, the triangle is right-angled and its hypotenuse is ~5~, a whole number. The sides about the right angle, ~3~ and ~4~, are consecutive whole numbers. **So this triangle is an almost isosceles right-angled triangle.**
2. Let ~n~ and ~n+1~ be the sides about the right angle, where ~n~ is a whole number greater than or equal to ~1~. By Pythagoras' theorem, the hypotenuse ~c~ satisfies $c^2=n^2+(n+1)^2$. The triangle is suitable if this number is the square of a whole number.

   The algorithm tries every value of ~n~ from ~1~ to ~1000~. For each one, it increases ~c~ by ~1~ as long as ~c^2~ is too small, then checks whether ~c^2~ is equal to the required number.

   ```python
   c = 1
   for n in range(1, 1001):
       s = n**2 + (n + 1)**2
       while c**2 < s:
           c = c + 1
       if c**2 == s:
           print(n, n + 1, c)
   ```

   There is no need to reset ~c~ to ~1~ for each ~n~: when ~n~ increases, so does the hypotenuse.

   The program prints four triangles:

   | Sides about the right angle | Hypotenuse |
   |:---:|:---:|
   | ~3~ and ~4~ | ~5~ |
   | ~20~ and ~21~ | ~29~ |
   | ~119~ and ~120~ | ~169~ |
   | ~696~ and ~697~ | ~985~ |

   Check the second one: $20^2+21^2=400+441=841=29^2$.$txt$),
	('algebre-ncamrvc8', '*',
	$txt$1. **Vraie.** Pour ~x=-3~ : $(-3)^2+(-3)-6=9-3-6=0$.
2. **Vraie.** Pour ~x=2~ : $3x^2=3\times4=12$ et $7x-2=14-2=12$.
3. **Vraie.** Pour tout réel ~x~ : $x-x(4-x)=x-4x+x^2$, soit $x^2-3x$.
4. **Fausse.** L'opposé change le signe de chaque terme : $-(3x^2-6x+5)=-3x^2+6x-5$, et non $-3x^2+6x+5$.
5. **Vraie.** Pour tout réel ~x~, $(x-7)^2\geqslant0$, donc $(x-7)^2+51.3\geqslant51.3>0$.$txt$,
	$txt$1. **True.** For ~x=-3~: $(-3)^2+(-3)-6=9-3-6=0$.
2. **True.** For ~x=2~: $3x^2=3\times4=12$ and $7x-2=14-2=12$.
3. **True.** For every real number ~x~: $x-x(4-x)=x-4x+x^2$, that is $x^2-3x$.
4. **False.** The opposite changes the sign of every term: $-(3x^2-6x+5)=-3x^2+6x-5$, not $-3x^2+6x+5$.
5. **True.** For every real number ~x~, $(x-7)^2\geqslant0$, so $(x-7)^2+51.3\geqslant51.3>0$.$txt$),
	('algebre-patzg43c', '*',
	$txt$Par exemple, $\sqrt{2}$ et $\sqrt{3}$ : ce sont deux nombres irrationnels différents, et

$$\sqrt{2}\times\sqrt{3}=\sqrt{6}.$$

Or ~6~ n'est pas le carré d'un entier, donc $\sqrt{6}$ est irrationnel. D'autres réponses sont possibles.$txt$,
	$txt$For example, $\sqrt{2}$ and $\sqrt{3}$: these are two different irrational numbers, and

$$\sqrt{2}\times\sqrt{3}=\sqrt{6}.$$

But ~6~ is not the square of a whole number, so $\sqrt{6}$ is irrational. Other answers are possible.$txt$),
	('algebre-rwb4wkdh', '*',
	$txt$1. On se ramène à un carré égal à un nombre, ou à un produit nul.
   1. $x^2=8$ équivaut à $x=-\sqrt{8}$ ou $x=\sqrt{8}$, et $\sqrt{8}=2\sqrt{2}$ : $S=\left\{-2\sqrt{2}~;~2\sqrt{2}\right\}$.
   2. Un carré n'est jamais négatif : $S=\varnothing$.
   3. $(x-1)^2=9$ équivaut à $x-1=-3$ ou $x-1=3$ : $S=\{-2~;~4\}$.
   4. Un produit est nul lorsque l'un de ses facteurs est nul : ~x-1=0~ ou ~-3x+2=0~. $S=\left\{\dfrac{2}{3}~;~1\right\}$.
   5. $x^2+2x+1=(x+1)^2$, nul seulement si ~x+1=0~ : $S=\{-1\}$.
   6. $(2x+3)^2=-1$ : un carré n'est jamais négatif, $S=\varnothing$.
   7. $(2x+3)^2=4$ équivaut à $2x+3=-2$ ou $2x+3=2$ : $S=\left\{-\dfrac{5}{2}~;~-\dfrac{1}{2}\right\}$.
   8. $(x-1)^2=3$ équivaut à $x-1=-\sqrt{3}$ ou $x-1=\sqrt{3}$ : $S=\left\{1-\sqrt{3}~;~1+\sqrt{3}\right\}$.
   9. ~x=0~ ou ~-7x+11=0~ : $S=\left\{0~;~\dfrac{11}{7}\right\}$.
2. Dans ces exemples, on trouve zéro, une ou deux solutions. On conjecture qu'**une équation du second degré a au plus deux solutions**.
3. L'équation $(x+1)(x-5)=0$ a pour solutions ~-1~ et ~5~. On en obtient d'autres en multipliant par un nombre non nul :
   - $(x+1)(x-5)=0$, soit $x^2-4x-5=0$ ;
   - $2(x+1)(x-5)=0$, soit $2x^2-8x-10=0$ ;
   - $-(x+1)(x-5)=0$, soit $-x^2+4x+5=0$.$txt$,
	$txt$1. Rewrite each equation as a square equal to a number, or as a product equal to zero.
   1. $x^2=8$ is equivalent to $x=-\sqrt{8}$ or $x=\sqrt{8}$, and $\sqrt{8}=2\sqrt{2}$: $S=\left\{-2\sqrt{2}~;~2\sqrt{2}\right\}$.
   2. A square is never negative: $S=\varnothing$.
   3. $(x-1)^2=9$ is equivalent to $x-1=-3$ or $x-1=3$: $S=\{-2~;~4\}$.
   4. A product is zero when one of its factors is zero: ~x-1=0~ or ~-3x+2=0~. $S=\left\{\dfrac{2}{3}~;~1\right\}$.
   5. $x^2+2x+1=(x+1)^2$, which is zero only if ~x+1=0~: $S=\{-1\}$.
   6. $(2x+3)^2=-1$: a square is never negative, $S=\varnothing$.
   7. $(2x+3)^2=4$ is equivalent to $2x+3=-2$ or $2x+3=2$: $S=\left\{-\dfrac{5}{2}~;~-\dfrac{1}{2}\right\}$.
   8. $(x-1)^2=3$ is equivalent to $x-1=-\sqrt{3}$ or $x-1=\sqrt{3}$: $S=\left\{1-\sqrt{3}~;~1+\sqrt{3}\right\}$.
   9. ~x=0~ or ~-7x+11=0~: $S=\left\{0~;~\dfrac{11}{7}\right\}$.
2. In these examples, there are zero, one or two solutions. We conjecture that **a quadratic equation has at most two solutions**.
3. The equation $(x+1)(x-5)=0$ has solutions ~-1~ and ~5~. Multiplying by a non-zero number gives others:
   - $(x+1)(x-5)=0$, that is $x^2-4x-5=0$;
   - $2(x+1)(x-5)=0$, that is $2x^2-8x-10=0$;
   - $-(x+1)(x-5)=0$, that is $-x^2+4x+5=0$.$txt$),
	('algebre-sbc3uxmt', '*',
	$txt$1. **Toujours vraie.** Le double d'un entier naturel est un entier naturel, et en lui ajoutant ~1~ on obtient encore un entier naturel.
2. **Toujours vraie.** ~2x+1~ est un entier naturel et $\mathbb{N}\subset\mathbb{Q}$.
3. **Fausse.** Contre-exemple : pour ~x=0~, $3x-7=-7$, qui n'est pas un entier naturel. ~3x-7~ est toujours un entier relatif : le plus petit ensemble est $\mathbb{Z}$.
4. **Fausse.** Contre-exemple : pour ~x=1~, $\dfrac{x-6}{2}=-2.5$, qui n'est pas un entier relatif. La moitié d'un entier est toujours un nombre décimal : le plus petit ensemble est $\mathbb{D}$.
5. **Toujours vraie.** C'est le quotient d'un nombre réel par un nombre réel non nul.
6. **Fausse.** Contre-exemple : pour ~x=2~, $\sqrt{2}$ n'est pas rationnel. La racine carrée d'un entier naturel est toujours un nombre réel : le plus petit ensemble est $\mathbb{R}$.$txt$,
	$txt$1. **Always true.** Twice a natural number is a natural number, and adding ~1~ gives a natural number again.
2. **Always true.** ~2x+1~ is a natural number and $\mathbb{N}\subset\mathbb{Q}$.
3. **False.** Counter-example: for ~x=0~, $3x-7=-7$, which is not a natural number. ~3x-7~ is always an integer: the smallest set is $\mathbb{Z}$.
4. **False.** Counter-example: for ~x=1~, $\dfrac{x-6}{2}=-2.5$, which is not an integer. Half of an integer is always a terminating decimal: the smallest set is $\mathbb{D}$.
5. **Always true.** It is the quotient of a real number by a non-zero real number.
6. **False.** Counter-example: for ~x=2~, $\sqrt{2}$ is not rational. The square root of a natural number is always a real number: the smallest set is $\mathbb{R}$.$txt$),
	('algebre-tb72ap4c', '*',
	$txt$1. $\dfrac{1}{2}=0.5$ n'est pas un entier, mais c'est un nombre décimal : $\mathbb{D}$.
2. ~5~ n'est pas le carré d'un entier, donc $\sqrt{5}$ est irrationnel : $\mathbb{R}$.
3. $\dfrac{10-4}{3}=\dfrac{6}{3}=2$ : $\mathbb{N}$.
4. $-\sqrt{16}=-4$ est un entier négatif : $\mathbb{Z}$.$txt$,
	$txt$1. $\dfrac{1}{2}=0.5$ is not an integer, but it is a terminating decimal: $\mathbb{D}$.
2. ~5~ is not the square of a whole number, so $\sqrt{5}$ is irrational: $\mathbb{R}$.
3. $\dfrac{10-4}{3}=\dfrac{6}{3}=2$: $\mathbb{N}$.
4. $-\sqrt{16}=-4$ is a negative integer: $\mathbb{Z}$.$txt$),
	('algebre-wafe6fg6', '*',
	$txt$Par exemple, $\sqrt{2}$ et $\sqrt{8}$ : ~2~ et ~8~ ne sont pas des carrés d'entiers, donc ces deux nombres sont irrationnels. Ils sont différents, et

$$\sqrt{2}\times\sqrt{8}=\sqrt{16}=4,$$

qui est un entier naturel. D'autres réponses sont possibles.$txt$,
	$txt$For example, $\sqrt{2}$ and $\sqrt{8}$: ~2~ and ~8~ are not squares of whole numbers, so these two numbers are irrational. They are different, and

$$\sqrt{2}\times\sqrt{8}=\sqrt{16}=4,$$

which is a natural number. Other answers are possible.$txt$),
	('algebre-wn2yy8vx', '*',
	$txt$On passe par un encadrement de ~x~. Multiplier par un nombre négatif change le sens des inégalités.

1. ~7<=x<=20~ équivaut à ~49<=7x<=140~ :

   $$x\in\left[7~;~20\right]\Leftrightarrow 7x\in\left[49~;~140\right]$$
2. ~-1<x<=3~ équivaut à ~-3<=-x<1~, donc à ~4<=7-x<8~ :

   $$x\in\left]-1~;~3\right]\Leftrightarrow 7-x\in\left[4~;~8\right[$$
3. ~-5<=x<=7~ équivaut à ~-10<=2x<=14~, donc à ~-7<=2x+3<=17~ :

   $$x\in\left[-5~;~7\right]\Leftrightarrow 2x+3\in\left[-7~;~17\right]$$
4. ~-2x>=1~ équivaut à $x\leqslant-\dfrac{1}{2}$ :

   $$x\in\left]-\infty~;~-\dfrac{1}{2}\right]\Leftrightarrow -2x\in\left[1~;~+\infty\right[$$
5. ~3-x<=6~ équivaut à ~-x<=3~, donc à ~x>=-3~ :

   $$x\in\left[-3~;~+\infty\right[\Leftrightarrow 3-x\in\left]-\infty~;~6\right]$$
6. ~-1<=7+2x<=1~ équivaut à ~-8<=2x<=-6~, donc à ~-4<=x<=-3~ :

   $$x\in\left[-4~;~-3\right]\Leftrightarrow 7+2x\in\left[-1~;~1\right]$$$txt$,
	$txt$Use a double inequality for ~x~. Multiplying by a negative number reverses the inequalities.

1. ~7<=x<=20~ is equivalent to ~49<=7x<=140~:

   $$x\in\left[7~;~20\right]\Leftrightarrow 7x\in\left[49~;~140\right]$$
2. ~-1<x<=3~ is equivalent to ~-3<=-x<1~, so to ~4<=7-x<8~:

   $$x\in\left]-1~;~3\right]\Leftrightarrow 7-x\in\left[4~;~8\right[$$
3. ~-5<=x<=7~ is equivalent to ~-10<=2x<=14~, so to ~-7<=2x+3<=17~:

   $$x\in\left[-5~;~7\right]\Leftrightarrow 2x+3\in\left[-7~;~17\right]$$
4. ~-2x>=1~ is equivalent to $x\leqslant-\dfrac{1}{2}$:

   $$x\in\left]-\infty~;~-\dfrac{1}{2}\right]\Leftrightarrow -2x\in\left[1~;~+\infty\right[$$
5. ~3-x<=6~ is equivalent to ~-x<=3~, so to ~x>=-3~:

   $$x\in\left[-3~;~+\infty\right[\Leftrightarrow 3-x\in\left]-\infty~;~6\right]$$
6. ~-1<=7+2x<=1~ is equivalent to ~-8<=2x<=-6~, so to ~-4<=x<=-3~:

   $$x\in\left[-4~;~-3\right]\Leftrightarrow 7+2x\in\left[-1~;~1\right]$$$txt$),
	('algebre-x3g99bb6', '*',
	$txt$**Marc a raison** : l'affirmation est fausse.

Elle dit que le produit est **toujours** rationnel. Un seul contre-exemple suffit à la contredire, et Marc en donne un : $\sqrt{5}$ et $\sqrt{2}$ sont irrationnels et $\sqrt{5}\times\sqrt{2}=\sqrt{10}$ est irrationnel, car ~10~ n'est pas le carré d'un entier.

L'exemple de Josy est juste, mais il montre seulement que le produit de deux nombres irrationnels **peut** être rationnel. Un exemple ne prouve pas une affirmation qui porte sur tous les cas.$txt$,
	$txt$**Marc is right**: the claim is false.

It says that the product is **always** rational. One counter-example is enough to contradict it, and Marc gives one: $\sqrt{5}$ and $\sqrt{2}$ are irrational and $\sqrt{5}\times\sqrt{2}=\sqrt{10}$ is irrational, because ~10~ is not the square of a whole number.

Josy's example is correct, but it only shows that the product of two irrational numbers **can** be rational. One example does not prove a claim about all cases.$txt$),
	('calcul-2dtgsfcp', 'a',
	$txt$1. $\begin{aligned}f\left(-\dfrac{1}{2}\right)&=3\times\dfrac{1}{4}-10\times\left(-\dfrac{1}{2}\right)-3\\&=\dfrac{3}{4}+5-3=\dfrac{11}{4}\end{aligned}$
2. $\begin{aligned}f\left(\sqrt{3}\right)&=3\times3-10\sqrt{3}-3\\&=6-10\sqrt{3}\end{aligned}$
3. $\begin{aligned}f\left(\dfrac{\sqrt{2}}{5}\right)&=3\times\dfrac{2}{25}-10\times\dfrac{\sqrt{2}}{5}-3\\&=\dfrac{6}{25}-2\sqrt{2}-\dfrac{75}{25}\\&=-\dfrac{69}{25}-2\sqrt{2}\end{aligned}$
4. $a^2=\dfrac{1+2\sqrt{2}+2}{4}=\dfrac{3+2\sqrt{2}}{4}$, donc :

   $$\begin{align*}f(a)&=\dfrac{9+6\sqrt{2}}{4}-5\left(1+\sqrt{2}\right)-3\\
   &=\dfrac{9+6\sqrt{2}-20-20\sqrt{2}-12}{4}\\
   &=\dfrac{-23-14\sqrt{2}}{4}\end{align*}$$
5. $a=\dfrac{\sqrt{5}-1}{2}$ et $a^2=\dfrac{5-2\sqrt{5}+1}{4}=\dfrac{3-\sqrt{5}}{2}$, donc :

   $$\begin{align*}f(a)&=\dfrac{9-3\sqrt{5}}{2}-5\left(\sqrt{5}-1\right)-3\\
   &=\dfrac{9-3\sqrt{5}-10\sqrt{5}+10-6}{2}\\
   &=\dfrac{13-13\sqrt{5}}{2}\end{align*}$$
6. $a=\dfrac{2\sqrt{2}-4}{2}=\sqrt{2}-2$ et $a^2=2-4\sqrt{2}+4=6-4\sqrt{2}$, donc :

   $$\begin{align*}f(a)&=3\left(6-4\sqrt{2}\right)\\
   &\quad-10\left(\sqrt{2}-2\right)-3\\
   &=18-12\sqrt{2}-10\sqrt{2}+20-3\\
   &=35-22\sqrt{2}\end{align*}$$$txt$,
	$txt$1. $\begin{aligned}f\left(-\dfrac{1}{2}\right)&=3\times\dfrac{1}{4}-10\times\left(-\dfrac{1}{2}\right)-3\\&=\dfrac{3}{4}+5-3=\dfrac{11}{4}\end{aligned}$
2. $\begin{aligned}f\left(\sqrt{3}\right)&=3\times3-10\sqrt{3}-3\\&=6-10\sqrt{3}\end{aligned}$
3. $\begin{aligned}f\left(\dfrac{\sqrt{2}}{5}\right)&=3\times\dfrac{2}{25}-10\times\dfrac{\sqrt{2}}{5}-3\\&=\dfrac{6}{25}-2\sqrt{2}-\dfrac{75}{25}\\&=-\dfrac{69}{25}-2\sqrt{2}\end{aligned}$
4. $a^2=\dfrac{1+2\sqrt{2}+2}{4}=\dfrac{3+2\sqrt{2}}{4}$, so:

   $$\begin{align*}f(a)&=\dfrac{9+6\sqrt{2}}{4}-5\left(1+\sqrt{2}\right)-3\\
   &=\dfrac{9+6\sqrt{2}-20-20\sqrt{2}-12}{4}\\
   &=\dfrac{-23-14\sqrt{2}}{4}\end{align*}$$
5. $a=\dfrac{\sqrt{5}-1}{2}$ and $a^2=\dfrac{5-2\sqrt{5}+1}{4}=\dfrac{3-\sqrt{5}}{2}$, so:

   $$\begin{align*}f(a)&=\dfrac{9-3\sqrt{5}}{2}-5\left(\sqrt{5}-1\right)-3\\
   &=\dfrac{9-3\sqrt{5}-10\sqrt{5}+10-6}{2}\\
   &=\dfrac{13-13\sqrt{5}}{2}\end{align*}$$
6. $a=\dfrac{2\sqrt{2}-4}{2}=\sqrt{2}-2$ and $a^2=2-4\sqrt{2}+4=6-4\sqrt{2}$, so:

   $$\begin{align*}f(a)&=3\left(6-4\sqrt{2}\right)\\
   &\quad-10\left(\sqrt{2}-2\right)-3\\
   &=18-12\sqrt{2}-10\sqrt{2}+20-3\\
   &=35-22\sqrt{2}\end{align*}$$$txt$),
	('calcul-2hk6cbfu', 'a',
	$txt$La dérivée d'une somme est la somme des dérivées : on dérive chaque terme, où ~x~ est la variable et ~k~ un entier fixé. Les termes constants (~k=0~) ont une dérivée nulle.

1. La dérivée de $x^k$ est $kx^{k-1}$, donc :

   $$f'(x)=\sum_{k=1}^{n}kx^{k-1}.$$
2. Le terme ~k=0~ n'a pas de sens, car on diviserait par ~0~ : la somme commence en fait à ~k=1~. La dérivée de $\dfrac{x^k}{k}$ est $\dfrac{kx^{k-1}}{k}=x^{k-1}$, donc :

   $$f'(x)=\sum_{k=1}^{n}(-1)^{k+1}x^{k-1}.$$
3. Pour $k\geqslant1$, $k!=k\times(k-1)!$, donc la dérivée de $\dfrac{x^k}{k!}$ est $\dfrac{kx^{k-1}}{k!}=\dfrac{x^{k-1}}{(k-1)!}$ :

   $$f'(x)=\sum_{k=1}^{n}\dfrac{x^{k-1}}{(k-1)!}=\sum_{k=0}^{n-1}\dfrac{x^k}{k!}.$$

   On retrouve la même somme, sans son dernier terme.
4. La dérivée de $x\mapsto(3x)^{2k}$ est $x\mapsto3\times2k\times(3x)^{2k-1}$ et, pour $k\geqslant1$, $(2k)!=2k\times(2k-1)!$, donc :

   $$\begin{align*}f'(x)&=\sum_{k=1}^{n}\dfrac{3\times2k\times(3x)^{2k-1}}{(2k)!}\\
   &=3\sum_{k=1}^{n}\dfrac{(3x)^{2k-1}}{(2k-1)!}\end{align*}$$$txt$,
	$txt$The derivative of a sum is the sum of the derivatives: differentiate each term, where ~x~ is the variable and ~k~ a fixed integer. The constant terms (~k=0~) have derivative zero.

1. The derivative of $x^k$ is $kx^{k-1}$, so:

   $$f'(x)=\sum_{k=1}^{n}kx^{k-1}.$$
2. The term ~k=0~ makes no sense, because it would mean dividing by ~0~: the sum actually starts at ~k=1~. The derivative of $\dfrac{x^k}{k}$ is $\dfrac{kx^{k-1}}{k}=x^{k-1}$, so:

   $$f'(x)=\sum_{k=1}^{n}(-1)^{k+1}x^{k-1}.$$
3. For $k\geqslant1$, $k!=k\times(k-1)!$, so the derivative of $\dfrac{x^k}{k!}$ is $\dfrac{kx^{k-1}}{k!}=\dfrac{x^{k-1}}{(k-1)!}$:

   $$f'(x)=\sum_{k=1}^{n}\dfrac{x^{k-1}}{(k-1)!}=\sum_{k=0}^{n-1}\dfrac{x^k}{k!}.$$

   This is the same sum, without its last term.
4. The derivative of $x\mapsto(3x)^{2k}$ is $x\mapsto3\times2k\times(3x)^{2k-1}$ and, for $k\geqslant1$, $(2k)!=2k\times(2k-1)!$, so:

   $$\begin{align*}f'(x)&=\sum_{k=1}^{n}\dfrac{3\times2k\times(3x)^{2k-1}}{(2k)!}\\
   &=3\sum_{k=1}^{n}\dfrac{(3x)^{2k-1}}{(2k-1)!}\end{align*}$$$txt$),
	('calcul-3md2j4x4', 'a',
	$txt$1. On multiplie par $\dfrac{3}{4}$, positif :

   $$\begin{align*}\dfrac{4}{3}x>\dfrac{6}{5} &\iff x>\dfrac{6}{5}\times\dfrac{3}{4}\\
   &\iff x>\dfrac{9}{10}\end{align*}$$

   $S=\left]\dfrac{9}{10}~;~+\infty\right[$.
2. On multiplie par $-\dfrac{3}{2}$, négatif : l'inégalité change de sens.

   $$\begin{align*}-\dfrac{2}{3}x+1\leqslant\dfrac{5}{7} &\iff -\dfrac{2}{3}x\leqslant-\dfrac{2}{7}\\
   &\iff x\geqslant\dfrac{3}{7}\end{align*}$$

   $S=\left[\dfrac{3}{7}~;~+\infty\right[$.
3. On regroupe les termes en ~x~ à droite, où leur coefficient est positif :

   $$\begin{align*}-2x-\dfrac{2}{9}<\dfrac{1}{2}x &\iff -\dfrac{2}{9}<\dfrac{5}{2}x\\
   &\iff -\dfrac{4}{45}<x\end{align*}$$

   $S=\left]-\dfrac{4}{45}~;~+\infty\right[$.
4. On regroupe les termes en ~x~ à gauche, puis on multiplie par ~-3~, négatif :

   $$\begin{align*}2x-\dfrac{1}{3}\geqslant\dfrac{1}{5}+\dfrac{7}{3}x &\iff -\dfrac{1}{3}x\geqslant\dfrac{8}{15}\\
   &\iff x\leqslant-\dfrac{8}{5}\end{align*}$$

   $S=\left]-\infty~;~-\dfrac{8}{5}\right]$.$txt$,
	$txt$1. Multiply by $\dfrac{3}{4}$, which is positive:

   $$\begin{align*}\dfrac{4}{3}x>\dfrac{6}{5} &\iff x>\dfrac{6}{5}\times\dfrac{3}{4}\\
   &\iff x>\dfrac{9}{10}\end{align*}$$

   $S=\left]\dfrac{9}{10}~;~+\infty\right[$.
2. Multiply by $-\dfrac{3}{2}$, which is negative: the inequality is reversed.

   $$\begin{align*}-\dfrac{2}{3}x+1\leqslant\dfrac{5}{7} &\iff -\dfrac{2}{3}x\leqslant-\dfrac{2}{7}\\
   &\iff x\geqslant\dfrac{3}{7}\end{align*}$$

   $S=\left[\dfrac{3}{7}~;~+\infty\right[$.
3. Collect the terms in ~x~ on the right, where their coefficient is positive:

   $$\begin{align*}-2x-\dfrac{2}{9}<\dfrac{1}{2}x &\iff -\dfrac{2}{9}<\dfrac{5}{2}x\\
   &\iff -\dfrac{4}{45}<x\end{align*}$$

   $S=\left]-\dfrac{4}{45}~;~+\infty\right[$.
4. Collect the terms in ~x~ on the left, then multiply by ~-3~, which is negative:

   $$\begin{align*}2x-\dfrac{1}{3}\geqslant\dfrac{1}{5}+\dfrac{7}{3}x &\iff -\dfrac{1}{3}x\geqslant\dfrac{8}{15}\\
   &\iff x\leqslant-\dfrac{8}{5}\end{align*}$$

   $S=\left]-\infty~;~-\dfrac{8}{5}\right]$.$txt$),
	('calcul-7mpmn8s3', 'a',
	$txt$1. $\dfrac{10-\sqrt{16}}{4}=\dfrac{10-4}{4}=\dfrac{6}{4}=\dfrac{3}{2}$
2. $\dfrac{5+\sqrt{9}}{6}=\dfrac{5+3}{6}=\dfrac{8}{6}=\dfrac{4}{3}$
3. $\sqrt{12}=\sqrt{4\times3}=2\sqrt{3}$, donc $\dfrac{-6-\sqrt{12}}{2}=\dfrac{-6-2\sqrt{3}}{2}=-3-\sqrt{3}$.
4. $\sqrt{48}=\sqrt{16\times3}=4\sqrt{3}$, donc $\dfrac{8+\sqrt{48}}{4}=\dfrac{8+4\sqrt{3}}{4}=2+\sqrt{3}$.$txt$,
	$txt$1. $\dfrac{10-\sqrt{16}}{4}=\dfrac{10-4}{4}=\dfrac{6}{4}=\dfrac{3}{2}$
2. $\dfrac{5+\sqrt{9}}{6}=\dfrac{5+3}{6}=\dfrac{8}{6}=\dfrac{4}{3}$
3. $\sqrt{12}=\sqrt{4\times3}=2\sqrt{3}$, so $\dfrac{-6-\sqrt{12}}{2}=\dfrac{-6-2\sqrt{3}}{2}=-3-\sqrt{3}$.
4. $\sqrt{48}=\sqrt{16\times3}=4\sqrt{3}$, so $\dfrac{8+\sqrt{48}}{4}=\dfrac{8+4\sqrt{3}}{4}=2+\sqrt{3}$.$txt$),
	('calcul-9s3pvhyw', 'a',
	$txt$On divise chaque terme par ~B(n)~, qui n'est pas nul, puis on simplifie la fraction par ~B(n)~.

1. $\begin{aligned}A(n)&=\dfrac{n^2\left(1-\dfrac{2}{n}+\dfrac{1}{n^2}\right)}{n^2\left(2+\dfrac{3}{n^2}\right)}\\&=\dfrac{1-\dfrac{2}{n}+\dfrac{1}{n^2}}{2+\dfrac{3}{n^2}}\end{aligned}$
2. $\begin{aligned}A(n)&=\dfrac{n^3\left(1-\dfrac{3}{n}+\dfrac{1}{n^3}\right)}{n^3\left(1-\dfrac{1}{2n}+\dfrac{5}{n^2}\right)}\\&=\dfrac{1-\dfrac{3}{n}+\dfrac{1}{n^3}}{1-\dfrac{1}{2n}+\dfrac{5}{n^2}}\end{aligned}$$txt$,
	$txt$Divide each term by ~B(n)~, which is not zero, then cancel ~B(n)~ in the fraction.

1. $\begin{aligned}A(n)&=\dfrac{n^2\left(1-\dfrac{2}{n}+\dfrac{1}{n^2}\right)}{n^2\left(2+\dfrac{3}{n^2}\right)}\\&=\dfrac{1-\dfrac{2}{n}+\dfrac{1}{n^2}}{2+\dfrac{3}{n^2}}\end{aligned}$
2. $\begin{aligned}A(n)&=\dfrac{n^3\left(1-\dfrac{3}{n}+\dfrac{1}{n^3}\right)}{n^3\left(1-\dfrac{1}{2n}+\dfrac{5}{n^2}\right)}\\&=\dfrac{1-\dfrac{3}{n}+\dfrac{1}{n^3}}{1-\dfrac{1}{2n}+\dfrac{5}{n^2}}\end{aligned}$$txt$),
	('calcul-bft274su', 'a',
	$txt$1. $2^n+2^n=2\times2^n=2^{n+1}$
2. $2^n\times2^n=2^{n+n}=2^{2n}$
3. On écrit tout en puissances de ~2~ : $8^n=\left(2^3\right)^n=2^{3n}$ et $4^{n+1}=\left(2^2\right)^{n+1}=2^{2n+2}$, donc :

   $$\begin{align*}\dfrac{8^n\times2^{n+3}}{4^{n+1}}&=\dfrac{2^{3n+n+3}}{2^{2n+2}}\\
   &=2^{(4n+3)-(2n+2)}\\
   &=2^{2n+1}\end{align*}$$$txt$,
	$txt$1. $2^n+2^n=2\times2^n=2^{n+1}$
2. $2^n\times2^n=2^{n+n}=2^{2n}$
3. Write everything as powers of ~2~: $8^n=\left(2^3\right)^n=2^{3n}$ and $4^{n+1}=\left(2^2\right)^{n+1}=2^{2n+2}$, so:

   $$\begin{align*}\dfrac{8^n\times2^{n+3}}{4^{n+1}}&=\dfrac{2^{3n+n+3}}{2^{2n+2}}\\
   &=2^{(4n+3)-(2n+2)}\\
   &=2^{2n+1}\end{align*}$$$txt$),
	('calcul-mdrban9w', 'a',
	$txt$On calcule d'abord les puissances, puis les produits, puis les sommes et les différences.

1. $\begin{aligned}5^2-4\times5\times\dfrac{3}{8}&=25-\dfrac{60}{8}\\&=\dfrac{50}{2}-\dfrac{15}{2}=\dfrac{35}{2}\end{aligned}$
2. $\begin{aligned}&(-6)^2+\dfrac{3}{5}\times(-7)\times15\\&=36-\dfrac{3\times7\times15}{5}\\&=36-63=-27\end{aligned}$
3. Le carré ne porte que sur ~7~ :

   $$\begin{align*}-7^2-8\times\dfrac{1}{3}\times27&=-49-8\times9\\
   &=-49-72=-121\end{align*}$$
4. On simplifie le produit avant de calculer :

   $$5\times\dfrac{17}{32}\times\dfrac{24}{15}=\dfrac{5\times17\times3\times8}{4\times8\times3\times5}=\dfrac{17}{4}$$

   donc $\left(-\dfrac{5}{4}\right)^2-\dfrac{17}{4}=\dfrac{25}{16}-\dfrac{68}{16}=-\dfrac{43}{16}$.$txt$,
	null),
	('calcul-qc4uxbng', 'a',
	$txt$1. $\dfrac{2^5\times3^4}{2^8\times3^2}=\dfrac{3^{4-2}}{2^{8-5}}=\dfrac{3^2}{2^3}=\dfrac{9}{8}$
2. $6^4=2^4\times3^4$, donc $\dfrac{3^3\times2^5}{6^4}=\dfrac{3^3\times2^5}{2^4\times3^4}=\dfrac{2}{3}$.
3. On décompose chaque nombre en facteurs premiers : $12^3=\left(2^2\times3\right)^3=2^6\times3^3$, $10^4=2^4\times5^4$, $15^2=3^2\times5^2$ et $8^2=\left(2^3\right)^2=2^6$. Donc :

   $$\begin{align*}\dfrac{12^3\times10^4}{15^2\times8^2}&=\dfrac{2^{10}\times3^3\times5^4}{2^6\times3^2\times5^2}\\
   &=2^4\times3\times5^2\\
   &=1200\end{align*}$$$txt$,
	$txt$1. $\dfrac{2^5\times3^4}{2^8\times3^2}=\dfrac{3^{4-2}}{2^{8-5}}=\dfrac{3^2}{2^3}=\dfrac{9}{8}$
2. $6^4=2^4\times3^4$, so $\dfrac{3^3\times2^5}{6^4}=\dfrac{3^3\times2^5}{2^4\times3^4}=\dfrac{2}{3}$.
3. Write each number as a product of primes: $12^3=\left(2^2\times3\right)^3=2^6\times3^3$, $10^4=2^4\times5^4$, $15^2=3^2\times5^2$ and $8^2=\left(2^3\right)^2=2^6$. So:

   $$\begin{align*}\dfrac{12^3\times10^4}{15^2\times8^2}&=\dfrac{2^{10}\times3^3\times5^4}{2^6\times3^2\times5^2}\\
   &=2^4\times3\times5^2\\
   &=1200\end{align*}$$$txt$),
	('fonctions-5m4hvrqh', 'a',
	$txt$On écrit chaque quotient avec une puissance. Pour un entier $n\neq-1$, une primitive de $x\mapsto(ax+b)^n$, avec $a\neq0$, est $x\mapsto\dfrac{(ax+b)^{n+1}}{a(n+1)}$, sur tout intervalle où ~ax+b~ ne s'annule pas (condition inutile si $n\geqslant0$).

1. $2(x-2)^{-2}$ a pour primitive $2\times\dfrac{(x-2)^{-1}}{-1}=-\dfrac{2}{x-2}$.
2. $6(2x-1)^{-3}$ a pour primitive $6\times\dfrac{(2x-1)^{-2}}{2\times(-2)}=-\dfrac{3}{2(2x-1)^2}$.
3. $-3(1+4x)^{-2}$ a pour primitive $-3\times\dfrac{(1+4x)^{-1}}{4\times(-1)}=\dfrac{3}{4(1+4x)}$.
4. $-9(x-7)^{-10}$ a pour primitive $-9\times\dfrac{(x-7)^{-9}}{-9}=\dfrac{1}{(x-7)^9}$.
5. $\dfrac{7}{(-x-3)^{-5}}=7(-x-3)^5$ a pour primitive $7\times\dfrac{(-x-3)^6}{-6}=-\dfrac{7}{6}(x+3)^6$, car $(-x-3)^6=(x+3)^6$.
6. $6(3x-1)^3+2(x-2)^{-2}$ a pour primitive $6\times\dfrac{(3x-1)^4}{3\times4}-\dfrac{2}{x-2}$, soit $\dfrac{(3x-1)^4}{2}-\dfrac{2}{x-2}$.$txt$,
	null),
	('fonctions-7arvph38', 'a',
	$txt$1. Une primitive de $x\mapsto\dfrac{1}{\sqrt{x+1}}$ est $x\mapsto2\sqrt{x+1}$. On peut donc choisir, sur $\left]-1~;~+\infty\right[$ :

   $$F(x)=-8\sqrt{x+1}.$$
2. La fonction $x\mapsto F(2x+1)$ est définie et dérivable lorsque $2x+1>-1$, c'est-à-dire sur $\left]-1~;~+\infty\right[$. Sa dérivée est :

   $$2F'(2x+1)=2f(2x+1)=\dfrac{-8}{\sqrt{2x+2}}.$$
3. D'après la question 2, la dérivée de $x\mapsto\dfrac{1}{2}F(2x+1)$ est $x\mapsto f(2x+1)$. Une primitive cherchée est donc :

   $$x\mapsto\dfrac{1}{2}F(2x+1)=-4\sqrt{2x+2}.$$$txt$,
	null),
	('fonctions-aawtnexm', 'a',
	$txt$On reconnaît à chaque fois la dérivée d'une fonction composée, à un facteur près.

1. Avec $u(x)=-3x^2+1$, $u'(x)=-6x$ et $-x \exponentialE^{u(x)}=\dfrac{1}{6}u'(x)\exponentialE^{u(x)}$. Une primitive est $x\mapsto\dfrac{1}{6}\exponentialE^{-3x^2+1}+x$.
2. Avec $u(x)=\exponentialE^x+1$, $u'(x)=\exponentialE^x$ : l'expression est $5u'u^4$. Une primitive est $x\mapsto\left(\exponentialE^x+1\right)^5$.
3. Avec $u(x)=\exponentialE^x+5$, l'expression est $\dfrac{u'}{u^2}$. Une primitive est $x\mapsto-\dfrac{1}{\exponentialE^x+5}$.
4. Avec $u(x)=\exponentialE^x+x^2$, strictement positif, l'expression est $\dfrac{u'}{2\sqrt{u}}$. Une primitive est $x\mapsto\sqrt{\exponentialE^x+x^2}$.
5. Avec $u(x)=\sqrt{x}$, $u'(x)=\dfrac{1}{2\sqrt{x}}$ sur $\left]0~;~+\infty\right[$ : l'expression est $u' \exponentialE^u$. Une primitive est $x\mapsto \exponentialE^{\sqrt{x}}$.
6. Avec $u(x)=\exponentialE^{2x}+\exponentialE^{-x}$, $u'(x)=2 \exponentialE^{2x}-\exponentialE^{-x}$ : l'expression est $u'u^2$. Une primitive est $x\mapsto\dfrac{1}{3}\left(\exponentialE^{2x}+\exponentialE^{-x}\right)^3$.$txt$,
	null),
	('fonctions-cdjmrrbn', 'a',
	$txt$On reconnaît à chaque fois la dérivée d'une fonction composée, à un facteur près.

1. Avec $u(x)=x^2$, $x \exponentialE^{x^2}=\dfrac{1}{2}u'(x)\exponentialE^{u(x)}$. Une primitive est $x\mapsto\dfrac{1}{2}\exponentialE^{x^2}$.
2. Avec $u(x)=2x+1$, $\dfrac{1}{\sqrt{2x+1}}=\dfrac{u'(x)}{2\sqrt{u(x)}}$ sur $\left]-\dfrac{1}{2}~;~+\infty\right[$. Une primitive est $x\mapsto\sqrt{2x+1}$.
3. Une primitive est $x\mapsto\dfrac{(x-1)^3}{3}$.
4. Avec $u(x)=3x-2$, $(3x-2)^5=\dfrac{1}{3}u'(x)u(x)^5$. Une primitive est $x\mapsto\dfrac{1}{3}\times\dfrac{(3x-2)^6}{6}=\dfrac{(3x-2)^6}{18}$.
5. On factorise : l'expression est $(2x+1)\exponentialE^{x^2+x-3}$, de la forme $u' \exponentialE^u$ avec $u(x)=x^2+x-3$. Une primitive est $x\mapsto \exponentialE^{x^2+x-3}$.
6. Avec $u(x)=x^3-2x+1$, $u'(x)=3x^2-2$ : l'expression est $5u'u^4$. Une primitive est $x\mapsto\left(x^3-2x+1\right)^5$.
7. Avec $u(x)=x^2+4x-5$, $u'(x)=2(x+2)$ : l'expression est $\dfrac{u'}{2\sqrt{u}}$. Comme $u(x)=(x-1)(x+5)$, elle est définie sur $\left]-\infty~;~-5\right[$ et sur $\left]1~;~+\infty\right[$. Sur chacun de ces intervalles, une primitive est $x\mapsto\sqrt{x^2+4x-5}$.$txt$,
	null),
	('fonctions-qsy9aecf', 'a',
	$txt$1. $x\mapsto x^3-x$
2. Une primitive de $-3x^{-4}$ est $x^{-3}$ et une primitive de $-4x^{-5}$ est $x^{-4}$ : $x\mapsto\dfrac{1}{x^3}+\dfrac{1}{x^4}$.
3. $\dfrac{1}{2}\times\dfrac{x^4}{4}-3\times\dfrac{x^6}{6}+2x$ : $x\mapsto\dfrac{x^4}{8}-\dfrac{x^6}{2}+2x$.
4. $x\mapsto\dfrac{7}{3}\left(x+\dfrac{x^2}{2}+\dfrac{x^3}{3}\right)$
5. $\dfrac{1}{x^3}=x^{-3}$ a pour primitive $\dfrac{x^{-2}}{-2}$ : $x\mapsto-\dfrac{1}{2x^2}$.
6. $x\mapsto2\sqrt{x}+2x^2$, sur $\left]0~;~+\infty\right[$.
7. $-\dfrac{2}{x^4}=-2x^{-4}$ a pour primitive $-2\times\dfrac{x^{-3}}{-3}$ : $x\mapsto\dfrac{2}{3x^3}$.
8. $x\mapsto5 \exponentialE^x-6x$

Les primitives des questions 2, 5 et 7 sont valables sur $\left]-\infty~;~0\right[$ et sur $\left]0~;~+\infty\right[$.$txt$,
	null),
	('fonctions-tfjsnp3d', 'a',
	$txt$Si $F$ est une primitive de ~f~, la dérivée de $x\mapsto F(ax+b)$ est $x\mapsto af(ax+b)$. Donc, pour $a\neq0$, une primitive de $x\mapsto f(ax+b)$ est $x\mapsto\dfrac{1}{a}F(ax+b)$.

1. $F(x)=-\dfrac{1}{2}\exponentialE^{-2x}$ et $a=-3$. Une primitive est :

   $$x\mapsto\dfrac{1}{6}\exponentialE^{-2(-3x+5)}=\dfrac{1}{6}\exponentialE^{6x-10}.$$
2. $F(x)=-\dfrac{3}{x}$ et $a=10$. Une primitive, sur tout intervalle où $10x+1\neq0$, est :

   $$x\mapsto\dfrac{1}{10}\times\dfrac{-3}{10x+1}=-\dfrac{3}{10(10x+1)}.$$
3. $F(x)=\dfrac{(4x+7)^6}{24}$ et $a=-1$. Comme $4(-x-3)+7=-4x-5$, une primitive est :

   $$x\mapsto-\dfrac{(-4x-5)^6}{24}=-\dfrac{(4x+5)^6}{24}.$$
4. $F(x)=-\dfrac{1}{2x-1}$ et $a=4$. Comme $2(4x-5)-1=8x-11$, une primitive, sur tout intervalle où $8x-11\neq0$, est :

   $$x\mapsto-\dfrac{1}{4(8x-11)}.$$$txt$,
	null),
	('fonctions-vfny77mj', 'a',
	$txt$1. On réduit au même dénominateur, avec $(x-1)^3(x+1)^3=(x^2-1)^3$ :

   $$\begin{align*}&\dfrac{1}{2(x-1)^3}-\dfrac{1}{2(x+1)^3}\\
   &=\dfrac{(x+1)^3-(x-1)^3}{2(x^2-1)^3}\end{align*}$$

   Or $(x+1)^3=x^3+3x^2+3x+1$ et $(x-1)^3=x^3-3x^2+3x-1$, donc le numérateur vaut $6x^2+2$. On obtient :

   $$\dfrac{6x^2+2}{2(x^2-1)^3}=\dfrac{3x^2+1}{(x^2-1)^3}=f(x).$$
2. Une primitive de $x\mapsto\dfrac{1}{(x-1)^3}$ est $x\mapsto-\dfrac{1}{2(x-1)^2}$, et de même avec ~x+1~. Une primitive de ~f~ est donc :

   $$\begin{align*}F(x)&=-\dfrac{1}{4(x-1)^2}+\dfrac{1}{4(x+1)^2}\\
   &=\dfrac{(x-1)^2-(x+1)^2}{4(x^2-1)^2}\\
   &=\dfrac{-4x}{4(x^2-1)^2}=\dfrac{-x}{(x^2-1)^2}\end{align*}$$

   Sur chacun des intervalles $\left]-\infty~;~-1\right[$, $\left]-1~;~1\right[$ et $\left]1~;~+\infty\right[$, les primitives de ~f~ sont les fonctions $x\mapsto\dfrac{-x}{(x^2-1)^2}+c$, où ~c~ est un réel.$txt$,
	null),
	('geometrie-vfujj8dm', 'a',
	$txt$1. Le triangle est équilatéral : la hauteur issue de ~C~ coupe $[AB]$ en son milieu, de coordonnées $(3~;~0)$. Sa longueur est donc $\sqrt{(3-3)^2+\left(3\sqrt{3}-0\right)^2}=3\sqrt{3}$.
2. ~A~ et ~B~ ont pour ordonnée ~0~ : la droite ~(AB)~ a pour équation ~y=0~.
3. **Coordonnées de $C'$.** Le point $C'$ est sur ~(AB)~, donc $C'(x~;~0)$. De plus, $\overrightarrow{MC'}\cdot\overrightarrow{AB}=0$, avec $\overrightarrow{MC'}\begin{pmatrix}x-x_M\\-y_M\end{pmatrix}$ et $\overrightarrow{AB}\begin{pmatrix}6\\0\end{pmatrix}$ :

   $$6(x-x_M)=0, \text{ soit } x=x_M.$$

   Donc $C'(x_M~;~0)$.

   **Coordonnées de $B'$.** La droite ~(AC)~ a pour équation $y=\sqrt{3}\,x$, donc $B'\left(x~;~\sqrt{3}\,x\right)$. De plus, $\overrightarrow{MB'}\cdot\overrightarrow{AC}=0$, avec $\overrightarrow{AC}\begin{pmatrix}3\\3\sqrt{3}\end{pmatrix}$ :

   $$3(x-x_M)+3\sqrt{3}\left(\sqrt{3}\,x-y_M\right)=0.$$

   On divise par ~3~ et on développe : $x-x_M+3x-\sqrt{3}\,y_M=0$, donc :

   $$x=\dfrac{x_M+\sqrt{3}\,y_M}{4}$$

   et l'ordonnée est $\sqrt{3}\,x=\dfrac{\sqrt{3}\,x_M+3y_M}{4}$.

   **Coordonnées de $A'$.** La droite ~(BC)~ a pour équation $y=-\sqrt{3}(x-6)$, donc $A'\left(x~;~-\sqrt{3}(x-6)\right)$. De plus, $\overrightarrow{MA'}\cdot\overrightarrow{BC}=0$, avec $\overrightarrow{BC}\begin{pmatrix}-3\\3\sqrt{3}\end{pmatrix}$ :

   $$\begin{align*}-3(x-x_M)&\\
   {}+3\sqrt{3}\left(-\sqrt{3}(x-6)-y_M\right)&=0.\end{align*}$$

   On divise par ~3~ et on développe : $-x+x_M-3x+18-\sqrt{3}\,y_M=0$, donc :

   $$x=\dfrac{x_M-\sqrt{3}\,y_M+18}{4}$$

   et l'ordonnée, $-\sqrt{3}(x-6)$, est :

   $$\begin{align*}&-\sqrt{3}\times\dfrac{x_M-\sqrt{3}\,y_M-6}{4}\\
   &=\dfrac{-\sqrt{3}\,x_M+3y_M+6\sqrt{3}}{4}\end{align*}$$
4. ~M~ est à l'intérieur du triangle, donc $y_M>0$ et $MC'=y_M$.

   On calcule $\overrightarrow{MB'}\begin{pmatrix}\dfrac{-3x_M+\sqrt{3}\,y_M}{4}\\\dfrac{\sqrt{3}\,x_M-y_M}{4}\end{pmatrix}$, soit $\overrightarrow{MB'}=\dfrac{\sqrt{3}\,x_M-y_M}{4}\begin{pmatrix}-\sqrt{3}\\1\end{pmatrix}$. Ce dernier vecteur a pour norme $\sqrt{3+1}=2$. Comme ~M~ est au-dessous de la droite ~(AC)~, $\sqrt{3}\,x_M-y_M>0$ et :

   $$MB'=\dfrac{\sqrt{3}\,x_M-y_M}{2}.$$

   De même, $\overrightarrow{MA'}=\dfrac{6\sqrt{3}-\sqrt{3}\,x_M-y_M}{4}\begin{pmatrix}\sqrt{3}\\1\end{pmatrix}$. Comme ~M~ est au-dessous de la droite ~(BC)~, $6\sqrt{3}-\sqrt{3}\,x_M-y_M>0$ et :

   $$MA'=\dfrac{6\sqrt{3}-\sqrt{3}\,x_M-y_M}{2}.$$
5. On additionne d'abord $MA'$ et $MB'$ : les termes en $x_M$ s'annulent.

   $$MA'+MB'=\dfrac{6\sqrt{3}-2y_M}{2}=3\sqrt{3}-y_M$$

   Comme $MC'=y_M$, on obtient $MA'+MB'+MC'=3\sqrt{3}$.

   **La somme ne dépend pas de la position de ~M~ : elle est égale à la longueur des hauteurs du triangle.** C'est le théorème de Viviani.$txt$,
	null);

create temp table _7d_titres (slug text primary key, avant text, fr text not null, en text);
insert into _7d_titres (slug, avant, fr, en) values
	('algebre-47quwm6p', null, 'Quotient de deux nombres premiers', 'Quotient of two prime numbers'),
	('algebre-53uxqfck', null, 'Simplifier des écritures avec des racines carrées', 'Simplifying expressions with square roots'),
	('algebre-6hp8zggm', null, 'Opérations et ensembles de nombres', 'Operations and number sets'),
	('algebre-8ebuzgj4', null, 'Ensembles de points et inégalités', 'Sets of points and inequalities'),
	('algebre-8hecuwhx', null, 'Appartenir ou non à un intervalle', 'Belonging to an interval or not'),
	('algebre-a4daahm8', null, 'Un cercle de périmètre rationnel', 'A circle with a rational circumference'),
	('algebre-auwazn7v', null, 'Reconnaître un nombre décimal', 'Recognising a terminating decimal'),
	('algebre-bw8t97ns', null, 'Étudier le signe d''une expression', 'Studying the sign of an expression'),
	('algebre-dd9rkjap', null, 'Inégalités, intervalles et droite graduée', 'Inequalities, intervals and the number line'),
	('algebre-gtkruc9z', null, 'Trouver un nombre dans un ensemble mais pas dans un autre', 'Finding a number in one set but not in another'),
	('algebre-h3t6sd9m', null, 'Encadrer un carré', 'Finding bounds for a square'),
	('algebre-k6vxn2sn', null, 'Développer et réduire', 'Expanding and simplifying'),
	('algebre-krppjatv', null, 'Équations et inéquations avec un carré', 'Equations and inequalities with a square'),
	('algebre-mp6edf35', null, 'Factoriser une différence de deux carrés', 'Factorising a difference of two squares'),
	('algebre-mrtw776c', null, 'Plus petit ensemble de nombres (après calcul)', 'Smallest number set (after calculation)'),
	('algebre-munwbz9t', null, 'Triangles rectangles presque isocèles', 'Almost isosceles right-angled triangles'),
	('algebre-ncamrvc8', null, 'Vrai ou faux sur des expressions du second degré', 'True or false with quadratic expressions'),
	('algebre-patzg43c', null, 'Deux irrationnels de produit irrationnel', 'Two irrational numbers with an irrational product'),
	('algebre-rwb4wkdh', null, 'Nombre de solutions d''une équation du second degré', 'Number of solutions of a quadratic equation'),
	('algebre-sbc3uxmt', null, 'Entier naturel et ensembles de nombres', 'Natural numbers and number sets'),
	('algebre-tb72ap4c', null, 'Plus petit ensemble de nombres', 'Smallest number set'),
	('algebre-wafe6fg6', null, 'Deux irrationnels de produit entier', 'Two irrational numbers with a whole product'),
	('algebre-wn2yy8vx', null, 'Intervalles et équivalences', 'Intervals and equivalences'),
	('algebre-x3g99bb6', null, 'Le produit de deux irrationnels', 'The product of two irrational numbers'),
	('geometrie-e58m48sh', null, 'Un triangle inscrit dans un triangle rectangle isocèle', 'A triangle inscribed in an isosceles right-angled triangle'),
	('geometrie-zh5qgpeh', null, 'Un carré inscrit dans un carré', 'A square inscribed in a square'),
	('calcul-f4hwecak', 'Equations', 'Équations', null),
	('fonctions-6r4ujp37', 'Arie d''une figure', 'Aire d''une figure', null),
	('fonctions-aawtnexm', 'Primitive d''une fonction composé (2)', 'Primitive d''une fonction composée (2)', null),
	('suites-b7c3hfjz', 'Evolution de la population d''une ville', 'Évolution de la population d''une ville', null);

create temp table _7d_categories (slug text primary key, avant text not null, apres text not null);
insert into _7d_categories (slug, avant, apres) values
	('algebre-a4daahm8', 'technique', 'recherche'),
	('bac-sgwsgy5r', 'application', 'synthese'),
	('equations-2ebx2uxp', 'application', 'technique'),
	('fonction-exponentielle-vzfsg8ue', 'application', 'recherche'),
	('fonctions-2hz4w555', 'application', 'technique'),
	('fonctions-4bx8gr7d', 'application', 'technique'),
	('fonctions-4demmyu7', 'application', 'technique'),
	('fonctions-59wvgthf', 'application', 'technique'),
	('fonctions-6cgcfd8z', 'application', 'technique'),
	('fonctions-76b52cqf', 'application', 'technique'),
	('fonctions-7m54n94d', 'application', 'technique'),
	('fonctions-8bvr3y9c', 'application', 'technique'),
	('fonctions-8p9jkbcm', 'application', 'technique'),
	('fonctions-affines-ajtm6h6r', 'technique', 'application'),
	('fonctions-affines-wead6aar', 'technique', 'application'),
	('fonctions-but4b3h2', 'application', 'technique'),
	('fonctions-cu6wwhjy', 'application', 'technique'),
	('fonctions-jqfhrjk5', 'application', 'technique'),
	('fonctions-kbuu57d8', 'application', 'technique'),
	('fonctions-s3hxj3tg', 'application', 'technique'),
	('fonctions-vc2zgpd4', 'application', 'technique'),
	('geometrie-455y3qdw', 'application', 'technique'),
	('geometrie-5jg5hvsk', 'application', 'technique'),
	('geometrie-fy96vsy5', 'application', 'technique'),
	('geometrie-hehuuubx', 'application', 'technique'),
	('geometrie-s69z48na', 'application', 'technique'),
	('geometrie-sap4d8ak', 'application', 'technique'),
	('suites-22j6ufa5', 'application', 'synthese'),
	('suites-7ugxq7vu', 'application', 'recherche');

-- ---- 2. Gardes -------------------------------------------------------------------------------------
do $check$
declare v_liste text;
begin
	select string_agg(c.slug, ', ') into v_liste
	  from _7d_corrections c join public.exercises e on e.slug = c.slug
	  left join public.exercise_versions v on v.exercise_id = e.id and v.number = 1
	 where v.variations -> 0 ->> 'solution_md' is distinct from c.avant
	    or (v.variations #>> '{0,translations,en,statement_md}' is null) <> (c.en is null)
	    or v.variations #>> '{0,translations,en,solution_md}' is not null;
	if v_liste is not null then raise exception 'corrections changees depuis le releve : %', v_liste; end if;

	select string_agg(t.slug, ', ') into v_liste
	  from _7d_titres t join public.exercises e on e.slug = t.slug
	 where e.title is distinct from t.avant or (t.en is not null and e.translations is not null);
	if v_liste is not null then raise exception 'titres changes depuis le releve : %', v_liste; end if;

	select string_agg(c.slug, ', ') into v_liste
	  from _7d_categories c join public.exercises e on e.slug = c.slug
	 where e.category is distinct from c.avant;
	if v_liste is not null then raise exception 'categories changees depuis le releve : %', v_liste; end if;

	if exists (select 1 from public.exercises where slug = 'calcul-usmurgdr' and format is distinct from 'classic') then
		raise exception 'format change depuis le releve : calcul-usmurgdr';
	end if;
end
$check$;

-- ---- 3. Écriture -----------------------------------------------------------------------------------
update public.exercise_versions v
   set variations = case when c.en is null then jsonb_set(v.variations, '{0,solution_md}', to_jsonb(c.fr))
	else jsonb_set(jsonb_set(v.variations, '{0,solution_md}', to_jsonb(c.fr)),
		'{0,translations,en,solution_md}', to_jsonb(c.en)) end
  from _7d_corrections c join public.exercises e on e.slug = c.slug
 where v.exercise_id = e.id and v.number = 1;

update public.exercises e
   set title = t.fr,
       translations = case when t.en is null then e.translations
	else jsonb_build_object('en', jsonb_build_object('title', t.en)) end
  from _7d_titres t where e.slug = t.slug;

update public.exercises e set category = c.apres from _7d_categories c where e.slug = c.slug;

update public.exercises set format = 'mcq' where slug = 'calcul-usmurgdr';

insert into public.resource_tags (resource_kind, resource_id, tag_id)
select 'exercise', e.id, t.id
  from public.exercises e join public.tags t on t.slug = 'python'
 where e.slug = any(array[
	'fonction-exponentielle-93x65ada', 'fonctions-trigonometriques-mnnd57gm', 'nombres-jnedqj4z',
	'probabilites-trnxbxuz', 'suites-d7gcpbqh', 'suites-hjhk692s',
	'variables-aleatoires-ahtn9c2s', 'variables-aleatoires-b8ykh8r4', 'variables-aleatoires-qjwvsfvs',
	'variables-aleatoires-spt436dt'
])
on conflict do nothing;

drop table _7d_corrections;
drop table _7d_titres;
drop table _7d_categories;
