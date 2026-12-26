1.
   1. On calcule $u_1$ :

      $$u_1=8-\ln\left(\dfrac{8}{4}\right)=8-\ln(2)$$

      À la calculatrice, $u_1\approx7{,}31$. En remplaçant $u_1$ par sa valeur dans $u_2=u_1-\ln\left(\dfrac{u_1}{4}\right)$, on obtient $u_2\approx6{,}70$.
   2. Au départ, `u` contient $u_0$ et `S` contient $0$. À chaque tour de boucle, on ajoute à `S` le terme contenu dans `u`, puis `u` prend la valeur du terme suivant.

      Après 10 tours, `S` contient la somme des 10 premiers termes de la suite :

      $$u_0+u_1+\cdots+u_9\approx58{,}44.$$
   3. La moyenne des $k$ premiers termes est leur somme divisée par $k$, avec $k\geqslant1$. On modifie la dernière ligne :

      ```python
      def mystere(k):
          u = 8
          S = 0
          for i in range(k):
              S = S + u
              u = u - log(u / 4)
          return S / k
      ```
2. Pour tout réel $x>0$, on a $\ln\left(\dfrac{x}{4}\right)=\ln(x)-\ln(4)$, donc :

   $$f(x)=x-\ln(x)+\ln(4)$$

   La fonction $f$ est dérivable sur $]0\,;\,+\infty[$ et :

   $$f'(x)=1-\dfrac{1}{x}=\dfrac{x-1}{x}$$

   Comme $x>0$, $f'(x)$ a le signe de $x-1$. Il est négatif sur $]0\,;\,1[$, nul en $1$ et positif sur $]1\,;\,+\infty[$.

   ```variation
   variable: x
   domain: ]0, 1, +inf

   sign: f'(x)
     0: ||
     0,1: -
     1: z
     1,+inf: +

   variation: f(x)
     0: ||, right, \;, top
     1: 1+\ln(4), bottom
     +inf: \;, top
   ```

   La fonction $f$ est décroissante sur $]0\,;\,1]$ et croissante sur $[1\,;\,+\infty[$. Son minimum est atteint en $1$ et vaut :

   $$f(1)=1-\ln\left(\dfrac{1}{4}\right)=1+\ln(4).$$
3.
   1. On note $\mathcal{P}(n)$ la propriété : $1\leqslant u_{n+1}\leqslant u_n.$
      - **Initialisation.** $u_0=8$ et $u_1=8-\ln(2)\approx7{,}31$. On a bien $1\leqslant u_1\leqslant u_0$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $1\leqslant u_{n+1}\leqslant u_n$. La fonction $f$ est croissante sur $[1\,;\,+\infty[$, donc :

        $$f(1)\leqslant f(u_{n+1})\leqslant f(u_n)$$

        c'est-à-dire :

        $$1+\ln(4)\leqslant u_{n+2}\leqslant u_{n+1}$$

        Or $\ln(4)>0$, donc $1\leqslant1+\ln(4)$. On obtient $1\leqslant u_{n+2}\leqslant u_{n+1}$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** On a $1\leqslant u_{n+1}\leqslant u_n$ pour tout entier naturel $n$.
   2. D'après la question précédente, la suite $(u_n)$ est décroissante et minorée par $1$. D'après le théorème de convergence monotone, elle converge vers un réel $\ell$.
   3. Soit $x>0$. On résout :

      $$\begin{array}{rcl}f(x)=x&\iff&-\ln\left(\tfrac{x}{4}\right)=0\\
      &\iff&\tfrac{x}{4}=1\\
      &\iff&x=4\end{array}$$

      L'équation $f(x)=x$ a une unique solution : $4$.
   4. Pour tout entier naturel $n$, $u_n\geqslant1$, donc $\ell\geqslant1$. La fonction $f$ est dérivable, donc continue, sur $]0\,;\,+\infty[$, qui contient $\ell$. Comme $u_{n+1}=f(u_n)$ pour tout $n$, la limite vérifie $f(\ell)=\ell$.

      D'après la question précédente, $\ell=4$.
