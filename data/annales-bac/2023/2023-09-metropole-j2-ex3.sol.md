1. On applique la relation de récurrence avec $n=1$ :

   $$u_2=\dfrac{1}{\mathrm{e}}\left(1+\dfrac{1}{1}\right)u_1=\dfrac{1}{\mathrm{e}}\times2\times\dfrac{1}{\mathrm{e}}=\dfrac{2}{\mathrm{e}^2}.$$

   Puis avec $n=2$ :

   $$u_3=\dfrac{1}{\mathrm{e}}\left(1+\dfrac{1}{2}\right)u_2=\dfrac{1}{\mathrm{e}}\times\dfrac{3}{2}\times\dfrac{2}{\mathrm{e}^2}=\dfrac{3}{\mathrm{e}^3}.$$
2. La ligne $L_2$ donne à `u` la valeur du premier terme, $u_1$. La ligne $L_4$ applique la relation de récurrence : au passage numéro `i` dans la boucle, on calcule $u_{i+1}$ à partir de $u_i$.

   ```python
   def suite(n):
       u = 1/exp(1)
       for i in range(1, n):
           u = 1/exp(1)*(1 + 1/i)*u
       return u
   ```

   La fonction `exp` vient du module `math` : on écrit `from math import exp` avant la fonction.
3.
   1. Soit $n$ un entier naturel non nul. Comme $n\geqslant1$, on a $\dfrac{1}{n}\leqslant1$, donc $1+\dfrac{1}{n}\leqslant2$. Or $\mathrm{e}\approx2{,}718$, donc $2\leqslant\mathrm{e}$. On obtient :

      $$1+\dfrac{1}{n}\leqslant\mathrm{e}.$$
   2. Soit $n$ un entier naturel non nul. On divise l'inégalité précédente par $\mathrm{e}$, qui est strictement positif :

      $$\dfrac{1}{\mathrm{e}}\left(1+\dfrac{1}{n}\right)\leqslant1$$

      On multiplie par $u_n$, qui est strictement positif :

      $$\dfrac{1}{\mathrm{e}}\left(1+\dfrac{1}{n}\right)u_n\leqslant u_n$$

      Donc $u_{n+1}\leqslant u_n$ : la suite $(u_n)$ est décroissante.
   3. La suite $(u_n)$ est décroissante. Tous ses termes sont strictement positifs, donc elle est minorée par $0$. D'après le théorème de convergence des suites monotones, la suite $(u_n)$ est convergente.
4.
   1. On note $\mathcal{P}(n)$ la propriété : $u_n=\dfrac{n}{\mathrm{e}^{n}}$.
      - **Initialisation.** $u_1=\dfrac{1}{\mathrm{e}}=\dfrac{1}{\mathrm{e}^1}$ : $\mathcal{P}(1)$ est vraie.
      - **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n=\dfrac{n}{\mathrm{e}^{n}}$. On a $1+\dfrac{1}{n}=\dfrac{n+1}{n}$, donc :

        $$u_{n+1}=\dfrac{1}{\mathrm{e}}\times\dfrac{n+1}{n}\times\dfrac{n}{\mathrm{e}^{n}}$$

        On simplifie par $n$ :

        $$u_{n+1}=\dfrac{n+1}{\mathrm{e}\times\mathrm{e}^{n}}=\dfrac{n+1}{\mathrm{e}^{n+1}}$$

        Donc $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n$ non nul, $u_n=\dfrac{n}{\mathrm{e}^{n}}$.
   2. On écrit $u_n$ comme l'inverse d'un quotient connu :

      $$u_n=\dfrac{1}{\dfrac{\mathrm{e}^{n}}{n}}$$

      Par croissances comparées, $\lim\limits_{n\to+\infty}\dfrac{\mathrm{e}^{n}}{n}=+\infty$. Par passage à l'inverse :

      $$\lim\limits_{n\to+\infty}u_n=0.$$
