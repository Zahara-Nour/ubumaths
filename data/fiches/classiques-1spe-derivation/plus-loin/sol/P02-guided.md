Être au-dessus d'une tangente, c'est une question de signe : on étudie la différence entre la fonction et sa tangente. La dérivée seconde permet de trouver ce signe d'un seul coup pour toutes les tangentes.

1.
   a. On a ~f'(x)=2x~, donc la tangente a pour équation ~y=f(a)+f'(a)(x-a)~, c'est-à-dire :

      $$y=a^2+2a(x-a)=2ax-a^2$$

   b. On reconnaît une identité remarquable :

      $$x^2-(2ax-a^2)=x^2-2ax+a^2=(x-a)^2$$

      Un carré est positif ou nul, donc ~x^2>=2ax-a^2~ pour tous réels ~a~ et ~x~. La courbe est au-dessus de toutes ses tangentes : **la fonction carré est convexe sur $\mathbb{R}$**. De plus ~f''(x)=2~, qui est strictement positif.

2.
   a. ~g(a)=f(a)-f(a)-f'(a)*0=0~. On dérive ~g~ terme à terme : la constante ~f(a)~ a pour dérivée ~0~ et la fonction affine ~f'(a)(x-a)~ a pour dérivée son coefficient directeur ~f'(a)~. Donc ~g'(x)=f'(x)-f'(a)~.

   b. La dérivée de ~f'~ est ~f''~, qui est positive ou nulle : **~f'~ est croissante sur $I$**.
      - Si ~x<=a~, alors ~f'(x)<=f'(a)~, donc ~g'(x)<=0~.
      - Si ~x>=a~, alors ~f'(x)>=f'(a)~, donc ~g'(x)>=0~.

   c. On note ~p~ et ~q~ les bornes de l'intervalle $I$. On a ~g(a)=0~, donc :

      ```variation
      variable: x
      domain: p, a, q

      sign: g'(x)
        p,a: -
        a: z
        a,q: +

      variation: g(x)
        p: , top
        a: 0, bottom
        q: , top
      ```

      Le minimum de ~g~ sur $I$ est ~0~, donc ~g(x)>=0~ pour tout ~x~ de $I$, c'est-à-dire $f(x)\geqslant f(a)+f'(a)(x-a)$. Le nombre ~a~ est quelconque dans $I$ : la courbe est au-dessus de toutes ses tangentes, donc **~f~ est convexe sur $I$**.

   d. La dérivée seconde de ~-f~ est ~-f''~, qui est positive ou nulle. D'après la question 2) c), ~-f~ est convexe : pour tous ~a~ et ~x~ de $I$, $-f(x)\geqslant-f(a)-f'(a)(x-a)$. On multiplie les deux membres par ~-1~, ce qui change le sens de l'inégalité :

      $$f(x)\leqslant f(a)+f'(a)(x-a)$$

      La courbe de ~f~ est en dessous de toutes ses tangentes : **~f~ est concave sur $I$**.

3.
   a. Pour ~x>0~, $f(x)=\dfrac{1}{x}=x^{-1}$. On utilise la dérivée de $x^n$ avec ~n=-1~, puis ~n=-2~ :

      $$\begin{align*} f'(x) &= -x^{-2}=-\dfrac{1}{x^2} \\ f''(x) &= 2x^{-3}=\dfrac{2}{x^3} \end{align*}$$

      Comme ~x>0~, on a ~f''(x)>0~ : **la fonction inverse est convexe sur $]0\,;+\infty[$**.

   b. ~f'(x)=4x^3~ et ~f''(x)=12x^2~, qui est positif ou nul : ~f~ est convexe sur $\mathbb{R}$. Comme ~f(1)=1~ et ~f'(1)=4~, la tangente au point d'abscisse ~1~ a pour équation ~y=1+4(x-1)~, soit ~y=4x-3~. La courbe est au-dessus de cette tangente, donc **~x^4>=4x-3~ pour tout réel ~x~**.

   c. On a $f'(x)=\dfrac{1}{2\sqrt{x}}=\dfrac{1}{v(x)}$ avec $v(x)=2\sqrt{x}$. Alors $v'(x)=\dfrac{1}{\sqrt{x}}$ et $(v(x))^2=4x$. Donc :

      $$\begin{align*} f''(x) &= -\dfrac{v'(x)}{(v(x))^2} \\ &= -\dfrac{1}{\sqrt{x}}\times\dfrac{1}{4x} \\ &= -\dfrac{1}{4x\sqrt{x}} \end{align*}$$

      Pour ~x>0~, ce nombre est strictement négatif : **la fonction racine carrée est concave sur $]0\,;+\infty[$**.

   d. Comme ~f(1)=1~ et $f'(1)=\dfrac{1}{2}$, la tangente au point d'abscisse ~1~ a pour équation $y=1+\dfrac{1}{2}(x-1)$, soit $y=\dfrac{x+1}{2}$. La courbe est en dessous de cette tangente, donc $\sqrt{x}\leqslant\dfrac{x+1}{2}$ pour tout ~x>0~.

   e. Le nombre $\dfrac{a}{b}$ est strictement positif : on peut l'utiliser à la place de ~x~.

      $$\sqrt{\dfrac{a}{b}}\leqslant\dfrac{1}{2}\left(\dfrac{a}{b}+1\right)$$

      On multiplie les deux membres par ~b~, qui est strictement positif. À gauche, $b\sqrt{\dfrac{a}{b}}=\sqrt{b^2\times\dfrac{a}{b}}=\sqrt{ab}$. À droite, on obtient $\dfrac{a+b}{2}$. Donc :

      $$\sqrt{ab}\leqslant\dfrac{a+b}{2}$$

4.
   a. ~f'(x)=3x^2-12x+9~ et ~f''(x)=6x-12=6(x-2)~.

      ```variation
      variable: x
      domain: -inf, 2, +inf

      sign: f''(x)
        -inf,2: -
        2: z
        2,+inf: +
      ```

      D'après la question 2), ~f~ est **concave sur $]-\infty\,;2]$** et **convexe sur $[2\,;+\infty[$**.

   b. ~f(2)=8-24+18=2~ et ~f'(2)=12-24+9=-3~. La tangente $T$ a pour équation ~y=2-3(x-2)~, soit **~y=-3x+8~**.

   c. On développe :

      $$\begin{align*} (x-2)^3 &= (x-2)(x^2-4x+4) \\ &= x^3-6x^2+12x-8 \end{align*}$$

      D'autre part, ~f(x)-(-3x+8)=x^3-6x^2+12x-8~. Les deux expressions sont égales, donc ~f(x)-(-3x+8)=(x-2)^3~. Un cube a le même signe que le nombre de départ.

      Si ~x<2~, alors ~(x-2)^3<0~ : la courbe est **en dessous** de $T$. Si ~x>2~, alors ~(x-2)^3>0~ : la courbe est **au-dessus** de $T$.

      La courbe traverse sa tangente au point $A(2\,;2)$ : **$A$ est un point d'inflexion**. C'est aussi le point où ~f''~ s'annule en changeant de signe.

      ```courbe
      x: -1 ; 5
      y: -2 ; 6
      grille: 1 ; 1
      f(x) = x^3-6*x^2+9*x   bleu
      tangente: f ; 2
      points: A(2 ; 2)
      taille: moyenne
      description: La courbe de f et sa tangente T au point A(2 ; 2). La courbe est en dessous de T avant A et au-dessus après A.
      ```
