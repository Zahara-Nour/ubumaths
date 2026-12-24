**Partie A**

1. La fonction $f$ est de la forme $\sqrt{u}$ avec $u(x)=x+1$ et $u'(x)=1$. Pour tout $x$ de $[0\,;\,+\infty[$ :

   $$f'(x)=\dfrac{u'(x)}{2\sqrt{u(x)}}=\dfrac{1}{2\sqrt{x+1}}$$

   Une racine carrée non nulle est strictement positive, donc $f'(x)>0$. La fonction $f$ est strictement croissante, donc croissante, sur $[0\,;\,+\infty[$.
2. Soit $x\geqslant0$. Alors $\sqrt{x+1}\geqslant1$, donc $\sqrt{x+1}+x>0$. On peut multiplier et diviser par ce nombre :

   $$f(x)-x=\dfrac{\left(\sqrt{x+1}-x\right)\left(\sqrt{x+1}+x\right)}{\sqrt{x+1}+x}$$

   Le numérateur est de la forme $(a-b)(a+b)=a^2-b^2$ :

   $$\left(\sqrt{x+1}\right)^2-x^2=x+1-x^2$$

   Donc :

   $$f(x)-x=\dfrac{-x^2+x+1}{\sqrt{x+1}+x}.$$
3. Soit $x\geqslant0$. L'équation $f(x)=x$ équivaut à $f(x)-x=0$. Un quotient est nul si et seulement si son numérateur est nul, donc elle équivaut à :

   $$-x^2+x+1=0$$

   Le discriminant de ce trinôme est $\Delta=1^2-4\times(-1)\times1=5$. Comme $\Delta>0$, il a deux racines :

   $$\dfrac{-1-\sqrt{5}}{-2}=\dfrac{1+\sqrt{5}}{2}$$

   et

   $$\dfrac{-1+\sqrt{5}}{-2}=\dfrac{1-\sqrt{5}}{2}$$

   La première est positive. La seconde est strictement négative, car $\sqrt{5}>1$ : elle n'appartient pas à $[0\,;\,+\infty[$.

   Sur $[0\,;\,+\infty[$, l'équation $f(x)=x$ a donc pour unique solution $\ell=\dfrac{1+\sqrt{5}}{2}$.

**Partie B**

1. On note $\mathcal{P}(n)$ la propriété : $1\leqslant u_{n+1}\leqslant u_n$.
   - **Initialisation.** $u_0=5$ et $u_1=\sqrt{5+1}=\sqrt{6}\approx2{,}45$. Donc $1\leqslant u_1\leqslant u_0$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $1\leqslant u_{n+1}\leqslant u_n$. La fonction $f$ est croissante sur $[0\,;\,+\infty[$, donc elle conserve l'ordre :

     $$f(1)\leqslant f(u_{n+1})\leqslant f(u_n)$$

     Or $f(1)=\sqrt{2}\geqslant1$. Donc $1\leqslant u_{n+2}\leqslant u_{n+1}$, c'est-à-dire que $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $1\leqslant u_{n+1}\leqslant u_n$.
2. D'après la question précédente, pour tout entier naturel $n$, $u_{n+1}\leqslant u_n$ et $u_n\geqslant1$. La suite $(u_n)$ est décroissante et minorée par $1.$ Or toute suite décroissante minorée converge : la suite $(u_n)$ **converge**.
3. On note $a$ la limite de la suite $(u_n)$. Comme $u_n\geqslant1$ pour tout $n$, on a $a\geqslant1$, donc $a$ appartient à $[0\,;\,+\infty[$.

   La fonction $f$ est dérivable sur $[0\,;\,+\infty[$, donc continue sur cet intervalle. Comme $u_{n+1}=f(u_n)$ et que $(u_n)$ converge vers $a$, on obtient $f(a)=a$.

   D'après la question 3 de la partie A, cette équation a pour unique solution $\ell$ dans $[0\,;\,+\infty[$. Donc $a=\ell$ : la suite $(u_n)$ converge vers $\ell=\dfrac{1+\sqrt{5}}{2}$.
4.
   1. La fonction renvoie le premier rang $i$ pour lequel l'écart entre $u_i$ et $\ell$ est strictement inférieur à $10^{-2}$. À la calculatrice :

      – pour $i=4$ : $\left|u_4-\ell\right|\approx0{,}022$, plus grand que $0{,}01$ ;

      – pour $i=5$ : $\left|u_5-\ell\right|\approx0{,}007$, plus petit que $0{,}01$.

      La suite est décroissante et converge vers $\ell$, donc l'écart diminue : il est aussi plus grand que $0{,}01$ avant le rang $4$. La valeur renvoyée par `seuil(2)` est $5$.
   2. Le nombre $9$ est le plus petit entier $i$ tel que $\left|u_i-\ell\right|<10^{-4}$.

      Autrement dit, $u_9$ est le premier terme de la suite qui est une valeur approchée de $\ell=\dfrac{1+\sqrt{5}}{2}$ à $10^{-4}$ près. Comme l'écart diminue, tous les termes suivants le sont aussi.
