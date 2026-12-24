1. La fonction $f$ est dérivable sur $\mathbb{R}$ et, pour tout réel $x$ :

   $$f'(x)=\dfrac{3}{2}x-2$$

   On a $f'(x)=0$ pour $x=2\times\tfrac{2}{3}=\tfrac{4}{3}$, et $f'(x)>0$ pour $x>\tfrac{4}{3}$. De plus :

   $$f\left(\dfrac{4}{3}\right)=\dfrac{3}{4}\times\dfrac{16}{9}-\dfrac{8}{3}+3=\dfrac{5}{3}$$

   ```variation
   variable: x
   domain: -inf, 4/3, +inf

   sign: f'(x)
     -inf,4/3: -
     4/3: z
     4/3,+inf: +

   variation: f(x)
     -inf: \;, top
     4/3: 5/3, bottom
     +inf: \;, top
   ```
2. Soit $x$ un réel de l'intervalle $\left[\tfrac{4}{3}\,;\,2\right]$. La fonction $f$ est croissante sur cet intervalle, donc :

   $$f\left(\dfrac{4}{3}\right)\leqslant f(x)\leqslant f(2)$$

   Or $f\left(\tfrac{4}{3}\right)=\tfrac{5}{3}$ et $f(2)=3-4+3=2$. Donc $\tfrac{5}{3}\leqslant f(x)\leqslant2$. Comme $\tfrac{4}{3}\leqslant\tfrac{5}{3}$, le nombre $f(x)$ appartient bien à $\left[\tfrac{4}{3}\,;\,2\right]$.
3. Soit $x$ un réel. D'une part :

   $$f(x)-x=\dfrac{3}{4}x^2-3x+3$$

   D'autre part :

   $$\begin{array}{rcl}\tfrac{3}{4}(x-2)^2&=&\tfrac{3}{4}\left(x^2-4x+4\right)\\
   &=&\tfrac{3}{4}x^2-3x+3\end{array}$$

   Donc $f(x)-x=\tfrac{3}{4}(x-2)^2$. Un carré est positif ou nul, donc $f(x)-x\geqslant0$, c'est-à-dire $x\leqslant f(x)$.

4.
   1. Pour utiliser les variations de $f$, on démontre une propriété un peu plus précise, notée $\mathcal{P}(n)$ : $\tfrac{4}{3}\leqslant u_n\leqslant u_{n+1}\leqslant2$.
      - **Initialisation.** Par hypothèse, $\tfrac{4}{3}\leqslant u_0\leqslant2$. D'après la question **3**, $u_0\leqslant f(u_0)$, c'est-à-dire $u_0\leqslant u_1$. D'après la question **2**, $f(u_0)\leqslant2$, c'est-à-dire $u_1\leqslant2$. Donc $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $\tfrac{4}{3}\leqslant u_n\leqslant u_{n+1}\leqslant2$. La fonction $f$ est croissante sur $\left[\tfrac{4}{3}\,;\,2\right]$, donc :

        $$f\left(\dfrac{4}{3}\right)\leqslant f(u_n)\leqslant f(u_{n+1})\leqslant f(2)$$

        c'est-à-dire $\tfrac{5}{3}\leqslant u_{n+1}\leqslant u_{n+2}\leqslant2$. Comme $\tfrac{4}{3}\leqslant\tfrac{5}{3}$, $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout $n\in\mathbb{N}$, on a $\tfrac{4}{3}\leqslant u_n\leqslant u_{n+1}\leqslant2$. En particulier, $u_n\leqslant u_{n+1}\leqslant2$.
   2. D'après la question précédente, la suite $(u_n)$ est croissante et majorée par $2$. Toute suite croissante et majorée converge, donc $(u_n)$ est convergente.
   3. On note $\ell$ la limite de $(u_n)$. La fonction $f$ est continue sur $\mathbb{R}$ et $u_{n+1}=f(u_n)$ pour tout $n$, donc $\ell=f(\ell)$.

      D'après la question **3**, $f(\ell)-\ell=\tfrac{3}{4}(\ell-2)^2$. L'égalité $f(\ell)-\ell=0$ donne $(\ell-2)^2=0$, donc $\ell=2$.

      La limite de la suite $(u_n)$ est égale à $2$.
5. La boucle doit continuer tant que $u_n$ est strictement inférieur à $100$. À chaque passage, `u` prend la valeur du terme suivant et `n` augmente de $1$.

   ```python
   def seuil():
       u = 3
       n = 0
       while u < 100:
           u = 3/4*u**2 - 2*u + 3
           n = n + 1
       return n
   ```

   *Vérification :* à la calculatrice, $u_3\approx18{,}3$ et $u_4\approx218{,}3$, donc la fonction renvoie $4$.
6. On raisonne par l'absurde. Supposons que la suite $(u_n)$ converge vers un réel $\ell$.

   Comme à la question **4.c)**, la fonction $f$ est continue et $u_{n+1}=f(u_n)$, donc $\ell=f(\ell)$. On en déduit que $\ell=2$.

   Or, d'après la question **3**, $u_n\leqslant f(u_n)$, c'est-à-dire $u_n\leqslant u_{n+1}$, pour tout entier naturel $n$. La suite $(u_n)$ est donc croissante, et $u_n\geqslant u_0$ pour tout $n$. En passant à la limite, $\ell\geqslant u_0$. Comme $u_0>2$, on obtient $\ell>2$.

   C'est une contradiction avec $\ell=2$. La suite $(u_n)$ n'est donc pas convergente.
