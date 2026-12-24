**Partie A : étude de la suite $(u_n)$ dans le cas $1<a<2$**

1.
   1. Pour tout entier naturel $n$ :

      $$\begin{array}{rcl}u_{n+1}-2&=&u_n^2-2u_n+2-2\\
      &=&u_n^2-2u_n\\
      &=&u_n(u_n-2).\end{array}$$
   2. Pour tout entier naturel $n$ :

      $$\begin{array}{rcl}u_{n+1}-u_n&=&u_n^2-2u_n+2-u_n\\
      &=&u_n^2-3u_n+2\end{array}$$

      On développe l'autre membre :

      $$\begin{array}{rcl}(u_n-1)(u_n-2)&=&u_n^2-2u_n-u_n+2\\
      &=&u_n^2-3u_n+2\end{array}$$

      Les deux expressions sont égales, donc $u_{n+1}-u_n=(u_n-1)(u_n-2)$.
2.
   1. On note $\mathcal{P}(n)$ la propriété : $u_n<2$.
      - **Initialisation.** $u_0=a$ et $a<2$, donc $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n<2.$ Alors $u_n-2<0$. De plus, $u_n>1$, donc $u_n>0$. Le produit $u_n(u_n-2)$ est donc strictement négatif. D'après la question **1**, ce produit est égal à $u_{n+1}-2$. Donc $u_{n+1}<2$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $u_n<2$.
   2. Soit $n$ un entier naturel. On a $1<u_n<2$, donc $u_n-1>0$ et $u_n-2<0$. D'après la question **1**, $u_{n+1}-u_n=(u_n-1)(u_n-2)<0$ : la suite $(u_n)$ est décroissante.

      Elle est aussi minorée par $1$, donc elle converge. On note $\ell$ sa limite.

      Par opérations sur les limites, $(u_n-1)(u_n-2)$ tend vers $(\ell-1)(\ell-2)$. Or $u_{n+1}-u_n$ tend vers $\ell-\ell=0$. Par unicité de la limite :

      $$(\ell-1)(\ell-2)=0$$

      Donc $\ell=1$ ou $\ell=2$. Comme la suite est décroissante, $u_n\leqslant u_0$ pour tout $n$, donc $\ell\leqslant a<2$. La valeur $2$ est exclue :

      $$\lim\limits_{n\to+\infty}u_n=1.$$

**Partie B : étude dans le cas particulier $a=2$**

1. L'appel `u(2,1)` calcule $u_1$ avec $u_0=2$ :

   $$u_1=2^2-2\times2+2=2$$

   L'appel `u(2,2)` calcule ensuite $u_2=2^2-2\times2+2=2$. Le programme renvoie donc $2$ dans les deux cas.
2. On conjecture que, dans le cas où $a=2$, la suite $(u_n)$ est constante, égale à $2$.

**Partie C : étude dans le cas général**

1.
   1. Pour tout entier naturel $n$, $u_n>1$, donc $u_n-1>0$ et $v_n$ est bien défini. On calcule d'abord :

      $$\begin{array}{rcl}u_{n+1}-1&=&u_n^2-2u_n+1\\
      &=&(u_n-1)^2\end{array}$$

      On en déduit :

      $$\begin{array}{rcl}v_{n+1}&=&\ln(u_{n+1}-1)\\
      &=&\ln\left((u_n-1)^2\right)\\
      &=&2\ln(u_n-1)\\
      &=&2v_n\end{array}$$

      La suite $(v_n)$ est donc géométrique de raison $2$. Son premier terme est $v_0=\ln(u_0-1)=\ln(a-1)$.
   2. Pour tout entier naturel $n$, $v_n=v_0\times2^n=2^n\times\ln(a-1)$.

      Or $v_n=\ln(u_n-1)$, donc $u_n-1=\mathrm{e}^{v_n}$. On obtient bien :

      $$u_n=1+\mathrm{e}^{2^n\times\ln(a-1)}.$$
2. Comme $2>1$, $\lim\limits_{n\to+\infty}2^n=+\infty$. La limite de $2^n\times\ln(a-1)$ dépend du signe de $\ln(a-1)$.

   **Si $1<a<2$.** Alors $0<a-1<1$, donc $\ln(a-1)<0$ et $\lim\limits_{n\to+\infty}2^n\times\ln(a-1)=-\infty$. Comme $\lim\limits_{x\to-\infty}\mathrm{e}^x=0$ :

   $$\lim\limits_{n\to+\infty}u_n=1$$

   On retrouve le résultat de la partie A.

   **Si $a=2$.** Alors $\ln(a-1)=\ln(1)=0$, donc $u_n=1+\mathrm{e}^0=2$ pour tout $n$ :

   $$\lim\limits_{n\to+\infty}u_n=2$$

   **Si $a>2$.** Alors $a-1>1$, donc $\ln(a-1)>0$ et $\lim\limits_{n\to+\infty}2^n\times\ln(a-1)=+\infty$. Comme $\lim\limits_{x\to+\infty}\mathrm{e}^x=+\infty$ :

   $$\lim\limits_{n\to+\infty}u_n=+\infty.$$
