Très loin de l'origine, certaines courbes ressemblent à une droite qui n'est ni horizontale ni verticale. On cherche comment trouver cette droite, et comment savoir qu'il n'y en a pas.

**Définition.** Soit ~a~ et ~b~ deux réels. La droite d'équation ~y=ax+b~ est **asymptote** à la courbe d'une fonction ~u~ en $+\infty$ lorsque l'écart vertical entre la courbe et la droite tend vers ~0~ :

$$\lim\limits_{x \to +\infty} \left(u(x)-(ax+b)\right)=0$$

On définit de même une asymptote en $-\infty$. Si $a\neq0$, l'asymptote est dite **oblique**. La courbe est au-dessus de la droite quand l'écart est positif, au-dessous quand il est négatif.

**Critère (admis).** La droite d'équation ~y=ax+b~ est asymptote à la courbe de ~u~ en $+\infty$ si, et seulement si, ces deux conditions sont réunies :

- $\dfrac{u(x)}{x}$ tend vers ~a~ en $+\infty$ ;
- ~u(x)-ax~ tend vers ~b~ en $+\infty$.

Le critère est le même en $-\infty$. On cherche donc d'abord ~a~, puis ~b~. Si l'une des deux limites n'existe pas ou est infinie, la courbe n'a pas d'asymptote d'équation ~y=ax+b~.

**Un exemple traité.** Soit ~p~ la fonction définie pour $x\neq0$ par $p(x)=x-3+\dfrac{1}{x}$.

- Le quotient $\dfrac{p(x)}{x}=1-\dfrac{3}{x}+\dfrac{1}{x^2}$ tend vers ~1~ en $+\infty$ : on prend ~a=1~.
- La différence $p(x)-x=-3+\dfrac{1}{x}$ tend vers ~-3~ : on prend ~b=-3~.

La droite d'équation ~y=x-3~ est donc asymptote à la courbe de ~p~ en $+\infty$. L'écart est $p(x)-(x-3)=\dfrac{1}{x}$ : pour ~x>0~, la courbe est au-dessus de la droite.

1. Pour $x\neq-1$, on pose $f(x)=\dfrac{2x^2+3x-1}{x+1}$. Trouver trois réels ~a~, ~b~ et ~c~ tels que, pour tout $x\neq-1$ :

   $$f(x)=ax+b+\dfrac{c}{x+1}$$

   En déduire toutes les asymptotes de la courbe de ~f~, puis la position de la courbe par rapport à son asymptote oblique.
2. On pose $g(x)=\sqrt{x^2+4x+5}$. Démontrer que ~g~ est définie sur $\mathbb{R}$. Déterminer l'asymptote à sa courbe en $+\infty$, puis en $-\infty$, et la position de la courbe par rapport à chacune.

   On pourra utiliser une expression conjuguée, et se rappeler que $\sqrt{x^2}=-x$ lorsque ~x<0~.
3. Pour $x\geqslant0$, on pose $h(x)=x+\sqrt{x}$. La courbe de ~h~ admet-elle une asymptote en $+\infty$ ? Que montre cet exemple sur le critère ?
