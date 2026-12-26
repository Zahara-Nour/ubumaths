On vérifie d'abord que des fonctions connues conviennent. Puis une quantité constante, ~E~, prouve qu'il n'y a pas d'autre solution.

1. Soit $h(t)=A\cos(\omega t)+B\sin(\omega t)$. On dérive deux fois avec les rappels :

   $$h'(t)=-A\omega\sin(\omega t)+B\omega\cos(\omega t)$$

   $$\begin{align*} h''(t) &= -A\omega^2\cos(\omega t)-B\omega^2\sin(\omega t) \\ &= -\omega^2h(t) \end{align*}$$

   Donc $h''(t)+\omega^2h(t)=0$ pour tout réel ~t~ : la fonction ~h~ est **solution**.

2.
   a. La fonction ~y~ est deux fois dérivable, donc ~E~ est dérivable. La dérivée de $(y')^2$ est $2y'y''$ et celle de $y^2$ est $2yy'$ :

      $$\begin{align*} E' &= 2y'y''+2\omega^2yy' \\ &= 2y'(y''+\omega^2y) \\ &= 0 \end{align*}$$

      car ~y~ est solution. **La fonction ~E~ est donc constante sur $\mathbb{R}$.**

      Si $y(0)=0$ et $y'(0)=0$, alors $E(0)=0$, donc $E(t)=0$ pour tout réel ~t~ :

      $$\left(y'(t)\right)^2+\omega^2\left(y(t)\right)^2=0$$

      Une somme de deux nombres positifs ou nuls n'est nulle que si les deux sont nuls. Comme $\omega\neq0$, on obtient $y(t)=0$ : **~y~ est la fonction nulle**.

   b. **La fonction ~u~ est solution.** Posons $h(t)=y(0)\cos(\omega t)+\dfrac{y'(0)}{\omega}\sin(\omega t)$. D'après la question 1), ~h~ est solution. Or ~u=y-h~, donc :

      $$\begin{align*} u''+\omega^2u &= (y''+\omega^2y)-(h''+\omega^2h) \\ &= 0 \end{align*}$$

      **Ses valeurs de départ sont nulles.** D'abord $u(0)=y(0)-y(0)=0$. Ensuite :

      $$u'(t)=y'(t)+\omega y(0)\sin(\omega t)-y'(0)\cos(\omega t)$$

      donc $u'(0)=y'(0)-y'(0)=0$.

      **Conclusion.** D'après la question a), ~u~ est la fonction nulle. Pour tout réel ~t~ :

      $$y(t)=y(0)\cos(\omega t)+\dfrac{y'(0)}{\omega}\sin(\omega t)$$

      Toute solution est donc de la forme étudiée à la question 1), et toutes les fonctions de cette forme sont solutions. **Les solutions sont les fonctions $t\mapsto A\cos(\omega t)+B\sin(\omega t)$, où ~A~ et ~B~ sont deux réels.**

3.
   a. On a $\omega=\sqrt{\dfrac{20}{0.2}}=\sqrt{100}=10$. Avec $y(0)=3$ et $\dfrac{y'(0)}{\omega}=\dfrac{40}{10}=4$ :

      $$\mathbf{y(t)=3\cos(10t)+4\sin(10t)}$$

   b. D'après la formule rappelée :

      $$\begin{align*} &R\cos(10t-c) \\ &= R\cos(c)\cos(10t)+R\sin(c)\sin(10t) \end{align*}$$

      Il suffit donc que $R\cos(c)=3$ et $R\sin(c)=4$. En ajoutant les carrés, comme $\cos^2(c)+\sin^2(c)=1$, on obtient $R^2=3^2+4^2=25$, donc ~R=5~. Il reste à trouver ~c~ tel que $\cos(c)=\dfrac{3}{5}$ et $\sin(c)=\dfrac{4}{5}$.

      Un tel réel existe : comme $\left(\dfrac{3}{5}\right)^2+\left(\dfrac{4}{5}\right)^2=1$, le point $\left(\dfrac{3}{5}\,;\dfrac{4}{5}\right)$ est sur le cercle trigonométrique. On choisit ~c~ entre ~0~ et $\dfrac{\pi}{2}$ ; la calculatrice donne $c\approx0.927$.

      Ainsi **$y(t)=5\cos(10t-c)$, avec $\cos(c)=\dfrac{3}{5}$, $\sin(c)=\dfrac{4}{5}$ et $c\approx0.927$**.

   c. Un cosinus est compris entre ~-1~ et ~1~, donc $-5\leqslant y(t)\leqslant5$. L'écart vaut ~5~ quand $\cos(10t-c)=1$, c'est-à-dire quand $10t-c=2n\pi$, où ~n~ est un entier relatif :

      $$t=\dfrac{c+2n\pi}{10}$$

      Comme $0<c<\dfrac{\pi}{2}$, ce nombre est négatif si $n\leqslant-1$ et positif si $n\geqslant0$. L'écart maximal, **~5~ cm**, est donc atteint pour la première fois pour ~n=0~, à l'instant **$\dfrac{c}{10}\approx0.093$ s**.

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

4. **Toutes les solutions.** Posons $T=\dfrac{2\pi}{\omega}$. Soit $y(t)=A\cos(\omega t)+B\sin(\omega t)$ une solution. On a :

   $$\omega(t+T)=\omega t+2\pi$$

   Les fonctions cosinus et sinus sont périodiques de période $2\pi$, donc **$y(t+T)=y(t)$** pour tout réel ~t~.

   **Ce ressort.** Avec $\omega=10$, **$T=\dfrac{2\pi}{10}=\dfrac{\pi}{5}\approx0.63$ s**. Ce nombre ne dépend que de $\omega$, donc de la masse et du ressort : il **ne dépend pas** de la position ni de la vitesse de départ.

   **Une masse quatre fois plus grande.** Le coefficient $\omega$ devient :

   $$\sqrt{\dfrac{k}{4m}}=\dfrac{1}{2}\sqrt{\dfrac{k}{m}}=\dfrac{\omega}{2}$$

   La période devient $\dfrac{2\pi}{\omega/2}=2T$ : elle est **doublée**. Ici, elle passe à $\dfrac{2\pi}{5}\approx1.26$ s.
