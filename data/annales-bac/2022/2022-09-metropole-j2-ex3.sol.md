**Partie A**

1. Par croissances comparées, $x\ln x$ tend vers $0$ quand $x$ tend vers $0.$ Comme $x$ tend aussi vers $0,$ on obtient par différence :

   $$\lim\limits_{x\to0}f(x)=0.$$
2. Quand $x$ tend vers $+\infty,$ la différence $x-x\ln x$ est une forme indéterminée. On factorise :

   $$f(x)=x\,(1-\ln x)$$

   Comme $\lim\limits_{x\to+\infty}\ln x=+\infty,$ on a $\lim\limits_{x\to+\infty}(1-\ln x)=-\infty.$ Par produit :

   $$\lim\limits_{x\to+\infty}f(x)=-\infty.$$
3.
   1. On dérive le produit $x\ln x.$ Pour tout réel $x>0$ :

      $$\begin{array}{rcl}f'(x)&=&1-\left(1\times\ln x+x\times\tfrac{1}{x}\right)\\
      &=&1-\ln x-1\\
      &=&-\ln x.\end{array}$$
   2. On sait que $\ln x<0$ si $0<x<1,$ que $\ln1=0,$ et que $\ln x>0$ si $x>1.$ Donc $f'(x)=-\ln x$ est strictement positif sur $]0\,;\,1[,$ nul en $1$ et strictement négatif sur $]1\,;\,+\infty[.$

      La fonction $f$ est donc croissante sur $]0\,;\,1]$ et décroissante sur $[1\,;\,+\infty[.$ De plus, $f(1)=1-1\times\ln1=1.$

      ```variation
      variable: x
      domain: ]0, 1, +inf

      sign: f'(x)
        0: ||
        0,1: +
        1: z
        1,+inf: -

      variation: f(x)
        0: ||, right, 0, bottom
        1: 1, top
        +inf: -inf, bottom
      ```
4. Pour tout réel $x>0,$ l'équation $f(x)=x$ équivaut à $x-x\ln x=x,$ c'est-à-dire à $x\ln x=0.$ Comme $x$ n'est pas nul, cela équivaut à $\ln x=0,$ donc à $x=1.$

   L'équation $f(x)=x$ a une unique solution sur $]0\,;\,+\infty[$ : $x=1.$

**Partie B**

1. On note $\mathcal{P}(n)$ la propriété : $0{,}5\leqslant u_n\leqslant u_{n+1}\leqslant1.$
   - **Initialisation.** On a $u_0=0{,}5$ et $u_1=0{,}5-0{,}5\ln(0{,}5)\approx0{,}85.$ Donc $0{,}5\leqslant u_0\leqslant u_1\leqslant1$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $0{,}5\leqslant u_n\leqslant u_{n+1}\leqslant1.$ La fonction $f$ est croissante sur $[0{,}5\,;\,1],$ donc :

     $$f(0{,}5)\leqslant f(u_n)\leqslant f(u_{n+1})\leqslant f(1)$$

     Or $f(u_n)=u_{n+1},$ $f(u_{n+1})=u_{n+2}$ et $f(1)=1.$ De plus, $f(0{,}5)=u_1,$ et $u_1\geqslant0{,}5.$ On obtient $0{,}5\leqslant u_{n+1}\leqslant u_{n+2}\leqslant1.$ Donc $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n,$ $0{,}5\leqslant u_n\leqslant u_{n+1}\leqslant1.$
2.
   1. D'après la question précédente, la suite $(u_n)$ est croissante et majorée par $1.$ Or toute suite croissante majorée converge : la suite $(u_n)$ est convergente.
   2. Pour tout entier naturel $n,$ $0{,}5\leqslant u_n\leqslant1,$ donc $0{,}5\leqslant\ell\leqslant1$ : $\ell$ appartient à $]0\,;\,+\infty[.$

      La fonction $f$ est dérivable, donc continue, sur $]0\,;\,+\infty[,$ et $u_{n+1}=f(u_n)$ pour tout entier naturel $n.$ La limite $\ell$ vérifie donc $f(\ell)=\ell.$

      D'après la question A.4, la seule solution de cette équation est $1.$ Donc $\ell=1.$

**Partie C**

1. Soit $k$ un nombre réel. La fonction $f_k$ est dérivable sur $]0\,;\,+\infty[$ et, pour tout $x>0$ :

   $$f_k'(x)=k-(\ln x+1)=k-1-\ln x$$

   Comme la fonction exponentielle est strictement croissante, $k-1-\ln x>0$ équivaut à $\ln x<k-1,$ c'est-à-dire à $x<\mathrm{e}^{k-1}.$ De même, $f_k'(x)=0$ équivaut à $x=\mathrm{e}^{k-1}.$

   La dérivée $f_k'$ est donc positive avant $\mathrm{e}^{k-1}$ et négative après : la fonction $f_k$ est croissante sur $\left]0\,;\,\mathrm{e}^{k-1}\right],$ puis décroissante sur $\left[\mathrm{e}^{k-1}\,;\,+\infty\right[.$

   Elle admet donc un maximum $y_k,$ atteint en $x_k=\mathrm{e}^{k-1}.$
2. Le maximum est $y_k=f_k(x_k).$ Comme $\ln x_k=\ln\left(\mathrm{e}^{k-1}\right)=k-1$ :

   $$\begin{array}{rcl}y_k&=&k\,x_k-x_k\ln x_k\\
   &=&k\,x_k-(k-1)\,x_k\\
   &=&x_k\end{array}$$

   Pour tout nombre réel $k,$ on a bien $x_k=y_k.$
