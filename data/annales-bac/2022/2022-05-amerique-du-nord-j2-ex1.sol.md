1. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   A_1:0.5
     A_2:0.84
     B_2:0.16
   B_1:0.5
     A_2:0.24
     B_2:0.76
   ```
2.
   1. Les évènements $A_1$ et $B_1$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}a_2&=&P(A_1\cap A_2)+P(B_1\cap A_2)\\
      &=&0{,}5\times0{,}84+0{,}5\times0{,}24\\
      &=&0{,}42+0{,}12\\
      &=&0{,}54.\end{array}$$
   2. On cherche la probabilité de $B_1$ sachant $A_2$ :

      $$P_{A_2}(B_1)=\dfrac{P(B_1\cap A_2)}{P(A_2)}=\dfrac{0{,}12}{0{,}54}\approx0{,}222.$$
3. Soit $n$ un entier naturel non nul.

   ```probtree
   A_n:a_n
     A_{n+1}:0.84
     B_{n+1}:0.16
   B_n:1-a_n
     A_{n+1}:0.24
     B_{n+1}:0.76
   ```

   1. L'arbre complété est ci-dessus. Le vélo se trouve au point A ou au point B le $n\text{-ième}$ matin, donc $P(B_n)=1-a_n$. D'un matin au suivant, les probabilités sont celles de l'étude statistique.
   2. Les évènements $A_n$ et $B_n$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}a_{n+1}&=&a_n\times0{,}84+(1-a_n)\times0{,}24\\
      &=&0{,}84\,a_n+0{,}24-0{,}24\,a_n\\
      &=&0{,}6\,a_n+0{,}24.\end{array}$$
4. On note $\mathcal{P}(n)$ la propriété : $a_n=0{,}6-0{,}1\times0{,}6^{n-1}$.
   - **Initialisation.** Pour $n=1$, $0{,}6-0{,}1\times0{,}6^{0}=0{,}6-0{,}1=0{,}5$, et $a_1=0{,}5.$ Donc $\mathcal{P}(1)$ est vraie.
   - **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $a_n=0{,}6-0{,}1\times0{,}6^{n-1}$. Alors :

     $$\begin{array}{rcl}a_{n+1}&=&0{,}6\,a_n+0{,}24\\
     &=&0{,}6\left(0{,}6-0{,}1\times0{,}6^{n-1}\right)\\
     &&+\;0{,}24\\
     &=&0{,}36-0{,}1\times0{,}6^{n}+0{,}24\\
     &=&0{,}6-0{,}1\times0{,}6^{n}\end{array}$$

     C'est l'égalité voulue au rang $n+1$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel non nul $n$, $a_n=0{,}6-0{,}1\times0{,}6^{n-1}$.
5. Comme $-1<0{,}6<1$, on a $\lim\limits_{n\to+\infty}0{,}6^{n-1}=0$. Par produit, puis par somme :

   $$\lim\limits_{n\to+\infty}a_n=0{,}6.$$

   **Interprétation :** au bout d'un grand nombre de jours, la probabilité que le vélo se trouve le matin au point A est proche de $0{,}6$. À long terme, environ $60\,\%$ des vélos de la société se trouvent donc chaque matin au point A.
6. On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}a_n\geqslant0{,}599&\iff&0{,}1\times0{,}6^{n-1}\leqslant0{,}001\\
   &\iff&0{,}6^{n-1}\leqslant0{,}01\\
   &\iff&(n-1)\ln(0{,}6)\leqslant\ln(0{,}01)\end{array}$$

   On divise par $\ln(0{,}6)$, qui est négatif car $0{,}6<1$ : le sens de l'inégalité change.

   $$a_n\geqslant0{,}599\iff n-1\geqslant\dfrac{\ln(0{,}01)}{\ln(0{,}6)}$$

   À la calculatrice, $\dfrac{\ln(0{,}01)}{\ln(0{,}6)}\approx9{,}02$. Donc $n\geqslant10{,}02$ environ, et le plus petit entier qui convient est $n=11$.

   **Interprétation :** c'est à partir du onzième matin que la probabilité que le vélo se trouve au point A est supérieure ou égale à $0{,}599$.
