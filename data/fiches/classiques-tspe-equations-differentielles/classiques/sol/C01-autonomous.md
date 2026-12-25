L'idée : traduire une propriété des tangentes par une équation différentielle, puis la résoudre.

1. La tangente en ~M~ a pour équation $y=f'(a)(x-a)+f(a)$. Le point ~T~ est sur la tangente et son ordonnée est nulle. Comme $f'(a)\neq0$, son abscisse est :

   $$x=a-\dfrac{f(a)}{f'(a)}$$

   Le point ~H~ a pour abscisse ~a~. Comme ~f(a)>0~ et $f'(a)>0$, le point ~T~ est à gauche de ~H~ et $TH=\dfrac{f(a)}{f'(a)}$.

   La condition ~TH=2~, pour tout réel ~a~, s'écrit donc $f'(a)=\dfrac{1}{2}f(a)$ : ~f~ est solution de $y'=\dfrac{1}{2}y$. Les solutions de cette équation sont les fonctions $x\mapsto Ce^{x/2}$, où ~C~ est un réel. Comme ~f~ est strictement positive, ~C>0~.

   Réciproquement, si ~C>0~ et $f(x)=Ce^{x/2}$, alors ~f(x)>0~ et $f'(x)=\dfrac{1}{2}f(x)>0$, donc ~TH=2~. **Les fonctions qui conviennent sont les fonctions $x\mapsto Ce^{x/2}$, avec ~C>0~.** La condition ~f(0)=1~ donne ~C=1~ : **$f(x)=e^{x/2}$**.

   Pour tracer la tangente en ~M~, on trace la perpendiculaire à l'axe des abscisses passant par ~M~, qui le coupe en ~H~. **On recule de ~2~ unités sur l'axe à partir de ~H~ : on obtient ~T~, et la tangente est la droite $(MT)$.** Deux exemples :

   ```courbe
   x: -3 ; 4
   y: -1 ; 6
   grille: 1 ; 1
   f(x) = e^(x/2)   bleu
   g(x) = 1+x/2   orange pointillé
   h(x) = e*x/2   vert pointillé
   points: A(0 ; 1), B(2 ; e)
   taille: moyenne
   description: La courbe de la fonction exponentielle de x/2, en bleu, et ses tangentes en A, d'abscisse 0, et en B, d'abscisse 2. La première coupe l'axe des abscisses au point (-2 ; 0), la seconde à l'origine.
   ```

   En bleu, la courbe de ~f~ ; en orange, la tangente en ~A~, d'abscisse ~0~ ; en vert, la tangente en ~B~, d'abscisse ~2~, qui passe par l'origine.

2. L'abscisse de ~T~ est encore $a-\dfrac{f(a)}{f'(a)}$, car $f'(a)\neq0$. Mais ici $\dfrac{f(a)}{f'(a)}<0$ : ~T~ est à droite de ~H~ et $TH=-\dfrac{f(a)}{f'(a)}$.

   La condition ~TH=2~, pour tout réel ~a~, s'écrit $f'(a)=-\dfrac{1}{2}f(a)$ : ~f~ est solution de $y'=-\dfrac{1}{2}y$. Il existe donc un réel ~C~ tel que $f(x)=Ce^{-x/2}$, et ~C>0~ car ~f~ est strictement positive.

   Réciproquement, si ~C>0~, on a ~f(x)>0~ et $f'(x)=-\dfrac{1}{2}f(x)<0$, donc ~TH=2~. **Ce sont les fonctions $x\mapsto Ce^{-x/2}$, avec ~C>0~.**

3. Au point d'abscisse ~x~, l'ordonnée est ~g(x)~ et la pente de la tangente est $g'(x)$. La propriété s'écrit, pour tout réel ~x~ :

   $$g'(x)=-\dfrac{1}{2}g(x)+\dfrac{1}{2}x$$

   La fonction $x\mapsto x-2$ a pour dérivée la fonction constante ~1~, et $-\dfrac{1}{2}(x-2)+\dfrac{1}{2}x=1$. **Elle convient.**

   Les solutions de $y'=-\dfrac{1}{2}y+\dfrac{1}{2}x$ sont les sommes de cette solution particulière et des solutions de $y'=-\dfrac{1}{2}y$, qui sont les fonctions $x\mapsto Ce^{-x/2}$. **Les fonctions qui conviennent sont les fonctions $x\mapsto x-2+Ce^{-x/2}$, où ~C~ est un réel.**

   La courbe passe par l'origine si et seulement si ~g(0)=0~, c'est-à-dire ~-2+C=0~, donc ~C=2~ : **$g(x)=x-2+2e^{-x/2}$**.

4. Pour tout réel ~x~, $g'(x)=1-e^{-x/2}$. La fonction exponentielle est strictement croissante et ~e^0=1~, donc :

   $$\begin{align*} g'(x)>0 &\iff e^{-x/2}<1 \\ &\iff -\dfrac{x}{2}<0 \\ &\iff x>0 \end{align*}$$

   De même, $g'(x)<0$ pour ~x<0~, et $g'(0)=0$. **La fonction ~g~ est strictement décroissante sur $]-\infty\,;0]$ et strictement croissante sur $[0\,;+\infty[$. Son minimum est ~0~, atteint en ~0~.**

   On a $g(x)-(x-2)=2e^{-x/2}$. Quand ~x~ tend vers $+\infty$, $-\dfrac{x}{2}$ tend vers $-\infty$, donc $e^{-x/2}$ tend vers ~0~ :

   $$\lim\limits_{x \to +\infty} \left(g(x)-(x-2)\right)=0$$

   De plus, cet écart est strictement positif. **La courbe reste au-dessus de la droite d'équation ~y=x-2~ et s'en rapproche autant qu'on veut quand ~x~ tend vers $+\infty$.**

   ```courbe
   x: -2 ; 6
   y: -3 ; 5
   grille: 1 ; 1
   f(x) = x-2+2*e^(-x/2)   bleu
   g(x) = x-2   orange pointillé
   taille: moyenne
   description: La courbe, en bleu, descend jusqu'à l'origine puis remonte ; elle se rapproche de la droite d'équation y = x - 2, en orange pointillé, en restant au-dessus.
   ```

   En bleu, la courbe de ~g~ ; en orange pointillé, la droite d'équation ~y=x-2~.
