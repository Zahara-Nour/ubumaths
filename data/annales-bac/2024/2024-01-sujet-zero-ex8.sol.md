1. **Affirmation 1 : fausse.**

   Pour l'appel `liste(6)`, la variable `i` prend les valeurs $0$, $1$, $2$, $3$, $4$ et $5$. La fonction renvoie donc la liste des termes $u_0$, $u_1$, $u_2$, $u_3$, $u_4$ et $u_5$. On les calcule :

   $$\begin{array}{rcl}u_0&=&0\\
   u_1&=&3\times0+1=1\\
   u_2&=&3\times1+1=4\\
   u_3&=&3\times4+1=13\\
   u_4&=&3\times13+1=40\\
   u_5&=&3\times40+1=121\end{array}$$

   L'appel renvoie `[0, 1, 4, 13, 40, 121]`. Le cinquième nombre est $40$, et non $42$.
2. **Affirmation 2 : vraie.**

   On démontre par récurrence la propriété $\mathcal{P}(n)$ : $u_n=\dfrac{1}{2}\times3^n-\dfrac{1}{2}$.
   - **Initialisation.** $u_0=0$ et $\dfrac{1}{2}\times3^0-\dfrac{1}{2}=\dfrac{1}{2}-\dfrac{1}{2}=0$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n=\dfrac{1}{2}\times3^n-\dfrac{1}{2}$. Alors :

     $$u_{n+1}=3u_n+1=\dfrac{1}{2}\times3\times3^n-\dfrac{3}{2}+1$$

     Comme $3\times3^n=3^{n+1}$ et $-\dfrac{3}{2}+1=-\dfrac{1}{2}$, on obtient :

     $$u_{n+1}=\dfrac{1}{2}\times3^{n+1}-\dfrac{1}{2}$$

     Donc $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $u_n=\dfrac{1}{2}\times3^n-\dfrac{1}{2}$.
3. **Affirmation 3 : vraie.**

   Soit $n$ un entier naturel. D'après la relation de récurrence :

   $$u_{n+1}-u_n=3u_n+1-u_n=2u_n+1$$

   On remplace $u_n$ par l'expression de l'affirmation 2 :

   $$2u_n+1=2\left(\dfrac{1}{2}\times3^n-\dfrac{1}{2}\right)+1=3^n$$

   Donc $u_{n+1}-u_n=3^n$, qui est bien une puissance de $3$.
