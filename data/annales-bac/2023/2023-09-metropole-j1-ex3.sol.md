**Partie A**

1. L'énoncé donne $p_A(T)=0{,}97$ et $p_{\overline{A}}\left(\overline{T}\right)=0{,}957$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   A:x
     T:0.97
     \overline{T}:0.03
   \overline{A}:1-x
     T:0.043
     \overline{T}:0.957
   ```
2.
   1. Les évènements $A$ et $\overline{A}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}p(T)&=&p(A\cap T)+p\left(\overline{A}\,\cap\,T\right)\\
      &=&x\times0{,}97+(1-x)\times0{,}043\\
      &=&0{,}97x+0{,}043-0{,}043x\\
      &=&0{,}927x+0{,}043.\end{array}$$
   2. L'énoncé dit que $20\,\%$ des individus ont un test positif, donc $p(T)=0{,}2$. On résout :

      $$\begin{array}{rcl}0{,}927x+0{,}043&=&0{,}2\\
      0{,}927x&=&0{,}157\\
      x&=&\dfrac{0{,}157}{0{,}927}\end{array}$$

      La probabilité que l'individu choisi soit allergique est donc $p(A)\approx0{,}169$.
3. On cherche la probabilité de $A$ sachant $T$ :

   $$p_T(A)=\dfrac{p(A\cap T)}{p(T)}=\dfrac{0{,}97\,x}{0{,}2}$$

   Avec $x=\dfrac{0{,}157}{0{,}927}$, on obtient $p_T(A)\approx0{,}821$.

   Cette probabilité est supérieure à $0{,}8$ : l'affirmation est justifiée.

**Partie B**

1. On répète $150$ fois, de façon indépendante, la même épreuve à deux issues : l'habitant est allergique, avec la probabilité $0{,}08$, ou il ne l'est pas. La variable aléatoire $X$ compte le nombre de personnes allergiques.

   $X$ suit donc la loi binomiale de paramètres $n=150$ et $p=0{,}08$.
2. On cherche $p(X=20)$ :

   $$p(X=20)=\dbinom{150}{20}\times0{,}08^{20}\times0{,}92^{130}$$

   À la calculatrice, $p(X=20)\approx0{,}008$.
3. Comme $10\,\%$ de $150$ font $15$, on cherche $p(X\geqslant15)$. Avec l'évènement contraire :

   $$p(X\geqslant15)=1-p(X\leqslant14)$$

   À la calculatrice, $p(X\geqslant15)\approx0{,}220$.
