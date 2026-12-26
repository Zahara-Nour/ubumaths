**Partie A : Étude de la fonction $f$**

1. **En $-\infty$.** $\lim\limits_{x\to-\infty}\mathrm{e}^{-x}=+\infty$ et $\lim\limits_{x\to-\infty}x=-\infty$. Par produit, $\lim\limits_{x\to-\infty}x\,\mathrm{e}^{-x}=-\infty$. De plus, $\lim\limits_{x\to-\infty}(2x-1)=-\infty$. Par somme :

   $$\lim\limits_{x\to-\infty}f(x)=-\infty.$$

   **En $+\infty$.** Par croissances comparées, $\lim\limits_{x\to+\infty}x\,\mathrm{e}^{-x}=0$. De plus, $\lim\limits_{x\to+\infty}(2x-1)=+\infty$. Par somme :

   $$\lim\limits_{x\to+\infty}f(x)=+\infty.$$
2. La dérivée de $x\mapsto\mathrm{e}^{-x}$ est $x\mapsto-\mathrm{e}^{-x}$. On dérive le produit $x\,\mathrm{e}^{-x}$, puis $2x-1$. Pour tout réel $x$ :

   $$\begin{array}{rcl}f'(x)&=&1\times\mathrm{e}^{-x}+x\times\left(-\mathrm{e}^{-x}\right)+2\\
   &=&(1-x)\,\mathrm{e}^{-x}+2.\end{array}$$
3. On dérive $f'$. Pour tout réel $x$ :

   $$\begin{array}{rcl}f''(x)&=&-\mathrm{e}^{-x}+(1-x)\times\left(-\mathrm{e}^{-x}\right)\\
   &=&(-1-1+x)\,\mathrm{e}^{-x}\\
   &=&(x-2)\,\mathrm{e}^{-x}.\end{array}$$
4. Comme $\mathrm{e}^{-x}>0$ pour tout réel $x$, $f''(x)$ a le signe de $x-2$ :
   - sur $]-\infty\,;\,2]$, $f''(x)\leqslant0$ : $f$ est concave ;
   - sur $[2\,;\,+\infty[$, $f''(x)\geqslant0$ : $f$ est convexe.

   La dérivée seconde s'annule en $2$ en changeant de signe : le point de $\mathcal{C}_f$ d'abscisse $2$ est un point d'inflexion.
5. La fonction $f''$ est la dérivée de $f'$. D'après le signe de $f''(x)$, la fonction $f'$ est décroissante sur $]-\infty\,;\,2]$ et croissante sur $[2\,;\,+\infty[$. Elle admet un minimum en $2$ :

   $$f'(2)=(1-2)\,\mathrm{e}^{-2}+2=2-\mathrm{e}^{-2}.$$

   ```variation
   variable: x
   domain: -inf, 2, +inf

   sign: f''(x)
     -inf,2: -
     2: z
     2,+inf: +

   variation: f'(x)
     -inf: , top
     2: 2-\mathrm{e}^{-2}, bottom
     +inf: , top
   ```
6. D'après le tableau, pour tout réel $x$, $f'(x)\geqslant2-\mathrm{e}^{-2}$. Or $\mathrm{e}^{-2}<1$, donc $2-\mathrm{e}^{-2}>1$. Ainsi $f'(x)>0$ pour tout réel $x$.

   La fonction $f$ est donc strictement croissante sur $\mathbb{R}$.
7. La fonction $f$ est dérivable, donc continue, sur $\mathbb{R}$. Elle est strictement croissante sur $\mathbb{R}$, avec $\lim\limits_{x\to-\infty}f(x)=-\infty$ et $\lim\limits_{x\to+\infty}f(x)=+\infty$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ admet une unique solution $\alpha$ dans $\mathbb{R}$.

   À la calculatrice, $f(0{,}37)\approx-0{,}004$ et $f(0{,}38)\approx0{,}020$. Comme $f(0{,}37)<0<f(0{,}38)$ et que $f$ est strictement croissante :

   $$0{,}37<\alpha<0{,}38.$$
8. On étudie le signe de la différence. Pour tout réel $x$ :

   $$f(x)-(2x-1)=x\,\mathrm{e}^{-x}$$

   Comme $\mathrm{e}^{-x}>0$, cette différence a le signe de $x$ :
   - sur $]-\infty\,;\,0[$, $\mathcal{C}_f$ est en dessous de $\Delta$ ;
   - pour $x=0$, $\mathcal{C}_f$ et $\Delta$ se coupent, au point de coordonnées $(0\,;\,-1)$ ;
   - sur $]0\,;\,+\infty[$, $\mathcal{C}_f$ est au-dessus de $\Delta$.

**Partie B : Calcul d'aire**

1. On pose $u(x)=x$ et $v'(x)=\mathrm{e}^{-x}$. Alors $u'(x)=1$, et on peut prendre $v(x)=-\mathrm{e}^{-x}$. Les fonctions $u$ et $v$ sont dérivables, de dérivées continues, sur $[1\,;\,n]$. Par intégration par parties :

   $$\begin{array}{rcl}I_n&=&\left[-x\,\mathrm{e}^{-x}\right]_1^n+\displaystyle\int_1^n\mathrm{e}^{-x}\,\mathrm{d}x\\
   &=&\left[-x\,\mathrm{e}^{-x}\right]_1^n+\left[-\mathrm{e}^{-x}\right]_1^n\end{array}$$

   Le premier crochet vaut $-n\,\mathrm{e}^{-n}+\mathrm{e}^{-1}$, le second $-\mathrm{e}^{-n}+\mathrm{e}^{-1}$. Donc :

   $$I_n=2\,\mathrm{e}^{-1}-(n+1)\,\mathrm{e}^{-n}.$$
2.
   1. D'après la question **8** de la partie A, $\mathcal{C}_f$ est au-dessus de $\Delta$ sur $[1\,;\,n]$. Les fonctions en jeu sont continues, donc l'aire de $D_n$, en unités d'aire, est :

      $$\displaystyle\int_1^n\left(f(x)-(2x-1)\right)\mathrm{d}x=\displaystyle\int_1^n x\,\mathrm{e}^{-x}\,\mathrm{d}x$$

      C'est bien $I_n$.
   2. On développe : $(n+1)\,\mathrm{e}^{-n}=n\,\mathrm{e}^{-n}+\mathrm{e}^{-n}$. Par croissances comparées, $\lim\limits_{n\to+\infty}n\,\mathrm{e}^{-n}=0$. De plus, $\lim\limits_{n\to+\infty}\mathrm{e}^{-n}=0$. Donc :

      $$\lim\limits_{n\to+\infty}I_n=2\,\mathrm{e}^{-1}=\dfrac{2}{\mathrm{e}}.$$

      L'aire du domaine $D_n$ tend vers $\dfrac{2}{\mathrm{e}}$ unités d'aire, soit environ $0{,}74$.
