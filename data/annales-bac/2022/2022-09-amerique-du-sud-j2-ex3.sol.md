1. Une diminution de $10\,\%$ revient à multiplier par $1-0{,}1=0{,}9$. Au cours de l'année $2020+n$, l'effectif passe donc de $u_n$ à $0{,}9u_n.$ À la fin de l'année, on ajoute $100$ individus. Au début de l'année suivante, l'effectif est donc :

   $$u_{n+1}=0{,}9u_n+100.$$
2. On applique cette relation :

   $$u_1=0{,}9\times2\,000+100=1\,900$$

   puis

   $$u_2=0{,}9\times1\,900+100=1\,810.$$
3. On note $\mathcal{P}(n)$ la propriété : $1\,000<u_{n+1}\leqslant u_n$.
   - **Initialisation.** $u_0=2\,000$ et $u_1=1\,900$, donc $1\,000<u_1\leqslant u_0$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $1\,000<u_{n+1}\leqslant u_n$. On multiplie par $0{,}9$, qui est strictement positif :

     $$900<0{,}9u_{n+1}\leqslant0{,}9u_n$$

     On ajoute $100$ à chaque membre :

     $$1\,000<u_{n+2}\leqslant u_{n+1}$$

     Donc $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $1\,000<u_{n+1}\leqslant u_n$.
4. D'après la question 3, $u_{n+1}\leqslant u_n$ pour tout entier naturel $n$ : la suite $(u_n)$ est décroissante. De plus, tous ses termes sont supérieurs à $1\,000$ : elle est minorée. D'après le théorème de la limite monotone, la suite $(u_n)$ est convergente.
5.
   1. Soit $n$ un entier naturel :

      $$\begin{array}{rcl}v_{n+1}&=&u_{n+1}-1\,000\\
      &=&0{,}9u_n+100-1\,000\\
      &=&0{,}9u_n-900\\
      &=&0{,}9(u_n-1\,000)\\
      &=&0{,}9v_n\end{array}$$

      La suite $(v_n)$ est donc géométrique de raison $0{,}9$.
   2. Son premier terme est $v_0=2\,000-1\,000=1\,000$. Donc, pour tout entier naturel $n$, $v_n=1\,000\times0{,}9^n$. Or $u_n=v_n+1\,000$, donc :

      $$\begin{array}{rcl}u_n&=&1\,000\times0{,}9^n+1\,000\\
      &=&1\,000\left(1+0{,}9^n\right).\end{array}$$
   3. Comme $0<0{,}9<1$, on a $\lim\limits_{n\to+\infty}0{,}9^n=0$. Par somme et produit :

      $$\lim\limits_{n\to+\infty}u_n=1\,000.$$

      **Interprétation :** selon ce modèle, l'effectif de la population diminue et se rapproche, à long terme, de $1\,000$ individus.
6.
   1. On résout l'inéquation, en utilisant la stricte croissance de la fonction $\ln$ :

      $$\begin{array}{l}1\,000\left(1+0{,}9^n\right)\leqslant1\,020\\
      \iff1+0{,}9^n\leqslant1{,}02\\
      \iff0{,}9^n\leqslant0{,}02\\
      \iff n\ln(0{,}9)\leqslant\ln(0{,}02)\\
      \iff n\geqslant\dfrac{\ln(0{,}02)}{\ln(0{,}9)}\end{array}$$

      Le sens change à la dernière ligne, car on divise par $\ln(0{,}9)$, qui est négatif.

      Or $\dfrac{\ln(0{,}02)}{\ln(0{,}9)}\approx37{,}1$. Le plus petit entier $n$ qui convient est donc $38$.
   2. La boucle doit continuer tant que l'effectif est encore au-dessus du seuil, c'est-à-dire tant que $u>S$. À chaque tour, on calcule l'effectif de l'année suivante et on compte une année de plus.

      ```python
      def population(S):
          n = 0
          u = 2000

          while u > S:
              u = 0.9*u + 100
              n = n + 1
          return n
      ```

      *Vérification :* l'appel `population(1020)` renvoie $38$, la valeur trouvée à la question précédente.
