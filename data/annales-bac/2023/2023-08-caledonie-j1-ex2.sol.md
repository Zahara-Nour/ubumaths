1.
   1. On applique la relation de récurrence avec $n=0$ :

      $$u_1=5u_0-4\times0-3=5\times3-3=12.$$
   2. On applique la relation de récurrence avec $n=1$ :

      $$\begin{array}{rcl}u_2&=&5u_1-4\times1-3\\
      &=&5\times12-4-3\\
      &=&53.\end{array}$$
   3. À la calculatrice, on obtient $u_3=254$ et $u_4=1\,255$. La suite $(u_n)$ semble croissante et sa limite semble être $+\infty$.
2.
   1. On note $\mathcal{P}(n)$ la propriété : $u_n\geqslant n+1$.
      - **Initialisation.** $u_0=3$ et $0+1=1$. Comme $3\geqslant1$, $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\geqslant n+1$. On multiplie par $5$, qui est positif, puis on ajoute $-4n-3$ :

        $$\begin{array}{rcl}u_{n+1}&=&5u_n-4n-3\\
        &\geqslant&5(n+1)-4n-3\\
        &=&n+2\end{array}$$

        Donc $u_{n+1}\geqslant(n+1)+1$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** On a $u_n\geqslant n+1$ pour tout entier naturel $n$.
   2. $\lim\limits_{n\to+\infty}(n+1)=+\infty$ et $u_n\geqslant n+1$ pour tout entier naturel $n$. Par comparaison :

      $$\lim\limits_{n\to+\infty}u_n=+\infty.$$
3.
   1. Soit $n$ un entier naturel. On exprime $v_{n+1}$ en fonction de $v_n$ :

      $$\begin{array}{rcl}v_{n+1}&=&u_{n+1}-(n+1)-1\\
      &=&5u_n-4n-3-n-2\\
      &=&5u_n-5n-5\\
      &=&5(u_n-n-1)\\
      &=&5v_n\end{array}$$

      La suite $(v_n)$ est donc géométrique de raison $5$. Son premier terme est $v_0=u_0-0-1=2$.
   2. Pour tout entier naturel $n$, $v_n=v_0\times5^n=2\times5^n$.
   3. Par définition, $v_n=u_n-n-1$, donc $u_n=v_n+n+1$. On obtient, pour tout entier naturel $n$ :

      $$u_n=2\times5^n+n+1.$$
   4. Soit $n$ un entier naturel. On étudie le signe de $u_{n+1}-u_n$. Comme $u_{n+1}=2\times5^{n+1}+n+2$ :

      $$\begin{array}{rcl}u_{n+1}-u_n&=&2\times5^{n+1}-2\times5^n+1\\
      &=&2\times5^n\times(5-1)+1\\
      &=&8\times5^n+1\end{array}$$

      Ce nombre est strictement positif : la suite $(u_n)$ est strictement croissante.
4.
   1. La boucle doit continuer tant que $u_n$ n'a pas atteint $10^7$, c'est-à-dire tant que $u_n<10^7$. À chaque tour, on calcule le terme suivant avec la relation de récurrence :

      ```python
      def suite():
          u = 3
          n = 0
          while u < 10**7:
              u = 5*u - 4*n - 3
              n = n + 1
          return n
      ```

      La ligne qui change `u` est placée avant celle qui change `n` : elle utilise donc bien le rang $n$ du terme $u_n$.
   2. On calcule les termes autour du seuil avec l'expression de la question 3 :

      $$\begin{array}{rcl}u_9&=&2\times5^9+10=3\,906\,260\\
      u_{10}&=&2\times5^{10}+11=19\,531\,261\end{array}$$

      Donc $u_9<10^7$ et $u_{10}\geqslant10^7$. Comme la suite est croissante, le plus petit entier cherché est $10$ : la fonction renvoie $10$.
