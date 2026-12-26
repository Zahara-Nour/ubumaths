On vérifie d'abord que des fonctions connues conviennent. Puis une quantité constante, ~E~, prouve qu'il n'y a pas d'autre solution.

1.
   a. Soit $f(t)=\cos(\omega t)$ et $g(t)=\sin(\omega t)$. On dérive deux fois avec les rappels :

      $$f'(t)=-\omega\sin(\omega t)$$

      $$f''(t)=-\omega^2\cos(\omega t)=-\omega^2f(t)$$

      $$g'(t)=\omega\cos(\omega t)$$

      $$g''(t)=-\omega^2\sin(\omega t)=-\omega^2g(t)$$

      Donc $f''+\omega^2f=0$ et $g''+\omega^2g=0$ : **les deux fonctions sont solutions**.

   b. Soit $h(t)=A\cos(\omega t)+B\sin(\omega t)$, c'est-à-dire $h=Af+Bg$. Alors $h''=Af''+Bg''$, et :

      $$\begin{align*} h''+\omega^2h &= A(f''+\omega^2f)+B(g''+\omega^2g) \\ &= A\times0+B\times0 \\ &= 0 \end{align*}$$

      La fonction ~h~ est donc **solution**, quels que soient les réels ~A~ et ~B~.

2.
   a. La fonction ~y~ est deux fois dérivable, donc ~E~ est dérivable. La dérivée de $(y')^2$ est $2y'y''$ et celle de $y^2$ est $2yy'$ :

      $$\begin{align*} E' &= 2y'y''+2\omega^2yy' \\ &= 2y'(y''+\omega^2y) \end{align*}$$

      Comme ~y~ est solution, $y''+\omega^2y=0$, donc $E'(t)=0$ pour tout réel ~t~. **La fonction ~E~ est constante sur $\mathbb{R}$.**

   b. Comme ~E~ est constante, elle garde sa valeur de départ. Pour tout réel ~t~ :

      $$E(t)=E(0)=0^2+\omega^2\times0^2=0$$

      Ainsi $\left(y'(t)\right)^2+\omega^2\left(y(t)\right)^2=0$. Une somme de deux nombres positifs ou nuls n'est nulle que si les deux sont nuls. Donc $\omega^2\left(y(t)\right)^2=0$ et, comme $\omega\neq0$, $y(t)=0$. **La fonction ~y~ est nulle.**

      Pour le ressort : une masse placée à l'équilibre sans vitesse y reste.

3.
   a. D'après la question 1) b), avec $A=-y(0)$ et $B=-\dfrac{y'(0)}{\omega}$, la fonction $h=A f+B g$ est solution. Or ~u=y+h~, donc :

      $$\begin{align*} u''+\omega^2u &= (y''+\omega^2y)+(h''+\omega^2h) \\ &= 0 \end{align*}$$

      La fonction ~u~ est **solution**. Comme $\cos(0)=1$ et $\sin(0)=0$ :

      $$u(0)=y(0)-y(0)=0$$

      Pour tout réel ~t~ :

      $$u'(t)=y'(t)+\omega y(0)\sin(\omega t)-y'(0)\cos(\omega t)$$

      Donc **$u'(0)=y'(0)-y'(0)=0$**.

   b. La fonction ~u~ est une solution avec $u(0)=0$ et $u'(0)=0$. D'après la question 2) b), elle est nulle. Donc, pour tout réel ~t~ :

      $$y(t)=y(0)\cos(\omega t)+\dfrac{y'(0)}{\omega}\sin(\omega t)$$

      Toute solution est donc de la forme trouvée à la question 1) b), et toutes les fonctions de cette forme sont solutions. **Les solutions sont les fonctions $t\mapsto A\cos(\omega t)+B\sin(\omega t)$, où ~A~ et ~B~ sont deux réels.**

      Dans l'expression ci-dessus, tout est connu dès que $y(0)$ et $y'(0)$ le sont : la position et la vitesse de départ fixent donc une seule solution.

4.
   a. On a $\omega=\sqrt{\dfrac{20}{0.2}}=\sqrt{100}=10$. Avec $y(0)=3$ et $y'(0)=40$, la question 3) b) donne $\dfrac{y'(0)}{\omega}=\dfrac{40}{10}=4$ et :

      $$\mathbf{y(t)=3\cos(10t)+4\sin(10t)}$$

   b. La fonction ~E~ est constante, donc, pour tout réel ~t~ :

      $$\begin{align*} E(t) &= E(0) \\ &= 40^2+100\times3^2 \\ &= 2500 \end{align*}$$

      Or $\left(y'(t)\right)^2\geqslant0$, donc $100\left(y(t)\right)^2\leqslant2500$, puis $\left(y(t)\right)^2\leqslant25$. Ainsi **$-5\leqslant y(t)\leqslant5$**.

   c. On calcule $\left(\dfrac{3}{5}\right)^2+\left(\dfrac{4}{5}\right)^2=\dfrac{9+16}{25}=1$. Le point de coordonnées $\left(\dfrac{3}{5}\,;\dfrac{4}{5}\right)$ est donc sur le cercle trigonométrique : c'est le point associé à un réel ~c~, et **$\cos(c)=\dfrac{3}{5}$, $\sin(c)=\dfrac{4}{5}$**.

      On utilise la formule rappelée avec ~a=10t~ et ~b=c~ :

      $$\begin{align*} &5\cos(10t-c) \\ &= 5\cos(10t)\times\dfrac{3}{5}+5\sin(10t)\times\dfrac{4}{5} \\ &= 3\cos(10t)+4\sin(10t) \\ &= y(t) \end{align*}$$

   d. L'écart vaut ~5~ quand $\cos(10t-c)=1$, c'est-à-dire quand $10t-c=2n\pi$, où ~n~ est un entier relatif :

      $$t=\dfrac{c+2n\pi}{10}$$

      Comme $0<c<\dfrac{\pi}{2}$, ce nombre est négatif si $n\leqslant-1$ et positif si $n\geqslant0$. La première fois correspond à ~n=0~ : **$t=\dfrac{c}{10}\approx0.093$ s**. L'écart maximal, ~5~ cm, est donc bien atteint : c'est l'**amplitude** du mouvement.

      ```courbe
      x: 0 ; 1.35
      y: -6 ; 6
      grille: 0.2 ; 1
      f(x) = 3*cos(10*x)+4*sin(10*x)   bleu
      g(x) = 5   orange pointillé
      h(x) = -5   orange pointillé
      points: M(0.0927 ; 5)
      axes: x = t (s) ; y = y (cm)
      taille: grande
      description: La courbe de y oscille régulièrement entre les droites horizontales d'ordonnées 5 et -5. Elle part de l'ordonnée 3, monte, et touche la droite d'ordonnée 5 pour la première fois au point M, d'abscisse 0.093 environ.
      ```

5.
   a. D'après la question 3) b), $y(t)=A\cos(\omega t)+B\sin(\omega t)$, où ~A~ et ~B~ sont deux réels. Or :

      $$\omega(t+T)=\omega t+\omega\times\dfrac{2\pi}{\omega}=\omega t+2\pi$$

      Les fonctions cosinus et sinus sont périodiques de période $2\pi$, donc $\cos(\omega(t+T))=\cos(\omega t)$ et $\sin(\omega(t+T))=\sin(\omega t)$. Ainsi **$y(t+T)=y(t)$**.

   b. Ici $\omega=10$, donc **$T=\dfrac{2\pi}{10}=\dfrac{\pi}{5}\approx0.63$ s**. Ce nombre ne dépend que de $\omega$, donc de la masse et du ressort. Il **ne change pas** si on modifie la position ou la vitesse de départ : une grande oscillation dure autant qu'une petite.

   c. La masse devient ~4m~. Le nouveau coefficient est :

      $$\sqrt{\dfrac{k}{4m}}=\dfrac{1}{2}\sqrt{\dfrac{k}{m}}=\dfrac{\omega}{2}$$

      La nouvelle période est $\dfrac{2\pi}{\omega/2}=2\times\dfrac{2\pi}{\omega}=2T$ : **la période est doublée**. Ici, elle passe à $\dfrac{2\pi}{5}\approx1.26$ s.
