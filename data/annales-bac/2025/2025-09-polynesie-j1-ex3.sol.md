**Partie A : Exploitation de programmes Python**

1. La liste doit contenir $k$ valeurs, donc la boucle tourne $k$ fois. À chaque tour, on ajoute le terme courant à la liste, puis on calcule le terme suivant.

   ```python
   def suite(k):
       L = []
       u = 5
       for i in range(k):
           L.append(u)
           u = 2 + log(u**2 - 3)
       return(L)
   ```
2. Les valeurs affichées sont de plus en plus grandes, et elles se resserrent autour d'un nombre proche de $5{,}164$.

   On conjecture que la suite $(u_n)$ est croissante et qu'elle converge vers un réel proche de $5{,}164$.
3. La variable `c` vaut $1$ au départ. Elle prend la valeur $0$ dès qu'un terme de la liste est strictement plus grand que le suivant.

   L'appel `mystere(10000)` a renvoyé $1$. Parmi les $10\,000$ premiers termes calculés, aucun n'est donc strictement plus grand que le suivant.

   Cet affichage **ne contredit pas** la conjecture : il est en accord avec une suite croissante. Il ne la démontre pas non plus, car on n'a testé qu'un nombre fini de termes.

**Partie B : Étude de la convergence de la suite $(u_n)$**

1. La fonction $g$ est de la forme $2+\ln(u)$, avec $u(x)=x^2-3$. Pour tout $x\geqslant2$ :

   $$g'(x)=\dfrac{u'(x)}{u(x)}=\dfrac{2x}{x^2-3}$$

   Comme $x\geqslant2$, on a $2x>0$ et $x^2-3\geqslant1$, donc le numérateur et le dénominateur sont strictement positifs. Ainsi $g'(x)>0$ : la fonction $g$ est strictement croissante sur $[2\,;\,+\infty[$.
2.
   1. Pour tout entier naturel $n$, on a $u_{n+1}=g(u_n)$. On note $\mathcal{P}(n)$ la propriété : $4\leqslant u_n\leqslant u_{n+1}\leqslant6$.

      **Initialisation.** $u_0=5$ et $u_1=2+\ln(22)\approx5{,}09$. On a bien $4\leqslant u_0\leqslant u_1\leqslant6$ : $\mathcal{P}(0)$ est vraie.

      **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $4\leqslant u_n\leqslant u_{n+1}\leqslant6$. La fonction $g$ est croissante sur $[2\,;\,+\infty[$, qui contient ces quatre nombres. Elle conserve donc l'ordre :

      $$g(4)\leqslant g(u_n)\leqslant g(u_{n+1})\leqslant g(6)$$

      c'est-à-dire :

      $$g(4)\leqslant u_{n+1}\leqslant u_{n+2}\leqslant g(6)$$

      Or $g(4)=2+\ln(13)\approx4{,}56$ et $g(6)=2+\ln(33)\approx5{,}50$. Donc $g(4)\geqslant4$ et $g(6)\leqslant6$, d'où :

      $$4\leqslant u_{n+1}\leqslant u_{n+2}\leqslant6$$

      La propriété $\mathcal{P}(n+1)$ est vraie.

      **Conclusion.** Pour tout entier naturel $n$, $4\leqslant u_n\leqslant u_{n+1}\leqslant6$.
   2. D'après la question précédente, pour tout entier naturel $n$, on a $u_n\leqslant u_{n+1}$ : la suite $(u_n)$ est croissante. On a aussi $u_n\leqslant6$ : la suite $(u_n)$ est majorée par $6$.

      Toute suite croissante et majorée converge : la suite $(u_n)$ converge.

**Partie C : Étude de la valeur de la limite**

1.
   1. La fonction $f$ est dérivable, donc continue, sur $[2\,;\,+\infty[$. On étudie l'équation sur deux intervalles.

      **Sur $[2\,;\,3]$.** D'après le tableau, $f(2)=0$ : le nombre $2$ est une solution. Comme $f$ est strictement croissante sur cet intervalle, $f(x)>0$ dès que $2<x\leqslant3$. Il n'y a donc pas d'autre solution.

      **Sur $[3\,;\,+\infty[$.** La fonction $f$ est continue et strictement décroissante. De plus :

      $$f(3)=\ln(6)-1\approx0{,}79$$

      et $\lim\limits_{x\to+\infty}f(x)=-\infty$. Le nombre $0$ est compris entre cette limite et $f(3)$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=0$ a une unique solution sur $[3\,;\,+\infty[$.

      L'équation $f(x)=0$ a donc exactement deux solutions sur $[2\,;\,+\infty[$.
   2. La plus petite solution est celle de l'intervalle $[2\,;\,3]$ : $\alpha=2$.

      À la calculatrice, $f(5{,}164)\approx0{,}000\,08$ et $f(5{,}165)\approx-0{,}000\,49$. Donc $5{,}164<\beta<5{,}165$, et une valeur approchée de $\beta$ à $10^{-3}$ près est :

      $$\beta\approx5{,}164.$$
2. La suite $(u_n)$ converge vers $\ell$, et $4\leqslant u_n\leqslant6$ pour tout $n$. Par passage à la limite, $4\leqslant\ell\leqslant6$.

   La fonction $g$ est dérivable, donc continue, sur $[2\,;\,+\infty[$, qui contient $\ell$. Donc $g(u_n)$ tend vers $g(\ell)$. Or $g(u_n)=u_{n+1}$, qui tend aussi vers $\ell$. La limite d'une suite est unique, donc $g(\ell)=\ell$.

   Comme $f(x)=g(x)-x$, on obtient :

   $$f(\ell)=g(\ell)-\ell=0.$$

   Donc $\ell$ est l'une des deux solutions $\alpha$ et $\beta$. Or $\ell\geqslant4$ et $\alpha=2$, donc $\ell$ n'est pas $\alpha$. Ainsi :

   $$\ell=\beta\approx5{,}164.$$
