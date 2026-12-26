On montre que chaque appui sur la touche rapproche le nombre affiché de $\alpha$, et on mesure de combien.

1.
   a. La fonction ~g~ est dérivable sur $[0\,;1]$ et $g'(x)=-\sin x-1$. Sur $[0\,;1]$, $\sin x\geqslant0$, donc $g'(x)<0$ : ~g~ est strictement décroissante. Elle est aussi continue, avec $g(0)=1>0$ et $g(1)=\cos 1-1\approx-0.46<0$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $g(x)=0$ a une unique solution dans $[0\,;1]$. **L'équation $\cos x=x$ a donc une unique solution $\alpha$ dans $[0\,;1]$.**

      La calculatrice donne $g(0.739)\approx0.00014>0$ et $g(0.740)\approx-0.0015<0$. Donc **$0.739<\alpha<0.740$**.

      ```courbe
      x: 0 ; 1
      y: 0 ; 1.1
      grille: 0.2
      f(x) = cos(x)   bleu
      d(x) = x   orange pointillé
      points: A(0.7391 ; 0.7391)
      taille: moyenne
      description: Sur l'intervalle [0 ; 1], la courbe de la fonction cosinus, en bleu, descend de 1 à 0.54 environ. Elle coupe la droite d'équation y = x, en orange pointillé, en un seul point A, d'abscisse 0.739 environ.
      ```

      Le point ~A~, commun à la courbe de la fonction cosinus et à la droite d'équation ~y=x~, a pour abscisse $\alpha$.
   b. Un cosinus est toujours compris entre ~-1~ et ~1~. **Si ~x>1~ ou ~x< -1~**, on ne peut donc pas avoir $\cos x=x$. **Si $-1\leqslant x<0$**, alors ~x~ est dans $\left]-\dfrac{\pi}{2}\,;0\right[$, donc $\cos x>0>x$ : l'égalité est encore impossible. **Il n'y a pas d'autre solution que $\alpha$ dans $\mathbb{R}$.**

2.
   a. Comme $1<\dfrac{\pi}{2}$, la fonction sinus est strictement croissante sur $[0\,;1]$. Donc, pour tout ~x~ de $[0\,;1]$, $\sin 0\leqslant\sin x\leqslant\sin 1$, c'est-à-dire $0\leqslant\sin x\leqslant k$. De plus, $\sin 1<\sin\dfrac{\pi}{2}=1$. **On a bien ~k<1~** : $k\approx0.8415$.
   b. Pour tout ~x~ de $[0\,;1]$, $h'(x)=-\sin x+k\geqslant0$ d'après la question précédente. **La fonction $h$ est croissante sur $[0\,;1]$.**
   c. La fonction cosinus est décroissante sur $[0\,;1]$ et $a\leqslant b$, donc $\cos a\geqslant\cos b$ : $0\leqslant\cos a-\cos b$. La fonction $h$ est croissante, donc $h(a)\leqslant h(b)$ :

      $$\begin{align*} \cos a+ka &\leqslant \cos b+kb \\ \cos a-\cos b &\leqslant k(b-a) \end{align*}$$

      **On a bien $0\leqslant\cos a-\cos b\leqslant k(b-a)$.**

      Si $a\leqslant b$, alors $\left|\cos a-\cos b\right|=\cos a-\cos b$ et $\left|a-b\right|=b-a$ : l'inégalité demandée est vraie. Si ~a>b~, on échange les rôles de ~a~ et ~b~, ce qui ne change pas les valeurs absolues. **Dans tous les cas, $\left|\cos a-\cos b\right|\leqslant k\left|a-b\right|$.**

3.
   a. **Initialisation.** $u_0$ est dans $[0\,;1]$ par hypothèse.

      **Hérédité.** Soit ~n~ un entier naturel tel que $0\leqslant u_n\leqslant1$. La fonction cosinus est décroissante sur $[0\,;1]$, donc $\cos 1\leqslant\cos(u_n)\leqslant\cos 0$. Or $\cos 1\approx0.54$ est positif et $\cos 0=1$. Donc $0\leqslant u_{n+1}\leqslant1$.

      **Conclusion.** Par récurrence, **$0\leqslant u_n\leqslant1$ pour tout entier naturel ~n~**.
   b. **Initialisation.** $u_0$ et $\alpha$ sont dans $[0\,;1]$, donc $\left|u_0-\alpha\right|\leqslant1=k^0$.

      **Hérédité.** Soit ~n~ un entier naturel tel que $\left|u_n-\alpha\right|\leqslant k^n$. On sait que $u_{n+1}=\cos(u_n)$ et $\alpha=\cos\alpha$. Les nombres $u_n$ et $\alpha$ sont dans $[0\,;1]$, donc, d'après la question 2) c) :

      $$\begin{align*} \left|u_{n+1}-\alpha\right| &= \left|\cos(u_n)-\cos\alpha\right| \\ &\leqslant k\left|u_n-\alpha\right| \\ &\leqslant k\times k^n=k^{n+1} \end{align*}$$

      **Conclusion.** Par récurrence, **$\left|u_n-\alpha\right|\leqslant k^n$ pour tout entier naturel ~n~**.
   c. Comme $0<k<1$, $k^n$ tend vers ~0~. D'après le théorème des gendarmes, $\left|u_n-\alpha\right|$ tend vers ~0~. **La suite $(u_n)$ converge vers $\alpha$.**

4.
   a. La fonction logarithme népérien est strictement croissante, donc $k^n\leqslant10^{-6}$ équivaut à $n\ln k\leqslant\ln(10^{-6})$. Comme $0<k<1$, $\ln k$ est négatif, et l'inégalité change de sens quand on divise :

      $$n\geqslant\dfrac{\ln(10^{-6})}{\ln k}\approx80.04$$

      **Le plus petit entier qui convient est ~81~.** Après ~81~ appuis, on est sûr que l'écart avec $\alpha$ est d'au plus $10^{-6}$, quel que soit le départ dans $[0\,;1]$.
   b. Voici le programme complété.

      ```python
      from math import cos

      alpha = 0.7390851332
      u = 1
      n = 0
      while abs(u-alpha) > 10**(-6):
          u = cos(u)
          n = n+1
      print(n)
      ```

      **Il affiche ~32~** : en partant de ~1~, ~32~ appuis suffisent.
   c. Ce quotient est le taux de variation de la fonction cosinus entre $\alpha$ et ~x~. **Sa limite est le nombre dérivé en $\alpha$, c'est-à-dire $-\sin\alpha\approx-0.674$.**

      Quand $u_n$ est proche de $\alpha$, chaque appui multiplie donc l'écart par environ ~0.674~, et non par $k\approx0.84$. Le nombre ~k~ est le pire des cas sur tout l'intervalle $[0\,;1]$. **L'écart diminue plus vite que ce que l'inégalité garantit** : ~81~ appuis suffisent toujours, mais ce n'est pas le plus petit nombre possible.

5. Un cosinus est toujours dans $[-1\,;1]$ : c'est le cas du nombre $\cos t$ affiché après un appui. La fonction cosinus est paire, donc le cosinus de ce nombre est aussi celui d'un réel de $[0\,;1]$. D'après le calcul de la question 3) a), il est dans $[0\,;1]$.

   À partir du deuxième appui, on est donc dans la situation de la question 3), avec un départ dans $[0\,;1]$. **L'affichage se fixe à $\alpha$ quel que soit le nombre de départ.**

6.
   a. La calculatrice affiche successivement ~0.999847695~, puis ~0.999847742~, puis encore ~0.999847742~. **L'affichage est presque fixé dès le premier appui, et ne bouge plus à partir du deuxième.** Le nombre $\beta$ est donc proche de ~0.999847742~.
   b. La fonction $c$ est une composée, donc $c'(x)=-\dfrac{\pi}{180}\sin\left(\dfrac{\pi x}{180}\right)$. Pour ~x~ dans $[0\,;1]$, $\dfrac{\pi x}{180}$ est dans $\left[0\,;\dfrac{\pi}{2}\right]$, donc son sinus est compris entre ~0~ et ~1~. On multiplie par $-\dfrac{\pi}{180}$, qui est négatif : **$-\dfrac{\pi}{180}\leqslant c'(x)\leqslant0$**.
   c. On reprend la question 2) avec la fonction $x\mapsto c(x)+\dfrac{\pi}{180}x$. D'après la question 6) b), sa dérivée est positive ou nulle, donc elle est croissante sur $[0\,;1]$. De plus, $c$ est décroissante sur $[0\,;1]$. Donc, pour tous réels ~a~ et ~b~ de $[0\,;1]$ :

      $$\left|c(a)-c(b)\right|\leqslant\dfrac{\pi}{180}\left|a-b\right|$$

      **Le nombre ~k~ est remplacé par $\dfrac{\pi}{180}\approx0.0175$.** Comme $c$ est décroissante, ses valeurs sur $[0\,;1]$ sont comprises entre $c(1)\approx0.9998$ et $c(0)=1$ : elles restent dans $[0\,;1]$. On peut donc appliquer cette inégalité à chaque appui, avec $b=\beta$. L'écart avec $\beta$ est multiplié par ~0.0175~ au plus : **il est divisé au moins par ~57~ à chaque appui**. C'est pourquoi l'affichage se fixe presque tout de suite.
