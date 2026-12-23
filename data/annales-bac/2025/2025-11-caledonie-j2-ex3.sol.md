1. On note $v(x)=\mathrm{e}^{\frac{x}{2}}+2$, de sorte que $f=\ln(v)$. La fonction $v$ est dérivable et strictement positive sur $\mathbb{R}$, car une exponentielle est strictement positive. Pour tout réel $x$ :

   $$v'(x)=\dfrac{1}{2}\,\mathrm{e}^{\frac{x}{2}}\quad\text{et}\quad f'(x)=\dfrac{v'(x)}{v(x)}$$

   Or $v'(x)>0$ et $v(x)>0$. Ainsi, $f'(x)>0$ pour tout réel $x$ : $f$ est strictement croissante sur $\mathbb{R}$.
2. Pour $x=2\ln(2)$, on a $\dfrac{x}{2}=\ln(2)$, donc $\mathrm{e}^{\frac{x}{2}}=\mathrm{e}^{\ln(2)}=2$. Alors :

   $$\begin{array}{rcl}f\left(2\ln(2)\right)&=&\ln(2+2)\\
   &=&\ln\left(2^2\right)\\
   &=&2\ln(2).\end{array}$$
3. On a $u_0=\ln(9)=\ln\left(3^2\right)=2\ln(3)$, donc $\dfrac{u_0}{2}=\ln(3)$ et $\mathrm{e}^{\frac{u_0}{2}}=3$. Alors :

   $$u_1=f(u_0)=\ln(3+2)=\ln(5).$$
4. On note $\mathcal{P}(n)$ la propriété : $2\ln(2)\leqslant u_{n+1}\leqslant u_n$.
   - **Initialisation.** On a $2\ln(2)=\ln(4)$, $u_1=\ln(5)$ et $u_0=\ln(9)$. La fonction $\ln$ est croissante et $4\leqslant5\leqslant9$, donc $2\ln(2)\leqslant u_1\leqslant u_0$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $2\ln(2)\leqslant u_{n+1}\leqslant u_n$. La fonction $f$ est croissante sur $\mathbb{R}$, donc :

     $$f\left(2\ln(2)\right)\leqslant f(u_{n+1})\leqslant f(u_n)$$

     Or $f\left(2\ln(2)\right)=2\ln(2)$ d'après la question 2, donc $2\ln(2)\leqslant u_{n+2}\leqslant u_{n+1}$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $2\ln(2)\leqslant u_{n+1}\leqslant u_n$.
5. D'après la question précédente, $u_{n+1}\leqslant u_n$ pour tout entier naturel $n$ : la suite $(u_n)$ est décroissante. Elle est aussi minorée par $2\ln(2)$. Une suite décroissante et minorée converge, donc $(u_n)$ converge.
6.
   1. Le discriminant du trinôme $X^2-X-2$ est :

      $$\Delta=(-1)^2-4\times1\times(-2)=9$$

      Il est strictement positif : l'équation a deux solutions.

      $$X_1=\dfrac{1-3}{2}=-1\quad\text{et}\quad X_2=\dfrac{1+3}{2}=2$$

      L'ensemble des solutions est $\{-1\,;\,2\}$.
   2. On pose $X=\mathrm{e}^{\frac{x}{2}}$. Alors $X^2=\mathrm{e}^{2\times\frac{x}{2}}=\mathrm{e}^{x}$, et l'équation devient $X^2-X-2=0$. D'après la question précédente, elle équivaut à :

      $$\mathrm{e}^{\frac{x}{2}}=-1\quad\text{ou}\quad\mathrm{e}^{\frac{x}{2}}=2$$

      Une exponentielle est strictement positive : la première équation n'a pas de solution. La seconde équivaut à $\dfrac{x}{2}=\ln(2)$, c'est-à-dire $x=2\ln(2)$.

      L'ensemble des solutions est $\left\{2\ln(2)\right\}$.
   3. Pour tout réel $x$, on a $x=\ln\left(\mathrm{e}^{x}\right)$. Deux nombres strictement positifs sont égaux si et seulement si leurs logarithmes sont égaux, donc :

      $$\begin{array}{rcl}f(x)=x&\iff&\ln\left(\mathrm{e}^{\frac{x}{2}}+2\right)=\ln\left(\mathrm{e}^{x}\right)\\
      &\iff&\mathrm{e}^{\frac{x}{2}}+2=\mathrm{e}^{x}\\
      &\iff&\mathrm{e}^{x}-\mathrm{e}^{\frac{x}{2}}-2=0\end{array}$$

      D'après la question précédente, l'ensemble des solutions de $f(x)=x$ est $\left\{2\ln(2)\right\}$.
   4. La suite $(u_n)$ converge ; on note $\ell$ sa limite. Elle vérifie $u_{n+1}=f(u_n)$ et la fonction $f$ est continue sur $\mathbb{R}$, car elle y est dérivable. La limite vérifie donc $f(\ell)=\ell$.

      Or cette équation a pour seule solution $2\ln(2)$. Donc :

      $$\lim\limits_{n\to+\infty}u_n=2\ln(2).$$
