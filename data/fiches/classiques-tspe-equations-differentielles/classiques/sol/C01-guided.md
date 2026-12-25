L'idée : traduire une propriété des tangentes par une équation différentielle, puis la résoudre.

1.
   a. La tangente en ~M~ a pour équation $y=f'(a)(x-a)+f(a)$.
   b. Le point ~T~ est sur la tangente et son ordonnée est nulle. Son abscisse vérifie donc $f'(a)(x-a)+f(a)=0$. Comme $f'(a)\neq0$ :

      $$x=a-\dfrac{f(a)}{f'(a)}$$

      Les points ~T~ et ~H~ sont sur l'axe des abscisses, et ~H~ a pour abscisse ~a~. Comme ~f(a)>0~ et $f'(a)>0$, le point ~T~ est à gauche de ~H~. La distance est donc **$TH=\dfrac{f(a)}{f'(a)}$**.

2.
   a. La condition ~TH=2~ s'écrit $\dfrac{f(a)}{f'(a)}=2$, c'est-à-dire $f'(a)=\dfrac{1}{2}f(a)$. Elle est vraie pour tout réel ~a~ : **~f~ est solution de $y'=\dfrac{1}{2}y$ sur $\mathbb{R}$**.
   b. Les solutions de $y'=\dfrac{1}{2}y$ sont les fonctions $x\mapsto Ce^{x/2}$, où ~C~ est un réel. La fonction ~f~ doit être strictement positive, donc ~C>0~.

      Réciproquement, si ~C>0~, la fonction ~f~ définie par $f(x)=Ce^{x/2}$ vérifie ~f(x)>0~, $f'(x)=\dfrac{1}{2}f(x)>0$ et donc $TH=\dfrac{f(a)}{f'(a)}=2$ pour tout réel ~a~.

      **Les fonctions qui conviennent sont les fonctions $x\mapsto Ce^{x/2}$, avec ~C>0~.** La condition ~f(0)=1~ donne ~C=1~ : **$f(x)=e^{x/2}$**.

3.
   a. On a $f'(x)=\dfrac{1}{2}e^{x/2}$.

      Au point d'abscisse ~0~ : ~f(0)=1~ et $f'(0)=\dfrac{1}{2}$. La tangente a pour équation **$y=\dfrac{1}{2}x+1$**. Elle coupe l'axe des abscisses au point $(-2\,;0)$.

      Au point d'abscisse ~2~ : ~f(2)=e~ et $f'(2)=\dfrac{e}{2}$. La tangente a pour équation $y=\dfrac{e}{2}(x-2)+e$, c'est-à-dire **$y=\dfrac{e}{2}x$**. Elle passe par l'origine du repère.

      Dans les deux cas, on a bien reculé de ~2~ à partir de l'abscisse du point.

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

      En bleu, la courbe de ~f~ ; en orange, la tangente en ~A~ ; en vert, la tangente en ~B~.
   b. On trace la perpendiculaire à l'axe des abscisses passant par ~M~ : elle le coupe en ~H~. **À partir de ~H~, on recule de ~2~ unités sur l'axe des abscisses : on obtient ~T~. La tangente est la droite $(MT)$.**
   c. Pour tout réel ~x~ :

      $$\begin{align*} f(x+2\ln 2) &= e^{x/2+\ln 2} \\ &= e^{x/2}\times e^{\ln 2} \\ &= 2f(x) \end{align*}$$

      **Chaque fois que l'abscisse augmente de $2\ln 2\approx1.39$, l'ordonnée double**, quel que soit le point de départ.

4.
   a. Le calcul de la question 1) b) reste valable, car $f'(a)\neq0$ : l'abscisse de ~T~ est $a-\dfrac{f(a)}{f'(a)}$. Mais ici $\dfrac{f(a)}{f'(a)}<0$, donc cette abscisse est plus grande que ~a~. **Le point ~T~ est à droite de ~H~ et $TH=-\dfrac{f(a)}{f'(a)}$.**
   b. La condition ~TH=2~, pour tout réel ~a~, s'écrit $f'(a)=-\dfrac{1}{2}f(a)$ : ~f~ est solution de $y'=-\dfrac{1}{2}y$. Il existe donc un réel ~C~ tel que $f(x)=Ce^{-x/2}$ pour tout réel ~x~, et ~C>0~ car ~f~ est strictement positive.

      Réciproquement, si ~C>0~, on a ~f(x)>0~ et $f'(x)=-\dfrac{1}{2}f(x)<0$, donc ~TH=2~. **Ce sont les fonctions $x\mapsto Ce^{-x/2}$, avec ~C>0~.**

5.
   a. Au point d'abscisse ~x~, l'ordonnée est ~y=g(x)~ et la pente de la tangente est $g'(x)$. La propriété s'écrit $g'(x)=\dfrac{1}{2}(x-g(x))$, donc $g'(x)=-\dfrac{1}{2}g(x)+\dfrac{1}{2}x$ pour tout réel ~x~. **C'est bien l'équation $y'=-\dfrac{1}{2}y+\dfrac{1}{2}x$.**
   b. La fonction $x\mapsto x-2$ a pour dérivée la fonction constante ~1~. D'autre part :

      $$-\dfrac{1}{2}(x-2)+\dfrac{1}{2}x=1$$

      Les deux membres sont égaux pour tout réel ~x~ : **cette fonction est une solution**.
   c. Les solutions sont les sommes de cette solution particulière et des solutions de $y'=-\dfrac{1}{2}y$, qui sont les fonctions $x\mapsto Ce^{-x/2}$. **Les fonctions qui conviennent sont donc les fonctions $x\mapsto x-2+Ce^{-x/2}$, où ~C~ est un réel.**

      La courbe passe par l'origine si et seulement si ~g(0)=0~, c'est-à-dire ~-2+C=0~, donc ~C=2~ : **$g(x)=x-2+2e^{-x/2}$**.

6.
   a. Pour tout réel ~x~, $g'(x)=1-e^{-x/2}$. La fonction exponentielle est strictement croissante et ~e^0=1~, donc :

      $$\begin{align*} g'(x)>0 &\iff e^{-x/2}<1 \\ &\iff -\dfrac{x}{2}<0 \\ &\iff x>0 \end{align*}$$

      De même, $g'(x)<0$ pour ~x<0~, et $g'(0)=0$. **La fonction ~g~ est strictement décroissante sur $]-\infty\,;0]$ et strictement croissante sur $[0\,;+\infty[$. Son minimum est ~0~, atteint en ~0~.**
   b. On a $g(x)-(x-2)=2e^{-x/2}$. Quand ~x~ tend vers $+\infty$, $-\dfrac{x}{2}$ tend vers $-\infty$, donc $e^{-x/2}$ tend vers ~0~ :

      $$\lim\limits_{x \to +\infty} \left(g(x)-(x-2)\right)=0$$

      De plus, cet écart est strictement positif. **La courbe reste au-dessus de la droite d'équation ~y=x-2~ et s'en rapproche autant qu'on veut quand ~x~ tend vers $+\infty$.**
   c. On place le minimum à l'origine, où la tangente est horizontale, puis on se laisse guider par la droite.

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
