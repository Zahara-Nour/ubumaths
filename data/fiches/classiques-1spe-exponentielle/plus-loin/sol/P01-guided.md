Une exponentielle est toujours strictement positive : le signe de ~f'~, puis celui de ~f''~, ne dépend que du facteur placé devant elle.

1.
   a. Avec ~u(x)=3x~, on a ~u'(x)=3~. La règle donne la dérivée $x\mapsto3\,\mathrm{e}^{3x}$. C'est bien la formule du cours, $x\mapsto a\,\mathrm{e}^{ax}$, avec ~a=3~.

   b. Avec la règle : ~u(x)=2x+1~ et ~u'(x)=2~, donc la dérivée est $x\mapsto2\,\mathrm{e}^{2x+1}$.

      Avec l'autre écriture : $\mathrm{e}$ est un nombre, et la dérivée de $x\mapsto\mathrm{e}^{2x}$ est $x\mapsto2\,\mathrm{e}^{2x}$. La dérivée de $x\mapsto\mathrm{e}\times\mathrm{e}^{2x}$ est donc :

      $$x\mapsto\mathrm{e}\times2\,\mathrm{e}^{2x}=2\,\mathrm{e}^{2x+1}$$

      Les deux résultats sont égaux.

   c. Avec ~u(x)=x^2~, on a ~u'(x)=2x~. La dérivée est **$x\mapsto2x\,\mathrm{e}^{x^2}$**.

2.
   a. Pour tout réel ~x~, ~(-x)^2=x^2~, donc $f(-x)=\mathrm{e}^{-x^2/2}=f(x)$. La fonction ~f~ est **paire** : sa courbe est symétrique par rapport à l'axe des ordonnées.

   b. On pose $u(x)=-\dfrac{x^2}{2}$. Alors $u'(x)=-\dfrac{2x}{2}=-x$. La règle donne :

      $$f'(x)=-x\,\mathrm{e}^{-x^2/2}=-x\,f(x)$$

   c. Comme ~f(x)>0~, le nombre ~f'(x)~ a le signe de ~-x~ :

      ```variation
      variable: x
      domain: -inf, 0, +inf

      sign: f'(x)
        -inf,0: +
        0: z
        0,+inf: -
      ```

      Donc ~f~ est strictement croissante sur $]-\infty\,;0]$ et strictement décroissante sur $[0\,;+\infty[$. Son **maximum est ~f(0)=1~**, atteint en ~0~.

   d. Une exponentielle est strictement positive, donc ~f(x)>0~ pour tout réel ~x~ : la courbe est au-dessus de l'axe des abscisses.

      $$\begin{align*} f(3) &= \mathrm{e}^{-4.5}\approx0.011 \\ f(5) &= \mathrm{e}^{-12.5}\approx0.0000037 \end{align*}$$

      Quand ~x~ s'éloigne de ~0~, dans un sens ou dans l'autre, ~f(x)~ semble se rapprocher de ~0~, très vite.

3.
   a. On dérive le produit de ~v(x)=-x~ par ~f(x)~, avec ~v'(x)=-1~ :

      $$\begin{align*} f''(x) &= -1\times f(x)+(-x)\times f'(x) \\ &= -f(x)+(-x)\times(-x\,f(x)) \\ &= -f(x)+x^2f(x) \\ &= (x^2-1)\,f(x) \end{align*}$$

   b. Comme ~f(x)>0~, ~f''(x)~ a le signe de ~x^2-1=(x-1)(x+1)~ : positif à l'extérieur des racines ~-1~ et ~1~, négatif entre elles.

      ```variation
      variable: x
      domain: -inf, -1, 1, +inf

      sign: f''(x)
        -inf,-1: +
        -1: z
        -1,1: -
        1: z
        1,+inf: +
      ```

      Donc ~f'~ est croissante sur $]-\infty\,;-1]$, décroissante sur $[-1\,;1]$ et croissante sur $[1\,;+\infty[$.

   c. La dérivée seconde s'annule seulement en ~-1~ et en ~1~, et elle change de signe en chacun d'eux. La courbe a donc **exactement deux points d'inflexion**. Comme $f(1)=f(-1)=\mathrm{e}^{-1/2}\approx0.607$, ce sont $I(-1\,;\mathrm{e}^{-1/2})$ et $J(1\,;\mathrm{e}^{-1/2})$.

   d. On a $f(1)=\mathrm{e}^{-1/2}$ et $f'(1)=-1\times f(1)=-\mathrm{e}^{-1/2}$. La tangente a pour équation :

      $$\begin{align*} y &= f(1)+f'(1)(x-1) \\ &= \mathrm{e}^{-1/2}-\mathrm{e}^{-1/2}(x-1) \\ &= \mathrm{e}^{-1/2}(2-x) \end{align*}$$

      Le nombre $\mathrm{e}^{-1/2}$ n'est pas nul, donc ~y=0~ équivaut à ~x=2~ : la tangente coupe l'axe des abscisses **au point $(2\,;0)$**. Par symétrie, la tangente en ~I~ le coupe en $(-2\,;0)$.

      ```courbe
      x: -4 ; 4
      y: -0.2 ; 1.2
      grille: 1 ; 0.2
      f(x) = exp(-x^2/2)   bleu   nom=C_f
      points: I(-1 ; f(-1)), J(1 ; f(1))
      tangente: f ; -1
      tangente: f ; 1
      taille: grande
      description: Courbe en cloche de f, de maximum 1 en 0, avec ses deux points d'inflexion I et J et les tangentes en ces points, qui coupent l'axe des abscisses en -2 et en 2.
      ```

4.
   a. On pose $u(x)=-\dfrac{(x-170)^2}{98}$. Comme ~(x-170)^2=x^2-340x+28900~, sa dérivée est ~2x-340=2(x-170)~. Donc :

      $$u'(x)=-\dfrac{2(x-170)}{98}=-\dfrac{x-170}{49}$$

      La règle donne $g'(x)=-\dfrac{x-170}{49}\,g(x)$. Comme ~g(x)>0~, ~g'(x)~ est positif avant ~170~ et négatif après : ~g~ est croissante, puis décroissante, et son maximum est atteint en ~170~. La taille la plus fréquente est **~170~ cm**.

   b. On dérive le produit de $v(x)=-\dfrac{x-170}{49}$ par ~g(x)~, avec $v'(x)=-\dfrac{1}{49}$ :

      $$\begin{align*} g''(x) &= -\dfrac{1}{49}\,g(x)-\dfrac{x-170}{49}\,g'(x) \\ &= -\dfrac{1}{49}\,g(x)+\dfrac{(x-170)^2}{49^2}\,g(x) \\ &= \dfrac{(x-170)^2-49}{2401}\,g(x) \end{align*}$$

      car ~49^2=2401~. Le signe est celui de :

      $$(x-170)^2-7^2=(x-177)(x-163)$$

      Ce trinôme s'annule en changeant de signe en ~163~ et en ~177~, et nulle part ailleurs : les points d'inflexion ont pour abscisses **~163~ et ~177~**.

   c. ~177-170=7~ et ~170-163=7~ : l'écart type vaut **~7~ cm**. Plus il est petit, plus la cloche est resserrée autour de ~170~.
