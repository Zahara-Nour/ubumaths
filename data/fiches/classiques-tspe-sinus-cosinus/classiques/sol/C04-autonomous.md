On montre que chaque appui sur la touche rapproche le nombre affiché de $\alpha$, et on mesure de combien.

1. On pose $g(x)=\cos x-x$ et on cherche où ~g~ s'annule.

   **Sur $[0\,;1]$** : $g'(x)=-\sin x-1<0$, car $\sin x\geqslant0$. La fonction ~g~ est continue et strictement décroissante, avec $g(0)=1>0$ et $g(1)=\cos 1-1<0$. D'après le corollaire du théorème des valeurs intermédiaires, elle s'annule une seule fois.

   **Si ~x>1~ ou ~x< -1~** : $\cos x$ est compris entre ~-1~ et ~1~, donc $\cos x\neq x$.

   **Si $-1\leqslant x<0$** : ~x~ est dans $\left]-\dfrac{\pi}{2}\,;0\right[$, donc $\cos x>0>x$.

   **L'équation $\cos x=x$ a donc une unique solution $\alpha$ dans $\mathbb{R}$, et elle est dans $[0\,;1]$.** La calculatrice donne $g(0.739)>0$ et $g(0.740)<0$ : **$0.739<\alpha<0.740$**.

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

2. Comme $1<\dfrac{\pi}{2}$, la fonction sinus est strictement croissante sur $[0\,;1]$ : pour tout ~x~ de $[0\,;1]$, $0\leqslant\sin x\leqslant k$. Donc $h'(x)=-\sin x+k\geqslant0$ : $h$ est croissante sur $[0\,;1]$.

   Soit ~a~ et ~b~ deux réels de $[0\,;1]$ tels que $a\leqslant b$. Alors $h(a)\leqslant h(b)$ :

   $$\begin{align*} \cos a+ka &\leqslant \cos b+kb \\ \cos a-\cos b &\leqslant k(b-a) \end{align*}$$

   De plus, la fonction cosinus est décroissante sur $[0\,;1]$, donc $\cos a-\cos b\geqslant0$. Ainsi $\left|\cos a-\cos b\right|\leqslant k\left|a-b\right|$. Si ~a>b~, on échange les rôles de ~a~ et ~b~, ce qui ne change pas les valeurs absolues. **L'inégalité est vraie pour tous réels ~a~ et ~b~ de $[0\,;1]$.**

3.
   a. **Les termes restent dans $[0\,;1]$.** C'est vrai pour $u_0$. Si $0\leqslant u_n\leqslant1$, alors $\cos 1\leqslant\cos(u_n)\leqslant1$, car la fonction cosinus est décroissante sur $[0\,;1]$. Or $\cos 1>0$, donc $0\leqslant u_{n+1}\leqslant1$. Par récurrence, tous les termes sont dans $[0\,;1]$.

      **L'écart avec $\alpha$.** On montre par récurrence que $\left|u_n-\alpha\right|\leqslant k^n$ pour tout entier naturel ~n~. Pour ~n=0~, $u_0$ et $\alpha$ sont dans $[0\,;1]$, donc $\left|u_0-\alpha\right|\leqslant1=k^0$. Si l'inégalité est vraie pour un entier naturel ~n~, on applique la question 2) à $u_n$ et $\alpha$, avec $\alpha=\cos\alpha$ :

      $$\begin{align*} \left|u_{n+1}-\alpha\right| &= \left|\cos(u_n)-\cos\alpha\right| \\ &\leqslant k\left|u_n-\alpha\right| \\ &\leqslant k\times k^n=k^{n+1} \end{align*}$$

      L'inégalité est donc vraie pour ~n+1~, et par récurrence pour tout entier naturel ~n~.

      Or $0<\sin 1<\sin\dfrac{\pi}{2}$, donc $0<k<1$ et $k^n$ tend vers ~0~. D'après le théorème des gendarmes, **la suite $(u_n)$ converge vers $\alpha$**.

      **Le nombre d'appuis.** Il suffit que $k^n\leqslant10^{-6}$, c'est-à-dire $n\ln k\leqslant\ln(10^{-6})$. Comme $\ln k<0$ :

      $$n\geqslant\dfrac{\ln(10^{-6})}{\ln k}\approx80.04$$

      **On est sûr du résultat après ~81~ appuis.** En pratique, il en faut souvent moins : en partant de ~1~, une boucle en Python montre que ~32~ appuis suffisent. Près de $\alpha$, la dérivée du cosinus est proche de $-\sin\alpha\approx-0.674$, donc chaque appui multiplie l'écart par environ ~0.674~, et non par $k\approx0.84$.
   b. Le nombre $u_1=\cos(u_0)$ est dans $[-1\,;1]$. La fonction cosinus est paire, donc $u_2=\cos(u_1)$ est aussi le cosinus d'un réel de $[0\,;1]$ : il est compris entre $\cos 1$ et ~1~, donc dans $[0\,;1]$. À partir de $u_2$, on est dans la situation de la question 3) a). **La suite converge vers $\alpha$ quel que soit le départ.**

4. La calculatrice affiche ~0.999847695~, puis ~0.999847742~, puis encore ~0.999847742~. **L'affichage ne bouge plus à partir du deuxième appui.**

   On refait le raisonnement avec la fonction $c$. Sa dérivée est $c'(x)=-\dfrac{\pi}{180}\sin\left(\dfrac{\pi x}{180}\right)$. Pour ~x~ dans $[0\,;1]$, ce sinus est compris entre ~0~ et ~1~, donc :

   $$-\dfrac{\pi}{180}\leqslant c'(x)\leqslant0$$

   La fonction $c$ est donc décroissante sur $[0\,;1]$, et la fonction $x\mapsto c(x)+\dfrac{\pi}{180}x$ y est croissante. Comme à la question 2), pour tous réels ~a~ et ~b~ de $[0\,;1]$ :

   $$\left|c(a)-c(b)\right|\leqslant\dfrac{\pi}{180}\left|a-b\right|$$

   Comme $c$ est décroissante, ses valeurs sur $[0\,;1]$ sont comprises entre $c(1)\approx0.9998$ et $c(0)=1$ : elles restent dans $[0\,;1]$. On peut donc appliquer cette inégalité à chaque appui, avec $b=\beta$. Or $\dfrac{\pi}{180}\approx0.0175$. **L'écart avec $\beta$ est donc divisé au moins par ~57~ à chaque appui** : l'affichage se fixe presque tout de suite.
