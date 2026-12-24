**Partie A**

1. La variable `u` contient d'abord $u_0=3$. À chaque tour de boucle, elle passe d'un terme au suivant.

   ```python
   def suite(n):
       u = 3
       for i in range(n):
           u = 4/(5 - u)
       return u
   ```
2. On calcule les deux premiers termes après $u_0$ :

   $$u_1=\dfrac{4}{5-3}=2\quad\text{puis}\quad u_2=\dfrac{4}{5-2}=\dfrac{4}{3}$$

   L'appel `suite(2)` renvoie la valeur de $u_2$. L'écriture décimale de $\dfrac{4}{3}$ est infinie : $1{,}333\ldots$ Python en affiche une valeur approchée, avec 16 décimales.
3. Les valeurs affichées diminuent quand $n$ augmente et se rapprochent de $1$. On conjecture que la suite $(u_n)$ est décroissante et qu'elle converge vers $1$.

**Partie B**

1. Pour tout réel $x$ de $]-\infty\,;\,5[$, on a $f(x)=4\times\dfrac{1}{5-x}$. La dérivée de $x\mapsto5-x$ est $-1$, donc :

   $$f'(x)=4\times\dfrac{-(-1)}{(5-x)^2}=\dfrac{4}{(5-x)^2}$$

   Ce nombre est strictement positif : la fonction $f$ est strictement croissante sur $]-\infty\,;\,5[$.
2. On note $\mathcal{P}(n)$ la propriété : $1\leqslant u_{n+1}\leqslant u_n\leqslant4$.
   - **Initialisation.** $u_0=3$ et $u_1=2$. Comme $1\leqslant2\leqslant3\leqslant4$, $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $1\leqslant u_{n+1}\leqslant u_n\leqslant4$. Ces nombres sont dans $]-\infty\,;\,5[$, où $f$ est croissante. Donc :

     $$f(1)\leqslant f(u_{n+1})\leqslant f(u_n)\leqslant f(4)$$

     Or $f(1)=\dfrac{4}{4}=1$ et $f(4)=\dfrac{4}{1}=4$, d'où :

     $$1\leqslant u_{n+2}\leqslant u_{n+1}\leqslant4$$

     Donc $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $1\leqslant u_{n+1}\leqslant u_n\leqslant4$.
3.
   1. Comme $x<5$, le nombre $5-x$ n'est pas nul. On peut donc multiplier les deux membres par $5-x$ en gardant l'équivalence :

      $$\begin{array}{rcl}f(x)=x&\iff&4=x(5-x)\\
      &\iff&4=5x-x^2\\
      &\iff&x^2-5x+4=0\end{array}$$
   2. D'après la question précédente, on résout $x^2-5x+4=0$. Le discriminant est $\Delta=(-5)^2-4\times1\times4=9$. Les racines sont :

      $$\dfrac{5-\sqrt{9}}{2}=1\quad\text{et}\quad\dfrac{5+\sqrt{9}}{2}=4$$

      Ces deux nombres appartiennent à $]-\infty\,;\,5[$. Les solutions de $f(x)=x$ sont donc $1$ et $4$.
4. D'après la question 2, pour tout entier naturel $n$, $u_{n+1}\leqslant u_n$ et $u_n\geqslant1$. La suite $(u_n)$ est décroissante et minorée par $1$ : d'après le théorème de convergence monotone, elle converge. On note $\ell$ sa limite.

   La suite est décroissante et ses termes sont supérieurs ou égaux à $1$, donc $1\leqslant u_n\leqslant u_0$ pour tout $n$. Comme $u_0=3$, on obtient par passage à la limite $1\leqslant\ell\leqslant3$.

   La fonction $f$ est dérivable, donc continue, sur $]-\infty\,;\,5[$, qui contient $\ell$. Comme $u_{n+1}=f(u_n)$ pour tout $n$, la limite vérifie $f(\ell)=\ell$. D'après la question 3, $\ell=1$ ou $\ell=4$.

   Or $\ell\leqslant3$, donc $\ell=1$ :

   $$\lim\limits_{n\to+\infty}u_n=1.$$
5. **Non.** Si $u_0=4$, alors $u_1=f(4)=4$. Si un terme est égal à $4$, le suivant l'est aussi, puisque $f(4)=4$. Par récurrence, tous les termes sont égaux à $4$.

   La suite serait donc constante. Elle convergerait vers $4$, et non vers $1$.
