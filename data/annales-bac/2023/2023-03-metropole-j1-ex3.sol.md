**Partie A**

1. On utilise la relation de récurrence :

   $$\begin{array}{rcl}u_2&=&0{,}9\times3+1{,}3=4\\
   u_3&=&0{,}9\times4+1{,}3=4{,}9\end{array}$$

   **Interprétation :** selon ce modèle, il y a $400$ questions sur la FAQ le deuxième mois et $490$ le troisième mois.
2. On note $\mathcal{P}(n)$ la propriété : $u_n=13-\dfrac{100}{9}\times0{,}9^n$.
   - **Initialisation.** Pour $n=1$, on a $13-\dfrac{100}{9}\times0{,}9=13-10=3$, et $u_1=3$. Donc $\mathcal{P}(1)$ est vraie.
   - **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie. Alors :

     $$\begin{array}{rcl}u_{n+1}&=&0{,}9\,u_n+1{,}3\\
     &=&0{,}9\left(13-\tfrac{100}{9}\times0{,}9^n\right)+1{,}3\\
     &=&11{,}7-\tfrac{100}{9}\times0{,}9^{n+1}+1{,}3\\
     &=&13-\tfrac{100}{9}\times0{,}9^{n+1}\end{array}$$

     Donc $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier $n\geqslant1$, $u_n=13-\dfrac{100}{9}\times0{,}9^n$.
3. Soit $n\geqslant1$ un entier. On étudie le signe de $u_{n+1}-u_n$ :

   $$\begin{array}{rcl}u_{n+1}-u_n&=&-\tfrac{100}{9}\times0{,}9^{n+1}+\tfrac{100}{9}\times0{,}9^n\\
   &=&\tfrac{100}{9}\times0{,}9^n\times(1-0{,}9)\\
   &=&\tfrac{10}{9}\times0{,}9^n\end{array}$$

   Ce nombre est strictement positif, donc $u_{n+1}>u_n$. La suite $(u_n)$ est croissante.
4. La boucle calcule les termes de la suite tant que $u_n\leqslant8{,}5$. La valeur renvoyée est donc le plus petit entier $n$ tel que $u_n>8{,}5$.

   À la calculatrice, $u_8\approx8{,}22$ et $u_9\approx8{,}70$. Comme la suite est croissante, tous les termes jusqu'à $u_8$ sont inférieurs à $8{,}5$. L'appel `seuil(8.5)` renvoie donc $9$.

   **Interprétation :** selon ce modèle, c'est le neuvième mois que la FAQ contient pour la première fois plus de $850$ questions.

**Partie B**

1. $v_1=9-6\,\mathrm{e}^0=3$ : la valeur arrondie au centième est $3{,}00$.

   $v_2=9-6\,\mathrm{e}^{-0{,}19}\approx4{,}04$.
2. On isole l'exponentielle, puis on utilise la croissance de la fonction $\ln$. Pour tout entier $n\geqslant1$ :

   $$\begin{array}{rcl}v_n>8{,}5&\iff&-6\,\mathrm{e}^{-0{,}19(n-1)}>-0{,}5\\
   &\iff&\mathrm{e}^{-0{,}19(n-1)}<\tfrac{1}{12}\\
   &\iff&-0{,}19(n-1)<-\ln(12)\\
   &\iff&n-1>\tfrac{\ln(12)}{0{,}19}\\
   &\iff&n>1+\tfrac{\ln(12)}{0{,}19}\end{array}$$

   Le sens change à chaque division par un nombre négatif : d'abord $-6$, puis $-0{,}19$.

   Or $1+\dfrac{\ln(12)}{0{,}19}\approx14{,}08$. La plus petite valeur de $n$ est donc $15$.

**Partie C**

1. Le nombre de questions dépasse $850$ lorsque le terme de la suite dépasse $8{,}5$.
   - Avec la première modélisation, cela arrive au neuvième mois (question **A.4**).
   - Avec la seconde, cela arrive au quinzième mois (question **B.2**).

   C'est donc **la première modélisation** qui conduit à modifier le site le plus tôt.
2. On compare les limites des deux suites.

   **Première modélisation.** Comme $-1<0{,}9<1$, on a $\lim\limits_{n\to+\infty}0{,}9^n=0$. Donc $\lim\limits_{n\to+\infty}u_n=13$.

   **Seconde modélisation.** On a $\lim\limits_{n\to+\infty}\left(-0{,}19(n-1)\right)=-\infty$ et $\lim\limits_{X\to-\infty}\mathrm{e}^X=0$. Par composition, $\lim\limits_{n\to+\infty}\mathrm{e}^{-0{,}19(n-1)}=0$. Donc $\lim\limits_{n\to+\infty}v_n=9$.

   À long terme, le nombre de questions se rapproche de $1\,300$ avec la première modélisation et de $900$ avec la seconde. C'est donc **la première modélisation** qui donne le plus grand nombre de questions.
