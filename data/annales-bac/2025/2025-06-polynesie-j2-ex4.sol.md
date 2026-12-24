1. **Affirmation n° 1 : fausse.**

   L'ensemble $E$ a 7 éléments. Un 3-uplet d'éléments distincts est un arrangement : l'ordre compte. Il y en a :

   $$7\times6\times5=210$$

   L'ensemble $F$ a 10 éléments. Le nombre de combinaisons à 4 éléments de $F$ est :

   $$\dbinom{10}{4}=\dfrac{10\times9\times8\times7}{4\times3\times2\times1}=210$$

   Ces deux nombres sont égaux : il n'y a pas davantage de 3-uplets que de combinaisons.
2. **Affirmation n° 2 : vraie.**

   La zone hachurée est délimitée par la courbe de $f$, l'axe des abscisses et les droites d'équations $x=0$ et $x=3$. La fonction carré est continue et positive sur $[0\,;\,3]$, donc l'aire de cette zone est, en unités d'aire :

   $$\displaystyle\int_0^3x^2\,\mathrm{d}x=\left[\dfrac{x^3}{3}\right]_0^3=\dfrac{27}{3}=9$$

   L'aire du carré $ABCD$ est $3^2=9$ unités d'aire. Les deux aires sont égales.
3. **Affirmation n° 3 : fausse.**

   Pour $x\in[1\,;\,2]$, on pose :
   - $u(x)=\ln(x)$, donc $u'(x)=\dfrac{1}{x}$ ;
   - $v'(x)=x$, et on choisit $v(x)=\dfrac{x^2}{2}$.

   Les fonctions $u$ et $v$ sont dérivables et leurs dérivées sont continues sur $[1\,;\,2]$. On intègre par parties :

   $$J=\left[\dfrac{x^2}{2}\ln(x)\right]_1^2-\displaystyle\int_1^2\dfrac{x}{2}\,\mathrm{d}x$$

   Le crochet vaut $2\ln2-\dfrac{1}{2}\ln1=2\ln2$. L'intégrale vaut :

   $$\left[\dfrac{x^2}{4}\right]_1^2=1-\dfrac{1}{4}=\dfrac{3}{4}$$

   Donc $J=2\ln2-\dfrac{3}{4}$.

   À la calculatrice, $J\approx0{,}636\,29$ alors que $\dfrac{7}{11}\approx0{,}636\,36$. Ces nombres sont très proches, mais différents : $J$ n'est pas égal à $\dfrac{7}{11}$.
4. **Affirmation n° 4 : vraie.**

   La fonction $f$ est dérivable sur $\mathbb{R}$. Pour tout réel $x$, $f'(x)=\mathrm{e}^{x}+2\,\mathrm{e}^{2x}$. D'autre part :

   $$\begin{array}{rcl}2f(x)-\mathrm{e}^{x}&=&2\,\mathrm{e}^{x}+2\,\mathrm{e}^{2x}-\mathrm{e}^{x}\\
   &=&\mathrm{e}^{x}+2\,\mathrm{e}^{2x}\end{array}$$

   Pour tout réel $x$, $f'(x)=2f(x)-\mathrm{e}^{x}$ : $f$ est solution de $(E)$.
5. **Affirmation n° 5 : vraie.**

   Pour tout entier naturel $n$, $\cos(n)\leqslant1$, donc :

   $$u_n\leqslant(x-1)\,\mathrm{e}^{n}+1$$

   Comme $x<1$, le nombre $x-1$ est strictement négatif. Il ne dépend pas de $n$. Or $\lim\limits_{n\to+\infty}\mathrm{e}^{n}=+\infty$. On en déduit, par produit puis par somme :

   $$\lim\limits_{n\to+\infty}\left((x-1)\,\mathrm{e}^{n}+1\right)=-\infty$$

   Par comparaison, $\lim\limits_{n\to+\infty}u_n=-\infty$.
