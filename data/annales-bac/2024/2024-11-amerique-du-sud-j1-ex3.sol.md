1. **Affirmation 1 : fausse.**

   Pour tout entier $n\geqslant1$, $(-1)^n$ vaut $-1$ ou $1$, donc $24\leqslant25+(-1)^n\leqslant26.$ On divise par $n$, qui est strictement positif :

   $$\dfrac{24}{n}\leqslant u_n\leqslant\dfrac{26}{n}$$

   Or $\lim\limits_{n\to+\infty}\dfrac{24}{n}=0$ et $\lim\limits_{n\to+\infty}\dfrac{26}{n}=0.$ D'après le théorème des gendarmes, $\lim\limits_{n\to+\infty}u_n=0.$ La suite $(u_n)$ est donc convergente.
2. **Affirmation 2 : vraie.**

   Soit $n$ un entier naturel. Comme $w_{n+1}=\dfrac{w_n}{1+w_n}$, on a :

   $$t_{n+1}=\dfrac{k}{w_{n+1}}=\dfrac{k(1+w_n)}{w_n}$$

   On développe le numérateur :

   $$t_{n+1}=\dfrac{k}{w_n}+\dfrac{k\,w_n}{w_n}=t_n+k$$

   La suite $(t_n)$ est donc arithmétique de raison $k.$ Comme $k>0$, elle est strictement croissante.
3. **Affirmation 3 : vraie.**

   On veut comparer $\ln(1+v_n)$ et $v_n.$ On étudie la fonction $h$ définie sur $[0\,;\,+\infty[$ par $h(x)=\ln(1+x)-x.$

   Elle est dérivable et, pour tout $x\geqslant0$ :

   $$h'(x)=\dfrac{1}{1+x}-1=\dfrac{-x}{1+x}\leqslant0$$

   Donc $h$ est décroissante sur $[0\,;\,+\infty[.$ Comme $h(0)=\ln(1)-0=0$, on a $h(x)\leqslant0$ pour tout $x\geqslant0$, c'est-à-dire $\ln(1+x)\leqslant x.$

   Soit $n$ un entier naturel. Comme $v_n>0$, on peut appliquer cette inégalité à $x=v_n$ :

   $$v_{n+1}=\ln(1+v_n)\leqslant v_n$$

   La suite $(v_n)$ est donc décroissante.
4. **Affirmation 4 : vraie.**

   Soit $n$ un entier naturel. On calcule $I_{n+1}$ par une intégration par parties. Pour $x\in[1\,;\,\mathrm{e}]$, on pose :

   $$\begin{array}{ll}u(x)=\left[\ln(x)\right]^{n+1}&\quad v'(x)=1\\
   u'(x)=\frac{n+1}{x}\left[\ln(x)\right]^n&\quad v(x)=x\end{array}$$

   Les fonctions $u$ et $v$ sont dérivables sur $[1\,;\,\mathrm{e}]$, et leurs dérivées sont continues. Le produit $u'(x)\,v(x)$ est égal à $(n+1)\left[\ln(x)\right]^n$, et son intégrale entre $1$ et $\mathrm{e}$ vaut $(n+1)I_n$ par linéarité. Donc :

   $$I_{n+1}=\;\Big[x\left[\ln(x)\right]^{n+1}\Big]_1^{\mathrm{e}}\;-(n+1)I_n$$

   Comme $\ln(\mathrm{e})=1$ et $\ln(1)=0$, avec $n+1\geqslant1$, le crochet vaut $\mathrm{e}\times1^{n+1}-1\times0^{n+1}$, c'est-à-dire $\mathrm{e}.$ On obtient bien :

   $$I_{n+1}=\mathrm{e}-(n+1)I_n.$$
