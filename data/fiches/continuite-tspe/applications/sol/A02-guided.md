On dresse le tableau de variations complet, limites comprises : il permet de compter les solutions de ~f(x)=k~ en appliquant le corollaire du théorème des valeurs intermédiaires sur chaque intervalle où ~f~ est strictement monotone.

1.
   a. On dérive le produit $u(x)v(x)$ avec $u(x)=x-1$ et $v(x)=e^x$ : $u'(x)=1$ et $v'(x)=e^x$.

      $$\begin{align*} f'(x) &= 1\times e^x+(x-1)e^x \\ &= (1+x-1)e^x \\ &= xe^x \end{align*}$$

      Comme ~e^x>0~, ~f'(x)~ est du signe de ~x~ : ~f'(x)<0~ sur $]-\infty\,;0[$, ~f'(0)=0~ et ~f'(x)>0~ sur $]0\,;+\infty[$. Donc ~f~ est strictement décroissante sur $]-\infty\,;0]$ et strictement croissante sur $[0\,;+\infty[$.

   b. $\lim\limits_{x\to+\infty} (x-1)=+\infty$ et $\lim\limits_{x\to+\infty} e^x=+\infty$. Par produit, $\lim\limits_{x\to+\infty} f(x)=+\infty$.

   c. On développe : ~f(x)=xe^x-e^x~. Or $\lim\limits_{x\to-\infty} xe^x=0$ (croissances comparées) et $\lim\limits_{x\to-\infty} e^x=0$. Par différence, $\lim\limits_{x\to-\infty} f(x)=0$.

   d. ~f(0)=(0-1)e^0=-1~.

      ```variation
      variable: x
      domain: -inf, 0, +inf

      sign: f'(x)
        -inf,0: -
        0: z
        0,+inf: +

      variation: f(x)
        -inf: 0, top
        0: -1, bottom
        +inf: +inf, top
      ```

2.
   a. Si ~x<=0~, alors ~x-1<=-1<0~ et ~e^x>0~ : leur produit ~f(x)~ est strictement négatif.

   b. On raisonne sur chacun des deux intervalles.

      **Sur $]-\infty\,;0]$**, ~f~ est continue et strictement décroissante ; ses valeurs vont de la limite ~0~ (jamais atteinte, d'après la question 2) a)) à ~f(0)=-1~ : ~f~ prend chaque valeur de $[-1\,;0[$ exactement une fois, et aucune autre.

      **Sur $[0\,;+\infty[$**, ~f~ est continue et strictement croissante, de ~f(0)=-1~ à la limite ~+\infty~ : ~f~ prend chaque valeur de $[-1\,;+\infty[$ exactement une fois.

      On en déduit :

      - si ~k< -1~ : aucune solution, car ~-1~ est le minimum de ~f~ ;
      - si ~k=-1~ : **une** solution, ~x=0~ ;
      - si ~-1<k<0~ : **deux** solutions, une dans $]-\infty\,;0[$ et une dans $]0\,;+\infty[$ ;
      - si ~k>=0~ : **une** solution, dans $]0\,;+\infty[$, car ~f(x)<0~ sur $]-\infty\,;0]$. Par exemple, pour ~k=0~, la seule solution est ~x=1~.

3.
   a. D'après la question 2) a), l'équation ~f(x)=1~ n'a pas de solution dans $]-\infty\,;0]$. Sur $[0\,;+\infty[$ :

      - ~f~ est continue ;
      - ~f~ est strictement croissante ;
      - ~1~ est compris entre ~f(0)=-1~ et $\lim\limits_{x\to+\infty} f(x)=+\infty$.

      D'après le corollaire du théorème des valeurs intermédiaires, l'équation ~f(x)=1~ admet une unique solution ~\alpha~ dans $[0\,;+\infty[$, donc une unique solution sur $\mathbb{R}$.

   b. ~f(1)=0~ et ~f(2)=e^2~, avec $e^2\approx7.39$. Comme ~f(1)<1<f(2)~ et que ~f~ est strictement croissante sur $[0\,;+\infty[$, on a ~1<\alpha<2~ : ~\alpha~ appartient à $[1\,;2]$.

   c. À la calculatrice : $f(1.27)\approx0.961$ est inférieur à ~1~ et $f(1.28)\approx1.007$ est supérieur à ~1~. Donc ~1.27<\alpha<1.28~.
