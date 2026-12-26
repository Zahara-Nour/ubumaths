1.
   1. On calcule $u_1=f(u_0)=f(-1)$ :

      $$u_1=(-1)^3\,\mathrm{e}^{-1}=-\mathrm{e}^{-1}\approx-0{,}368.$$

      Puis $u_2=f(u_1)$. L'exposant de l'exponentielle est alors $-\mathrm{e}^{-1}$ :

      $$\begin{array}{rcl}u_2&=&\left(-\mathrm{e}^{-1}\right)^3\times\mathrm{e}^{-\mathrm{e}^{-1}}\\
      &=&-\mathrm{e}^{-3}\times\mathrm{e}^{-\mathrm{e}^{-1}}\\
      &=&-\mathrm{e}^{-3-\mathrm{e}^{-1}}\end{array}$$

      À la calculatrice, $u_2\approx-0{,}034$.
   2. La variable `u` part de $u_0=-1$, et chaque passage dans la boucle calcule le terme suivant de la suite. Avec `n = 2`, la boucle est parcourue deux fois : `fonc(2)` renvoie $u_2$, soit environ $-0{,}034$.
2.
   1. On dérive un produit. Pour tout réel $x$ :

      $$\begin{array}{rcl}f'(x)&=&3x^2\,\mathrm{e}^{x}+x^3\,\mathrm{e}^{x}\\
      &=&x^2\,\mathrm{e}^{x}(3+x)\end{array}$$

      Donc $f'(x)=x^2\,\mathrm{e}^{x}(x+3)$.
   2. **Variations.** Pour tout réel $x$, $x^2\geqslant0$ et $\mathrm{e}^{x}>0$. Donc $f'(x)$ a le signe de $x+3$, sauf en $0$ où $f'$ s'annule sans changer de signe.

      Ainsi $f'(x)<0$ si $x<-3$, et $f'(x)\geqslant0$ si $x\geqslant-3$, avec égalité seulement en $-3$ et en $0$. La fonction $f$ est donc strictement décroissante sur $]{-}\infty\,;\,-3]$ et strictement croissante sur $[-3\,;\,+\infty[$.

      **Minimum.** $f(-3)=(-3)^3\,\mathrm{e}^{-3}=-27\,\mathrm{e}^{-3}$.

      **Limite en $-\infty$.** Par croissances comparées, $\lim\limits_{x\to-\infty}x^3\,\mathrm{e}^{x}=0$.

      **Limite en $+\infty$.** $x^3$ et $\mathrm{e}^{x}$ tendent vers $+\infty$. Par produit, $f(x)$ tend vers $+\infty$.

      On retrouve bien le tableau donné.
   3. On note $\mathcal{P}(n)$ la propriété : $-1\leqslant u_n\leqslant u_{n+1}\leqslant0$.
      - **Initialisation.** $u_0=-1$ et $u_1=-\mathrm{e}^{-1}\approx-0{,}368$. On a bien $-1\leqslant u_0\leqslant u_1\leqslant0$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie. La fonction $f$ est croissante sur $[-3\,;\,+\infty[$, donc sur $[-1\,;\,0]$. Elle conserve l'ordre :

        $$f(-1)\leqslant f(u_n)\leqslant f(u_{n+1})\leqslant f(0)$$

        Or $f(-1)=-\mathrm{e}^{-1}\geqslant-1$ et $f(0)=0$. Donc $-1\leqslant u_{n+1}\leqslant u_{n+2}\leqslant0$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $-1\leqslant u_n\leqslant u_{n+1}\leqslant0.$
   4. D'après la question précédente, $u_n\leqslant u_{n+1}$ pour tout $n$ : la suite $(u_n)$ est croissante. De plus, $u_n\leqslant0$ pour tout $n$ : elle est majorée par $0$.

      Toute suite croissante et majorée converge, donc $(u_n)$ est convergente.
   5. La limite $\ell$ est solution de l'équation $f(x)=x$. On la résout :

      $$\begin{array}{rcl}x^3\,\mathrm{e}^{x}=x&\iff&x^3\,\mathrm{e}^{x}-x=0\\
      &\iff&x\left(x^2\,\mathrm{e}^{x}-1\right)=0\end{array}$$

      Un produit est nul si et seulement si l'un de ses facteurs est nul. Donc $\ell=0$, ou bien $\ell$ est la solution de $x^2\,\mathrm{e}^{x}-1=0$, qui est strictement supérieure à $\dfrac{1}{2}$.

      Or $u_n\leqslant0$ pour tout $n$, donc par passage à la limite $\ell\leqslant0$. Le second cas est impossible. Ainsi :

      $$\ell=0.$$
