1. Avec $u_0=8$ :

   $$u_1=\dfrac{6\times8+2}{8+5}=\dfrac{50}{13}.$$
2.
   1. La fonction $f$ est dérivable sur $[0\,;\,+\infty[$ comme quotient de fonctions dérivables, car $x+5$ ne s'annule pas. Pour tout réel $x\geqslant0$ :

      $$\begin{array}{rcl}f'(x)&=&\dfrac{6(x+5)-(6x+2)\times1}{(x+5)^2}\\
      \;\\
      &=&\dfrac{28}{(x+5)^2}\end{array}$$

      Donc $f'(x)>0$ : $f$ est strictement croissante sur $[0\,;\,+\infty[$.

      Soit $x>2$. Comme $f$ est strictement croissante, $f(x)>f(2)$. Or $f(2)=\dfrac{14}{7}=2.$ Donc $f(x)>2$.
   2. On note $\mathcal{P}(n)$ la propriété : $u_n>2$.
      - **Initialisation.** $u_0=8$ et $8>2$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n>2.$ D'après la question précédente, $f(u_n)>2$, donc $u_{n+1}>2$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout $n\in\mathbb{N}$, on a $u_n>2$.
3.
   1. Soit $n$ un entier naturel. Comme $u_n>2$, le facteur $2-u_n$ est strictement négatif, tandis que $u_n+1$ et $u_n+5$ sont strictement positifs.

      D'après la règle des signes, $u_{n+1}-u_n<0$. La suite $(u_n)$ est donc décroissante.
   2. La suite $(u_n)$ est décroissante et minorée par $2$. D'après le théorème de convergence des suites monotones, elle est convergente.
4.
   1. $v_0=\dfrac{8-2}{8+1}=\dfrac{6}{9}=\dfrac{2}{3}$.
   2. Soit $n$ un entier naturel. On calcule d'abord $u_{n+1}-2$ :

      $$\begin{array}{rcl}u_{n+1}-2&=&\dfrac{6u_n+2-2(u_n+5)}{u_n+5}\\
      \;\\
      &=&\dfrac{4u_n-8}{u_n+5}=\dfrac{4(u_n-2)}{u_n+5}\end{array}$$

      puis $u_{n+1}+1$ :

      $$\begin{array}{rcl}u_{n+1}+1&=&\dfrac{6u_n+2+(u_n+5)}{u_n+5}\\
      \;\\
      &=&\dfrac{7u_n+7}{u_n+5}=\dfrac{7(u_n+1)}{u_n+5}\end{array}$$

      On divise la première égalité par la seconde. Les dénominateurs $u_n+5$ se simplifient :

      $$v_{n+1}=\dfrac{4(u_n-2)}{7(u_n+1)}=\dfrac{4}{7}v_n$$

      La suite $(v_n)$ est donc géométrique de raison $\dfrac{4}{7}$.
   3. La raison $\dfrac{4}{7}$ est comprise strictement entre $-1$ et $1$, donc :

      $$\lim\limits_{n\to+\infty}v_n=0.$$

      On exprime maintenant $u_n$ en fonction de $v_n$. Pour tout entier naturel $n$ :

      $$v_n=\dfrac{(u_n+1)-3}{u_n+1}=1-\dfrac{3}{u_n+1}$$

      Donc $\dfrac{3}{u_n+1}=1-v_n$. Ce nombre n'est pas nul, d'où $u_n+1=\dfrac{3}{1-v_n}$ et :

      $$u_n=\dfrac{3}{1-v_n}-1$$

      Comme $(v_n)$ tend vers $0$, $\dfrac{3}{1-v_n}$ tend vers $3$. Par somme :

      $$\lim\limits_{n\to+\infty}u_n=3-1=2.$$
5. La commande `seuil(2.001)` renvoie $14$.

   **Interprétation :** la boucle calcule les termes de la suite tant qu'ils sont strictement supérieurs à $2{,}001$. Le plus petit entier $n$ tel que $u_n\leqslant2{,}001$ est donc $14$. Comme la suite décroît vers $2$, à partir du rang $14$ l'écart entre $u_n$ et sa limite est inférieur ou égal à $0{,}001$.

   *Vérification :* à la calculatrice, $u_{13}\approx2{,}0014$ et $u_{14}\approx2{,}0008$.
