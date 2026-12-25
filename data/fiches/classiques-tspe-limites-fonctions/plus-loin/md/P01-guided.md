Très loin de l'origine, certaines courbes ressemblent à une droite qui n'est ni horizontale ni verticale. On cherche comment trouver cette droite, et comment savoir qu'il n'y en a pas.

**Définition.** Soit ~a~ et ~b~ deux réels. La droite d'équation ~y=ax+b~ est **asymptote** à la courbe d'une fonction ~u~ en $+\infty$ lorsque :

$$\lim\limits_{x \to +\infty} \left(u(x)-(ax+b)\right)=0$$

On définit de même une asymptote en $-\infty$. Si $a\neq0$, l'asymptote est dite **oblique** ; si ~a=0~, on retrouve l'asymptote horizontale.

Le nombre ~u(x)-(ax+b)~ est l'**écart vertical** entre la courbe et la droite, à l'abscisse ~x~. S'il est positif, la courbe est au-dessus de la droite ; s'il est négatif, elle est au-dessous.

**Un exemple traité.** Soit ~p~ la fonction définie pour $x\neq0$ par $p(x)=x-3+\dfrac{1}{x}$. L'écart entre la courbe de ~p~ et la droite d'équation ~y=x-3~ est :

$$p(x)-(x-3)=\dfrac{1}{x}$$

Il tend vers ~0~ en $+\infty$ et en $-\infty$ : la droite d'équation ~y=x-3~ est asymptote oblique à la courbe des deux côtés. La courbe est au-dessus de la droite pour ~x>0~, au-dessous pour ~x<0~. À l'abscisse ~100~, l'écart n'est déjà plus que de ~0.01~.

1. **Une fonction avec un quotient.** Pour $x\neq-1$, on pose $f(x)=\dfrac{2x^2+3x-1}{x+1}$.
   a. Démontrer que, pour tout $x\neq-1$ :

      $$f(x)=2x+1-\dfrac{2}{x+1}$$

   b. En déduire que la courbe de ~f~ a la même asymptote oblique en $+\infty$ et en $-\infty$. Donner son équation.
   c. Étudier la position de la courbe par rapport à cette asymptote.
   d. Déterminer les limites de ~f~ en ~-1~, à droite puis à gauche. Interpréter graphiquement.
2. **Trouver la droite quand on ne la connaît pas.** Soit ~u~ une fonction définie sur un intervalle $[c\,;+\infty[$, avec ~c>0~, et soit ~a~ et ~b~ deux réels. On pose ~d(x)=u(x)-(ax+b)~.
   a. On suppose que la droite d'équation ~y=ax+b~ est asymptote à la courbe de ~u~ en $+\infty$. Vérifier que, pour tout $x\geqslant c$ :

      $$\dfrac{u(x)}{x}=a+\dfrac{b}{x}+\dfrac{d(x)}{x}$$

      En déduire la limite de $\dfrac{u(x)}{x}$, puis celle de ~u(x)-ax~, en $+\infty$.
   b. Réciproquement, on suppose que $\dfrac{u(x)}{x}$ tend vers ~a~ et que ~u(x)-ax~ tend vers ~b~ en $+\infty$. Démontrer que la droite d'équation ~y=ax+b~ est asymptote à la courbe de ~u~ en $+\infty$.

   On a ainsi démontré un **critère**, valable aussi en $-\infty$ : on cherche d'abord la limite ~a~ de $\dfrac{u(x)}{x}$, puis la limite ~b~ de ~u(x)-ax~. Si l'une de ces deux limites n'existe pas ou est infinie, la courbe n'a pas d'asymptote d'équation ~y=ax+b~.

   Sur l'exemple traité, $\dfrac{p(x)}{x}=1-\dfrac{3}{x}+\dfrac{1}{x^2}$ tend vers ~1~, puis $p(x)-x=-3+\dfrac{1}{x}$ tend vers ~-3~ : on retrouve la droite d'équation ~y=x-3~.
3. **Une fonction avec une racine carrée.** On pose $g(x)=\sqrt{x^2+4x+5}$.
   a. Vérifier que ~x^2+4x+5=(x+2)^2+1~. En déduire que ~g~ est définie sur $\mathbb{R}$.
   b. Démontrer que, pour tout ~x>0~ :

      $$\dfrac{g(x)}{x}=\sqrt{1+\dfrac{4}{x}+\dfrac{5}{x^2}}$$

      En déduire la limite de $\dfrac{g(x)}{x}$ en $+\infty$.
   c. Quelle forme indéterminée rencontre-t-on pour la limite de ~g(x)-x~ en $+\infty$ ? En multipliant et en divisant par l'expression conjuguée ~g(x)+x~, démontrer que, pour tout ~x>0~ :

      $$g(x)-x=\dfrac{4x+5}{g(x)+x}$$

   d. En divisant le numérateur et le dénominateur par ~x~, déterminer la limite de ~g(x)-x~ en $+\infty$. Donner l'asymptote à la courbe de ~g~ en $+\infty$.
   e. Pour ~x<0~, on a $\sqrt{x^2}=-x$. En reprenant la même méthode, avec cette fois ~g(x)+x~, déterminer l'asymptote à la courbe de ~g~ en $-\infty$.
   f. Calculer ~(g(x))^2-(x+2)^2~. En déduire que ~g(x)>|x+2|~ pour tout réel ~x~, puis la position de la courbe par rapport à ses deux asymptotes.
4. **Quand il n'y a pas d'asymptote.** Démontrer que les courbes de ces trois fonctions n'ont pas d'asymptote en $+\infty$.
   a. La fonction carré.
   b. La fonction ~h~ définie sur $[0\,;+\infty[$ par $h(x)=x+\sqrt{x}$.
   c. La fonction ~k~ définie sur $\mathbb{R}$ par $k(x)=x+\sin(x)$. On pourra calculer ~k(x)-x~ pour $x=n\pi$, puis pour $x=\dfrac{\pi}{2}+2n\pi$, où ~n~ est un entier naturel.
5. **Bilan.** On appelle **branche infinie** d'une courbe une partie de cette courbe qui s'éloigne indéfiniment de l'origine. Écrire une méthode qui permet de décider si une courbe a une asymptote en $+\infty$ et de trouver son équation. Illustrer chaque cas par une fonction de l'exercice.
