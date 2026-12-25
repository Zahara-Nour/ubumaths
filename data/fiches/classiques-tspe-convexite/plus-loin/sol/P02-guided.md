Une tangente s'écarte très peu de la courbe près du point de contact : l'erreur commise est de l'ordre du **carré** de la distance à ce point. C'est ce carré qui double le nombre de décimales exactes.

1. La tangente au point d'abscisse ~x_n~ a pour équation :

   $$y=f(x_n)+f'(x_n)(x-x_n)$$

   Elle coupe l'axe des abscisses au point d'abscisse ~x_{n+1}~, où ~y=0~ :

   $$\begin{align*} f(x_n)+f'(x_n)(x_{n+1}-x_n) &= 0 \\ f'(x_n)(x_{n+1}-x_n) &= -f(x_n) \end{align*}$$

   Comme $f'(x_n)\neq0$, on peut diviser par ~f'(x_n)~ :

   $$x_{n+1}=x_n-\dfrac{f(x_n)}{f'(x_n)}$$

2.
   a. La fonction $x\mapsto x^2-2$ a pour dérivée $x\mapsto2x$. La formule de la question 1) donne :

      $$\begin{align*} x_{n+1} &= x_n-\dfrac{x_n^2-2}{2x_n} \\ &= \dfrac{2x_n^2-x_n^2+2}{2x_n} \\ &= \dfrac{x_n^2+2}{2x_n} \\ &= \dfrac{1}{2}\left(x_n+\dfrac{2}{x_n}\right) \end{align*}$$

      On ne divise jamais par ~0~ : ~x_0=2~ est strictement positif et, si ~x_n~ est strictement positif, cette formule montre que ~x_{n+1}~ l'est aussi.

   b. À partir de ~n=2~, les exposants sont ~-3~, ~-6~, ~-12~, ~-25~ et ~-49~. **Le nombre de décimales exactes double environ à chaque étape** : à peu près ~3~, ~6~, ~12~, ~25~, puis ~49~.

3.
   a. La tangente a pour équation ~y=f(a)+f'(a)(x-a)~ et passe par le point de l'axe des abscisses d'abscisse ~c~ :

      $$f(a)+f'(a)(c-a)=0$$

      Donc **~f(a)=f'(a)(a-c)~**. Le nombre ~c~ existe bien, car $f'(a)\geqslant r>0$ : la tangente n'est pas parallèle à l'axe des abscisses.

   b. **Démontrons que $\alpha\leqslant c$.** La fonction ~f~ est deux fois dérivable et $f''(x)\geqslant0$ : ~f~ est convexe et sa courbe est au-dessus de sa tangente au point d'abscisse ~a~. À l'abscisse $\alpha$ :

      $$f(\alpha)\geqslant f(a)+f'(a)(\alpha-a)$$

      Or $f(\alpha)=0$ et ~f(a)=f'(a)(a-c)~, donc :

      $$\begin{align*} 0 &\geqslant f'(a)(a-c)+f'(a)(\alpha-a) \\ 0 &\geqslant f'(a)(\alpha-c) \end{align*}$$

      Comme ~f'(a)>0~, on obtient $\alpha-c\leqslant0$, c'est-à-dire **$\alpha\leqslant c$**.

      **Démontrons que $c\leqslant a$.** La dérivée ~f'~ est strictement positive, donc ~f~ est strictement croissante sur $[\alpha\,;b]$. Comme $a\geqslant\alpha$, on a $f(a)\geqslant f(\alpha)=0$. Ainsi $f'(a)(a-c)\geqslant0$ avec ~f'(a)>0~, donc $a-c\geqslant0$ : **$c\leqslant a$**.

   c. Les nombres ~a~, ~f(a)~, ~f'(a)~ et ~M~ sont fixés : seul ~x~ varie. On a :

      $$\begin{align*} g(a) &= f(a)-f(a)-0-0=0 \\ g'(x) &= f'(x)-f'(a)-M(x-a) \\ g'(a) &= f'(a)-f'(a)-0=0 \\ g''(x) &= f''(x)-M \end{align*}$$

      Comme $f''(x)\leqslant M$, on a $g''(x)\leqslant0$ sur $[\alpha\,;b]$ : **~g~ est concave**. Sa courbe est donc au-dessous de toutes ses tangentes. Comme ~g(a)=0~ et ~g'(a)=0~, la tangente au point d'abscisse ~a~ a pour équation ~y=0~. Donc **$g(x)\leqslant0$ pour tout ~x~ de $[\alpha\,;b]$**.

   d. On prend $x=\alpha$, avec $f(\alpha)=0$ et ~f(a)=f'(a)(a-c)~ :

      $$\begin{align*} g(\alpha) &= -f(a)-f'(a)(\alpha-a)-\dfrac{M}{2}(\alpha-a)^2 \\ &= -f'(a)(a-c+\alpha-a)-\dfrac{M}{2}(\alpha-a)^2 \\ &= f'(a)(c-\alpha)-\dfrac{M}{2}(a-\alpha)^2 \end{align*}$$

      Or $g(\alpha)\leqslant0$, donc :

      $$f'(a)(c-\alpha)\leqslant\dfrac{M}{2}(a-\alpha)^2$$

   e. D'après la question 3) b), $c-\alpha\geqslant0$. Comme $r\leqslant f'(a)$ :

      $$r(c-\alpha)\leqslant f'(a)(c-\alpha)\leqslant\dfrac{M}{2}(a-\alpha)^2$$

      On divise par ~r>0~ :

      $$0\leqslant c-\alpha\leqslant K(a-\alpha)^2$$

   f. On a $0\leqslant a-\alpha\leqslant10^{-p}$. La fonction carré est croissante sur $[0\,;+\infty[$, donc $(a-\alpha)^2\leqslant10^{-2p}$. Comme $K\leqslant1$ :

      $$0\leqslant c-\alpha\leqslant10^{-2p}$$

      Un écart d'au plus $10^{-p}$ devient un écart d'au plus $10^{-2p}$ : **en une seule étape, le nombre de décimales exactes double**, environ. C'est ce qu'annonce le titre.

4.
   a. La fonction ~h~ est dérivable sur $\mathbb{R}$ et ~h'(x)=e^x+1>0~ : ~h~ est continue et strictement croissante sur $[0\,;1]$. De plus ~h(0)=-2<0~ et $h(1)=e-2\approx0.72>0$. D'après le théorème des valeurs intermédiaires, appliqué à une fonction continue et strictement monotone, **l'équation ~h(x)=0~ a une unique solution $\alpha$ dans $[0\,;1]$**.

      La calculatrice donne $h(0.7)\approx-0.29$, donc $h(0.7)<h(\alpha)<h(1)$. Comme ~h~ est strictement croissante, **$0.7<\alpha<1$**.

   b. On a ~h'(x)=e^x+1~ et ~h''(x)=e^x~. Pour tout ~x~ de $[\alpha\,;1]$, on a $0\leqslant x\leqslant1$, donc $1\leqslant e^x\leqslant e$. Ainsi **$h'(x)\geqslant2$** et **$0\leqslant h''(x)\leqslant e$**.

      Les hypothèses de la question 3) sont vérifiées par ~h~ sur $[\alpha\,;1]$, avec ~r=2~ et ~M=e~. On peut prendre :

      $$K=\dfrac{e}{4}\approx0.68<1$$

   c. Pour tout entier naturel ~n~, on note ~P(n)~ la propriété « $\alpha\leqslant x_n\leqslant1$ ».

      **Initialisation.** ~x_0=1~ et $\alpha<1$ : ~P(0)~ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que ~P(n)~ est vraie. On peut appliquer la question 3) à ~h~ sur $[\alpha\,;1]$ avec ~a=x_n~ ; alors ~c=x_{n+1}~. La question 3) b) donne $\alpha\leqslant x_{n+1}\leqslant x_n$. Comme $x_n\leqslant1$, on a $\alpha\leqslant x_{n+1}\leqslant1$ : ~P(n+1)~ est vraie.

      **Conclusion.** La propriété est vraie au rang ~0~ et héréditaire : **$\alpha\leqslant x_n\leqslant1$ pour tout entier naturel ~n~**.

      On peut donc appliquer la question 3) e) avec ~a=x_n~ et ~c=x_{n+1}~, à chaque rang :

      $$0\leqslant d_{n+1}\leqslant K\times d_n^2$$

      Comme ~K<1~ et $d_n^2\geqslant0$, on obtient **$0\leqslant d_{n+1}\leqslant d_n^2$**.

   d. Pour tout entier naturel ~n~, on note ~Q(n)~ la propriété « $d_n\leqslant0.3^{2^n}$ ».

      **Initialisation.** $d_0=1-\alpha$ et $\alpha>0.7$, donc ~d_0<0.3~. Or $0.3^{2^0}=0.3$ : ~Q(0)~ est vraie.

      **Hérédité.** Soit ~n~ un entier naturel tel que ~Q(n)~ est vraie. On a $0\leqslant d_n\leqslant0.3^{2^n}$. La fonction carré est croissante sur $[0\,;+\infty[$, donc, avec la question 4) c) :

      $$\begin{align*} d_{n+1} &\leqslant d_n^2 \\ d_{n+1} &\leqslant \left(0.3^{2^n}\right)^2 \\ d_{n+1} &\leqslant 0.3^{2\times2^n} \end{align*}$$

      Comme $2\times2^n=2^{n+1}$, ~Q(n+1)~ est vraie.

      **Conclusion.** La propriété est vraie au rang ~0~ et héréditaire : **$d_n\leqslant0.3^{2^n}$ pour tout entier naturel ~n~**.

   e. Comme ~2^4=16~ et ~2^5=32~ :

      - $d_4\leqslant0.3^{16}$, donc **$d_4<4.4\times10^{-9}$** ;
      - $d_5\leqslant0.3^{32}$, donc **$d_5<1.9\times10^{-17}$**.

   f. La pente de la tangente au point d'abscisse ~x~ est ~h'(x)=e^x+1~.

      ```python
      from decimal import Decimal, getcontext
      getcontext().prec = 30

      def newton(n):
          x = Decimal(1)
          for k in range(n):
              h = x.exp() + x - 3
              pente = x.exp() + 1
              x = x - h / pente
          return x
      ```

      L'appel `newton(5)` donne :

      $$x_5\approx0.79205996843067700142$$

      Comme $0\leqslant x_5-\alpha<1.9\times10^{-17}$ :

      $$\alpha\approx0.7920599684306770$$

      L'erreur est inférieure à $2\times10^{-17}$ : **cinq étapes suffisent pour obtenir environ ~16~ décimales exactes**.

   g. L'intervalle de départ a pour amplitude ~1~. Après ~n~ étapes, l'amplitude est $\dfrac{1}{2^n}$. La calculatrice donne :

      $$\dfrac{1}{2^{55}}\approx2.8\times10^{-17}$$

      $$\dfrac{1}{2^{56}}\approx1.4\times10^{-17}$$

      La suite de terme général $\dfrac{1}{2^n}$ est décroissante : **il faut ~56~ étapes de dichotomie**, contre ~5~ étapes de la méthode de Newton. La dichotomie divise l'amplitude par ~2~ à chaque étape ; la méthode de Newton élève l'écart au carré, à un facteur ~K~ près.

5.
   a. La fonction carré a pour dérivée $x\mapsto2x$. Tant que $x_n\neq0$ :

      $$x_{n+1}=x_n-\dfrac{x_n^2}{2x_n}=\dfrac{x_n}{2}$$

      Comme ~x_0=1~ n'est pas nul, aucun terme n'est nul. La suite ~(x_n)~ est géométrique de raison $\dfrac{1}{2}$ et de premier terme ~1~, donc **$x_n=\dfrac{1}{2^n}$**.

   b. Ici $\alpha=0$, donc $d_n=x_n=\dfrac{1}{2^n}$. **L'écart est seulement divisé par ~2~ à chaque étape**, comme avec la dichotomie. **Le nombre de décimales exactes ne double pas** : il faut plus de trois étapes pour diviser l'écart par ~10~, donc pour gagner une décimale.

   c. La dérivée de la fonction carré s'annule en $\alpha=0$. **Il n'existe donc aucun nombre ~r>0~ tel que $f'(x)\geqslant r$ pour tout ~x~ de $[0\,;1]$.** Les autres hypothèses sont vérifiées, avec ~M=2~ : c'est bien la pente nulle en $\alpha$ qui ralentit la méthode.
