**Partie A**

1. Le 1er janvier 2026 correspond à $n=1$ :

   $$u_1=0{,}93\times u_0=0{,}93\times6=5{,}58$$

   Selon ce modèle, la population est de $5\,580$ individus.
2. La suite $(u_n)$ est géométrique de premier terme $u_0=6$ et de raison $0{,}93$. Donc, pour tout entier naturel $n$ :

   $$u_n=6\times0{,}93^n.$$
3. Comme $-1<0{,}93<1$, on a $\lim\limits_{n\to+\infty}0{,}93^n=0$. Par produit :

   $$\lim\limits_{n\to+\infty}u_n=0.$$

   **Interprétation :** à long terme, la population du milieu A va disparaître.

**Partie B**

1. Le 1er janvier 2026 correspond à $n=1$ :

   $$\begin{array}{rcl}v_1&=&-0{,}05\times6^2+1{,}1\times6\\
   &=&-1{,}8+6{,}6\\
   &=&4{,}8\end{array}$$

   Selon ce modèle, la population est de $4\,800$ individus.
2. La fonction $f$ est un polynôme, donc dérivable. Pour tout $x\geqslant0$ :

   $$f'(x)=-0{,}1x+1{,}1$$

   Si $0\leqslant x\leqslant11$, alors $-0{,}1x\geqslant-1{,}1$, donc $f'(x)\geqslant0$. La fonction $f$ est croissante sur $[0\,;\,11]$.
3. On remarque que $v_{n+1}=f(v_n)$ pour tout entier naturel $n$. On note $\mathcal{P}(n)$ la propriété : $2\leqslant v_{n+1}\leqslant v_n\leqslant6$.
   - **Initialisation.** $v_0=6$ et $v_1=4{,}8$. On a bien $2\leqslant v_1\leqslant v_0\leqslant6$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie :

     $$2\leqslant v_{n+1}\leqslant v_n\leqslant6$$

     Ces nombres sont dans l'intervalle $[0\,;\,11]$, où $f$ est croissante. Elle conserve donc l'ordre :

     $$f(2)\leqslant f(v_{n+1})\leqslant f(v_n)\leqslant f(6)$$

     Or $f(2)=-0{,}2+2{,}2=2$ et $f(6)=4{,}8$. Donc :

     $$2\leqslant v_{n+2}\leqslant v_{n+1}\leqslant4{,}8\leqslant6$$

     $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $2\leqslant v_{n+1}\leqslant v_n\leqslant6$.
4. D'après la question précédente, la suite $(v_n)$ est décroissante, car $v_{n+1}\leqslant v_n$, et minorée par $2$. D'après le théorème de convergence des suites monotones, elle converge vers une limite $\ell$.
5.
   1. La fonction $f$ est continue, car c'est un polynôme. Comme $v_{n+1}=f(v_n)$ et que $(v_n)$ converge vers $\ell$, la limite vérifie $f(\ell)=\ell$. On résout cette équation :

      $$\begin{array}{rcl}f(\ell)=\ell&\iff&-0{,}05\ell^2+1{,}1\ell=\ell\\
      &\iff&-0{,}05\ell^2+0{,}1\ell=0\\
      &\iff&-0{,}05\ell(\ell-2)=0\\
      &\iff&\ell=0\text{ ou }\ell=2\end{array}$$

      Or $v_n\geqslant2$ pour tout $n$, donc $\ell\geqslant2$ par passage à la limite. Ainsi $\ell=2$.
   2. À long terme, la population du milieu B se rapproche de $2\,000$ individus.

**Partie C**

1. $3\,000$ individus correspondent à $u_n=3$. On résout l'inéquation, en utilisant la stricte croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}u_n<3&\iff&6\times0{,}93^n<3\\
   &\iff&0{,}93^n<0{,}5\\
   &\iff&n\ln(0{,}93)<\ln(0{,}5)\\
   &\iff&n>\dfrac{\ln(0{,}5)}{\ln(0{,}93)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}93)$, qui est négatif.

   Or $\dfrac{\ln(0{,}5)}{\ln(0{,}93)}\approx9{,}55$. Le plus petit entier qui convient est $n=10$, et $2025+10=2035$.

   La population du milieu A sera strictement inférieure à $3\,000$ individus à partir de l'année **2035**.
2. À la calculatrice, $v_5\approx3{,}14$ et $v_6\approx2{,}96$. Comme la suite $(v_n)$ est décroissante, $v_n<3$ à partir de $n=6$, et $2025+6=2031$.

   La population du milieu B sera strictement inférieure à $3\,000$ individus à partir de l'année **2031**.
3. La suite $(u_n)$ converge vers $0$. L'intervalle $]-1\,;\,2[$ contient $0$, donc il contient tous les termes $u_n$ à partir d'un certain rang : à partir de ce rang, $u_n<2$.

   Or $v_n\geqslant2$ pour tout entier naturel $n$. À partir de ce rang, on a donc $u_n<2\leqslant v_n$ : la population du milieu B dépasse celle du milieu A.
4.
   1. La boucle doit continuer tant que la population du milieu B n'est pas strictement supérieure à celle du milieu A, c'est-à-dire tant que $v_n\leqslant u_n$ :

      ```python
      n = 0
      u = 6
      v = 6
      while v <= u:
          u = 0.93*u
          v = -0.05*v**2 + 1.1*v
          n = n + 1
      print(2025 + n)
      ```

      L'inégalité est large : au départ, `u` et `v` sont égaux, et la boucle doit commencer.
   2. On calcule les termes des deux suites à la calculatrice. Jusqu'à $n=12$, on a $v_n\leqslant u_n$. Les dernières valeurs utiles sont :

      | $n$ | $u_n$ | $v_n$ |
      |:-:|:-:|:-:|
      | $11$ | $2{,}701$ | $2{,}464$ |
      | $12$ | $2{,}512$ | $2{,}406$ |
      | $13$ | $2{,}336$ | $2{,}358$ |

      La boucle s'arrête pour $n=13$. Comme $2025+13=2038$, le programme affiche **2038**.
