-- ============================================================================
-- Trois annales du bac corrigées (annales-bac, écarts validés par David le 2026-12-23)
-- ============================================================================
--
-- `bac-4brapqpg` (Asie 2025) : programme de l'énoncé (division par n oubliée), hérédité, S₂, S₃₉.
-- `bac-kjd4ypz6` (Amérique du Nord 2021) : « Un biologiste », u₁₁, tableau de variations demandé.
-- `bac-bqsrzwav` (Métropole 2025) : correction de la question B.3 remise dans l'ordre (a, b, c),
--   point d'inflexion et position de la courbe par rapport à la tangente ajoutés.
--
-- QUESTION D'ACCÈS — qui pourra lire quoi, qu'il ne pouvait pas lire avant ?
--   Personne : seuls des passages du texte changent, aucune règle ni aucun droit. Aucune donnée d'élève.
--
-- Chaque passage doit figurer une seule fois dans le texte actuel, sinon tout s'arrête (texte
-- retouché depuis le relevé). Exercice absent (base locale, CI) : ignoré.
-- Prouvée par tests/integration/annales-corrections.test.ts.
--
-- Rollback : remet les passages d'avant (d'un seul envoi, entre `begin;` et `commit;`).
-- ROLLBACK:BEGIN
-- create temp table _rb_corrections (rang int generated always as identity, slug text, champ text, avant text, apres text);
-- 
-- insert into _rb_corrections (slug, champ, avant, apres) values
-- 	('bac-4brapqpg', 'statement_md',
-- 	$fix$s = 10 - 40/n + (40*0.8**n)
-- $fix$,
-- 	$fix$s = 10 - 40/n + (40*0.8**n)/n
-- $fix$),
-- 	('bac-4brapqpg', 'solution_md',
-- 	$fix$& =10-8\times0.8\times0.8^{n}\quad$fix$,
-- 	$fix$& =10-8\times0.8^{n}\quad$fix$),
-- 	('bac-4brapqpg', 'solution_md',
-- 	$fix$$S_2=\dfrac{u_1 + u_2}{n}=\dfrac{2+1.6}{2}=1.8$$fix$,
-- 	$fix$$S_2=\dfrac{u_1 + u_2}{2}=\dfrac{2+3.6}{2}=2.8$$fix$),
-- 	('bac-4brapqpg', 'solution_md',
-- 	$fix$$S_{39} \approx 9,97$$fix$,
-- 	$fix$$S_{39} \approx 8,97$$fix$),
-- 	('bac-kjd4ypz6', 'statement_md',
-- 	$fix$Une biologiste s'intéresse$fix$,
-- 	$fix$Un biologiste s'intéresse$fix$),
-- 	('bac-kjd4ypz6', 'solution_md',
-- 	$fix$Sur $[0;1]$, ~f'(x)>0~, donc ~f~ est strictement croissante de ~f(0)=0~ à $f(1)=0.75\times0.85=0.6375$.$fix$,
-- 	$fix$Sur $[0;1]$, ~f'(x)>0~, donc ~f~ est strictement croissante de ~f(0)=0~ à $f(1)=0.75\times0.85=0.6375$.
-- 
--    ```variation
--    variable: x
--    domain: 0, 1
-- 
--    sign: f'(x)
--      0,1: +
-- 
--    variation: f(x)
--      0: 0, bottom
--      1: 0.6375, top
--    ```$fix$),
-- 	('bac-kjd4ypz6', 'solution_md',
-- 	$fix$$u_{10}\approx0.019$$fix$,
-- 	$fix$$u_{11}\approx0.019$$fix$),
-- 	('bac-bqsrzwav', 'solution_md',
-- 	$fix$3. ~f'(x)=2(ln(x))^2+ln(x)-1~. ~f~ est dérivable comme produit de sommes de fonctions dérivables sur $]0~;~+ \infty[$ et sur cet intervalle :
-- 4. Pour déterminer la convexité de ~f~, déterminons le signe de ~f''(x)~.
-- 5. La fonction ~f~ est convexe sur l'intervalle $\left[ \exponentialE^{-\frac{1}{4}}~;~+\infty\right[$ or $\exponentialE^{-\frac{1}{4}} <1$
-- 
--    $$\begin{align}
--    f'(x) &= 2(\ln x)^2 - 3\ln x + 2 + x(4\ln x \times \dfrac 1x - 3\dfrac 1x) \\
--    &=  2(\ln x)^2 - 3\ln x + 2 + 4\ln x - 3 \\
--    &= 2(\ln x)^2 + \ln x - 1
--    \end{align}$$
-- 
--    On sait que ~u~ étant une fonction de ~x~ dérivable $\left(u^n\right)' = n u'u^{n-1}$. Donc pour tout ~x~ appartenant à $]0~;~ +\infty[$:
-- 
--    ~f''(x)=2*2ln(x)*1/x+1/x-0={1/x}(4ln(x)+1)~.
-- 
--    Sur $]0~;~+\infty[$, ~1/x>0~ donc ~f''(x)~ est du signe de ~4ln(x)+1~.
-- 
--    $$\begin{align}4\ln x+1\geqslant0 & \iff\ln x\geqslant-\dfrac{1}{4}\\  & \iff x\geqslant\exponentialE^{-\frac{1}{4}}\end{align}$$
-- 
--    Donc $f''(x) \geqslant 0 \iff x \in \left[\exponentialE^{-\frac{1}{4}}~;~+ \infty\right[$ : la fonction ~f~ est convexe sur cet intervalle.
-- 
--    ```variation
--    variable: x
--    domain: 0, e^{-1/4}, +inf
--    
--    sign: f''(x)
--      0: ||
--      0,e^{-1/4}: -
--      e^{-1/4}: z
--      e^{-1/4},+inf: +
--    ```$fix$,
-- 	$fix$3. Retrouvons d'abord l'expression admise de ~f'(x)~ : ~f~ est dérivable comme produit et somme de fonctions dérivables sur $]0~;~+\infty[$ et, sur cet intervalle :
-- 
--    $$\begin{align}
--    f'(x) &= 2(\ln x)^2 - 3\ln x + 2 + x\left(4\ln x \times \dfrac 1x - 3\times\dfrac 1x\right) \\
--    &=  2(\ln x)^2 - 3\ln x + 2 + 4\ln x - 3 \\
--    &= 2(\ln x)^2 + \ln x - 1
--    \end{align}$$
--    1. On sait que, ~u~ étant une fonction dérivable, $\left(u^n\right)' = n u'u^{n-1}$. Donc pour tout ~x~ appartenant à $]0~;~ +\infty[$ :
-- 
--       ~f''(x)=2*2ln(x)*1/x+1/x-0={1/x}(4ln(x)+1)~.
--    2. Pour déterminer la convexité de ~f~, déterminons le signe de ~f''(x)~.
-- 
--       Sur $]0~;~+\infty[$, ~1/x>0~ donc ~f''(x)~ est du signe de ~4ln(x)+1~.
-- 
--       $$\begin{align}4\ln x+1\geqslant0 & \iff\ln x\geqslant-\dfrac{1}{4}\\  & \iff x\geqslant\exponentialE^{-\frac{1}{4}}\end{align}$$
-- 
--       ```variation
--       variable: x
--       domain: 0, e^{-1/4}, +inf
--       
--       sign: f''(x)
--         0: ||
--         0,e^{-1/4}: -
--         e^{-1/4}: z
--         e^{-1/4},+inf: +
--       ```
-- 
--       La fonction ~f~ est donc concave sur $\left]0~;~\exponentialE^{-\frac{1}{4}}\right]$ et convexe sur $\left[\exponentialE^{-\frac{1}{4}}~;~+\infty\right[$.
-- 
--       ~f''~ s'annule en changeant de signe en $\exponentialE^{-\frac{1}{4}}$ : c'est l'abscisse du point d'inflexion.
--    3. La fonction ~f~ est convexe sur $\left[\exponentialE^{-\frac{1}{4}}~;~+\infty\right[$. Or $\exponentialE^{-\frac{1}{4}}<1$, donc ~f~ est convexe sur $]1~;~+\infty[$.
-- 
--       La courbe d'une fonction convexe est au-dessus de chacune de ses tangentes. Le point $\mathrm{B}$ a pour abscisse $\exponentialE$, qui appartient à $]1~;~+\infty[$, donc $\mathcal{C}_f$ est au-dessus de la tangente $T_{\mathrm{B}}$ sur $]1~;~+\infty[$.$fix$);
-- 
-- do $$
-- declare
-- 	c record;
-- 	v_id uuid;
-- 	v_texte text;
-- begin
-- 	for c in select * from _rb_corrections order by rang loop
-- 		select v.id, v.variations -> 0 ->> c.champ into v_id, v_texte
-- 		  from public.exercise_versions v
-- 		  join public.exercises e on e.id = v.exercise_id
-- 		 where e.slug = c.slug and v.number = 1
-- 		   for update of v;
-- 		-- Exercice absent (base locale, CI) : rien à corriger
-- 		continue when v_id is null;
-- 		if (length(v_texte) - length(replace(v_texte, c.apres, ''))) is distinct from length(c.apres) then
-- 			raise exception 'annale retouchee depuis le releve : % (%, passage %)', c.slug, c.champ, c.rang;
-- 		end if;
-- 		update public.exercise_versions
-- 		   set variations = jsonb_set(variations, array['0', c.champ], to_jsonb(replace(v_texte, c.apres, c.avant)))
-- 		 where id = v_id;
-- 	end loop;
-- end
-- $$;
-- drop table _rb_corrections;
-- ROLLBACK:END

create temp table _corrections (rang int generated always as identity, slug text, champ text, avant text, apres text);

insert into _corrections (slug, champ, avant, apres) values
	('bac-4brapqpg', 'statement_md',
	$fix$s = 10 - 40/n + (40*0.8**n)
$fix$,
	$fix$s = 10 - 40/n + (40*0.8**n)/n
$fix$),
	('bac-4brapqpg', 'solution_md',
	$fix$& =10-8\times0.8\times0.8^{n}\quad$fix$,
	$fix$& =10-8\times0.8^{n}\quad$fix$),
	('bac-4brapqpg', 'solution_md',
	$fix$$S_2=\dfrac{u_1 + u_2}{n}=\dfrac{2+1.6}{2}=1.8$$fix$,
	$fix$$S_2=\dfrac{u_1 + u_2}{2}=\dfrac{2+3.6}{2}=2.8$$fix$),
	('bac-4brapqpg', 'solution_md',
	$fix$$S_{39} \approx 9,97$$fix$,
	$fix$$S_{39} \approx 8,97$$fix$),
	('bac-kjd4ypz6', 'statement_md',
	$fix$Une biologiste s'intéresse$fix$,
	$fix$Un biologiste s'intéresse$fix$),
	('bac-kjd4ypz6', 'solution_md',
	$fix$Sur $[0;1]$, ~f'(x)>0~, donc ~f~ est strictement croissante de ~f(0)=0~ à $f(1)=0.75\times0.85=0.6375$.$fix$,
	$fix$Sur $[0;1]$, ~f'(x)>0~, donc ~f~ est strictement croissante de ~f(0)=0~ à $f(1)=0.75\times0.85=0.6375$.

   ```variation
   variable: x
   domain: 0, 1

   sign: f'(x)
     0,1: +

   variation: f(x)
     0: 0, bottom
     1: 0.6375, top
   ```$fix$),
	('bac-kjd4ypz6', 'solution_md',
	$fix$$u_{10}\approx0.019$$fix$,
	$fix$$u_{11}\approx0.019$$fix$),
	('bac-bqsrzwav', 'solution_md',
	$fix$3. ~f'(x)=2(ln(x))^2+ln(x)-1~. ~f~ est dérivable comme produit de sommes de fonctions dérivables sur $]0~;~+ \infty[$ et sur cet intervalle :
4. Pour déterminer la convexité de ~f~, déterminons le signe de ~f''(x)~.
5. La fonction ~f~ est convexe sur l'intervalle $\left[ \exponentialE^{-\frac{1}{4}}~;~+\infty\right[$ or $\exponentialE^{-\frac{1}{4}} <1$

   $$\begin{align}
   f'(x) &= 2(\ln x)^2 - 3\ln x + 2 + x(4\ln x \times \dfrac 1x - 3\dfrac 1x) \\
   &=  2(\ln x)^2 - 3\ln x + 2 + 4\ln x - 3 \\
   &= 2(\ln x)^2 + \ln x - 1
   \end{align}$$

   On sait que ~u~ étant une fonction de ~x~ dérivable $\left(u^n\right)' = n u'u^{n-1}$. Donc pour tout ~x~ appartenant à $]0~;~ +\infty[$:

   ~f''(x)=2*2ln(x)*1/x+1/x-0={1/x}(4ln(x)+1)~.

   Sur $]0~;~+\infty[$, ~1/x>0~ donc ~f''(x)~ est du signe de ~4ln(x)+1~.

   $$\begin{align}4\ln x+1\geqslant0 & \iff\ln x\geqslant-\dfrac{1}{4}\\  & \iff x\geqslant\exponentialE^{-\frac{1}{4}}\end{align}$$

   Donc $f''(x) \geqslant 0 \iff x \in \left[\exponentialE^{-\frac{1}{4}}~;~+ \infty\right[$ : la fonction ~f~ est convexe sur cet intervalle.

   ```variation
   variable: x
   domain: 0, e^{-1/4}, +inf
   
   sign: f''(x)
     0: ||
     0,e^{-1/4}: -
     e^{-1/4}: z
     e^{-1/4},+inf: +
   ```$fix$,
	$fix$3. Retrouvons d'abord l'expression admise de ~f'(x)~ : ~f~ est dérivable comme produit et somme de fonctions dérivables sur $]0~;~+\infty[$ et, sur cet intervalle :

   $$\begin{align}
   f'(x) &= 2(\ln x)^2 - 3\ln x + 2 + x\left(4\ln x \times \dfrac 1x - 3\times\dfrac 1x\right) \\
   &=  2(\ln x)^2 - 3\ln x + 2 + 4\ln x - 3 \\
   &= 2(\ln x)^2 + \ln x - 1
   \end{align}$$
   1. On sait que, ~u~ étant une fonction dérivable, $\left(u^n\right)' = n u'u^{n-1}$. Donc pour tout ~x~ appartenant à $]0~;~ +\infty[$ :

      ~f''(x)=2*2ln(x)*1/x+1/x-0={1/x}(4ln(x)+1)~.
   2. Pour déterminer la convexité de ~f~, déterminons le signe de ~f''(x)~.

      Sur $]0~;~+\infty[$, ~1/x>0~ donc ~f''(x)~ est du signe de ~4ln(x)+1~.

      $$\begin{align}4\ln x+1\geqslant0 & \iff\ln x\geqslant-\dfrac{1}{4}\\  & \iff x\geqslant\exponentialE^{-\frac{1}{4}}\end{align}$$

      ```variation
      variable: x
      domain: 0, e^{-1/4}, +inf
      
      sign: f''(x)
        0: ||
        0,e^{-1/4}: -
        e^{-1/4}: z
        e^{-1/4},+inf: +
      ```

      La fonction ~f~ est donc concave sur $\left]0~;~\exponentialE^{-\frac{1}{4}}\right]$ et convexe sur $\left[\exponentialE^{-\frac{1}{4}}~;~+\infty\right[$.

      ~f''~ s'annule en changeant de signe en $\exponentialE^{-\frac{1}{4}}$ : c'est l'abscisse du point d'inflexion.
   3. La fonction ~f~ est convexe sur $\left[\exponentialE^{-\frac{1}{4}}~;~+\infty\right[$. Or $\exponentialE^{-\frac{1}{4}}<1$, donc ~f~ est convexe sur $]1~;~+\infty[$.

      La courbe d'une fonction convexe est au-dessus de chacune de ses tangentes. Le point $\mathrm{B}$ a pour abscisse $\exponentialE$, qui appartient à $]1~;~+\infty[$, donc $\mathcal{C}_f$ est au-dessus de la tangente $T_{\mathrm{B}}$ sur $]1~;~+\infty[$.$fix$);

do $$
declare
	c record;
	v_id uuid;
	v_texte text;
begin
	for c in select * from _corrections order by rang loop
		select v.id, v.variations -> 0 ->> c.champ into v_id, v_texte
		  from public.exercise_versions v
		  join public.exercises e on e.id = v.exercise_id
		 where e.slug = c.slug and v.number = 1
		   for update of v;
		-- Exercice absent (base locale, CI) : rien à corriger
		continue when v_id is null;
		if (length(v_texte) - length(replace(v_texte, c.avant, ''))) is distinct from length(c.avant) then
			raise exception 'annale retouchee depuis le releve : % (%, passage %)', c.slug, c.champ, c.rang;
		end if;
		update public.exercise_versions
		   set variations = jsonb_set(variations, array['0', c.champ], to_jsonb(replace(v_texte, c.avant, c.apres)))
		 where id = v_id;
	end loop;
end
$$;
drop table _corrections;
