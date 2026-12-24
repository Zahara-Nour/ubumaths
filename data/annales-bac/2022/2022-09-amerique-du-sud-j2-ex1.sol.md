**Partie A**

1. D'après l'énoncé, $P(C_1)=0{,}5$ et $P(C_2)=0{,}3$, donc $P(C_3)=1-0{,}5-0{,}3=0{,}2$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   C_1:0.5
     D:0.01
     \overline{D}:0.99
   C_2:0.3
     D:0.005
     \overline{D}:0.995
   C_3:0.2
     D:0.04
     \overline{D}:0.96
   ```
2. On cherche la probabilité de $C_3\cap D$ :

   $$\begin{array}{rcl}P(C_3\cap D)&=&P(C_3)\times P_{C_3}(D)\\
   &=&0{,}2\times0{,}04\\
   &=&0{,}008.\end{array}$$
3. Les évènements $C_1$, $C_2$ et $C_3$ forment une partition de l'univers. D'après la formule des probabilités totales, $P(D)$ est la somme de trois probabilités :

   – $P(C_1\cap D)=0{,}5\times0{,}01=0{,}005$ ;

   – $P(C_2\cap D)=0{,}3\times0{,}005=0{,}0015$ ;

   – $P(C_3\cap D)=0{,}008$.

   Donc :

   $$P(D)=0{,}005+0{,}0015+0{,}008=0{,}0145.$$
4. On cherche $P_D(C_3)$, la probabilité de $C_3$ sachant $D$. Par définition :

   $$P_D(C_3)=\dfrac{P(C_3\cap D)}{P(D)}=\dfrac{0{,}008}{0{,}0145}\approx0{,}5517.$$

**Partie B**

1.
   1. La variable aléatoire $X$ suit la loi binomiale de paramètres $n=20$ et $p=0{,}0145$. Donc :

      $$P(X=3)=\dbinom{20}{3}\times0{,}0145^3\times0{,}9855^{17}$$

      À la calculatrice, $P(X=3)\approx0{,}0027$.
   2. La probabilité qu'un lot ne possède aucun composant défectueux est :

      $$P(X=0)=0{,}9855^{20}\approx0{,}7467.$$

      L'évènement « le lot possède au moins un composant défectueux » est l'évènement contraire de $X=0$ :

      $$P(X\geqslant1)=1-P(X=0)\approx0{,}2533.$$
2. Pour un lot de $n$ composants, $P(X=0)=0{,}9855^n$. On résout l'inéquation, en utilisant la stricte croissance de la fonction $\ln$ :

   $$\begin{array}{l}0{,}9855^n>0{,}85\\
   \iff n\ln(0{,}9855)>\ln(0{,}85)\\
   \iff n<\dfrac{\ln(0{,}85)}{\ln(0{,}9855)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}9855)$, qui est négatif.

   Or $\dfrac{\ln(0{,}85)}{\ln(0{,}9855)}\approx11{,}1$. La condition est donc remplie pour les entiers $n\leqslant11$, et seulement pour eux. **Le directeur a raison.**

   *Vérification :* $0{,}9855^{11}\approx0{,}8516$ et $0{,}9855^{12}\approx0{,}8392$.

**Partie C**

Soit $Y$ la variable aléatoire qui donne le coût de fabrication, en euros, d'un composant pris au hasard. Sa loi est donnée par le tableau suivant :

| $y$ | $15$ | $12$ | $9$ |
| :---: | :---: | :---: | :---: |
| $P(Y=y)$ | $0{,}5$ | $0{,}3$ | $0{,}2$ |

Le coût moyen est l'espérance de $Y$ :

$$\begin{array}{rcl}E(Y)&=&15\times0{,}5+12\times0{,}3+9\times0{,}2\\
&=&7{,}5+3{,}6+1{,}8\\
&=&12{,}9\end{array}$$

Le coût moyen de fabrication d'un composant est de $12{,}90$ euros.
