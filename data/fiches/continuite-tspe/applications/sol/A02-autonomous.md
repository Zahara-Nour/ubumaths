On dresse le tableau de variations complet, limites comprises : il permet de compter les solutions de ~f(x)=k~ en appliquant le corollaire du théorème des valeurs intermédiaires sur chaque intervalle où ~f~ est strictement monotone.

1. ~f'(x)=1*e^x+(x-1)e^x=xe^x~. Comme ~e^x>0~, ~f'(x)~ est du signe de ~x~ : ~f~ est strictement décroissante sur $]-\infty\,;0]$ et strictement croissante sur $[0\,;+\infty[$, avec ~f(0)=-1~.

   En ~+\infty~ : $\lim\limits_{x\to+\infty} (x-1)=+\infty$ et $\lim\limits_{x\to+\infty} e^x=+\infty$, donc par produit $\lim\limits_{x\to+\infty} f(x)=+\infty$.

   En ~-\infty~ : ~f(x)=xe^x-e^x~, avec $\lim\limits_{x\to-\infty} xe^x=0$ et $\lim\limits_{x\to-\infty} e^x=0$, donc $\lim\limits_{x\to-\infty} f(x)=0$.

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

2. Si ~x<=0~, alors ~x-1<0~ et ~e^x>0~, donc ~f(x)<0~ : la limite ~0~ en ~-\infty~ n'est jamais atteinte.

   Sur $]-\infty\,;0]$, ~f~ est continue et strictement décroissante : elle prend chaque valeur de $[-1\,;0[$ exactement une fois. Sur $[0\,;+\infty[$, ~f~ est continue et strictement croissante : elle prend chaque valeur de $[-1\,;+\infty[$ exactement une fois. D'où :

   - si ~k< -1~ : aucune solution ;
   - si ~k=-1~ : une solution, ~x=0~ ;
   - si ~-1<k<0~ : deux solutions, une de chaque côté de ~0~ ;
   - si ~k>=0~ : une solution, dans $]0\,;+\infty[$ (pour ~k=0~, c'est ~x=1~).

3. ~f(x)<0~ sur $]-\infty\,;0]$ : pas de solution de ~f(x)=1~ dans cet intervalle. Sur $[0\,;+\infty[$, ~f~ est continue, strictement croissante, et ~1~ est compris entre ~f(0)=-1~ et $\lim\limits_{x\to+\infty} f(x)=+\infty$ : d'après le corollaire du théorème des valeurs intermédiaires, l'équation ~f(x)=1~ admet une unique solution ~\alpha~ sur $\mathbb{R}$.

   ~f(1)=0<1~ et ~f(2)=e^2>1~, donc ~1<\alpha<2~. À la calculatrice, $f(1.27)\approx0.961<1$ et $f(1.28)\approx1.007>1$ : ~1.27<\alpha<1.28~.
