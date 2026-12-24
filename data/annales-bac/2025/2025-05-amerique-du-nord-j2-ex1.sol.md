**Partie A**

1. Victor effectue 15 lancers indépendants, chacun réussi avec la probabilité $0{,}32$ : $N$ suit la loi binomiale de paramètres $n=15$ et $p=0{,}32$.
2. On cherche $P(N=4)$ :

   $$P(N=4)=\dbinom{15}{4}\times0{,}32^4\times0{,}68^{11}$$

   À la calculatrice, $P(N=4)\approx0{,}206$.
3. « Au plus 6 paniers » se traduit par $N\leqslant6$. À la calculatrice, $P(N\leqslant6)\approx0{,}828$.
4. $N$ suit une loi binomiale, donc $E(N)=n\times p=15\times0{,}32=4{,}8$.
5.
   1. Chaque panier marqué rapporte 3 points, donc $T=3N$.
   2. Par linéarité de l'espérance :

      $$E(T)=3\,E(N)=3\times4{,}8=14{,}4.$$

      **Interprétation :** sur un grand nombre de séries de 15 lancers à trois points, Victor marque en moyenne 14,4 points par série.
   3. Comme $T=3N$, l'encadrement $12\leqslant T\leqslant18$ équivaut à $4\leqslant N\leqslant6$. Donc :

      $$P(12\leqslant T\leqslant18)=P(N\leqslant6)-P(N\leqslant3)$$

      À la calculatrice, $P(12\leqslant T\leqslant18)\approx0{,}586$.

**Partie B**

1.
   1. $M_{50}$ représente le nombre moyen de points marqués par match par Victor, sur les 50 matchs.
   2. $M_{50}$ est la moyenne d'un échantillon de 50 variables aléatoires indépendantes qui suivent la même loi que $X$. Donc :

      $$E(M_{50})=E(X)=22$$

      $$V(M_{50})=\dfrac{V(X)}{50}=\dfrac{65}{50}=1{,}3.$$
   3. On applique l'inégalité de Bienaymé-Tchebychev à $M_{50}$, avec $\delta=3$ :

      $$P\left(\left|M_{50}-E(M_{50})\right|\geqslant3\right)\leqslant\dfrac{V(M_{50})}{3^2}$$

      Ici $E(M_{50})=22$ et $\dfrac{V(M_{50})}{3^2}=\dfrac{1{,}3}{9}=\dfrac{13}{90}$. Donc :

      $$P\left(\left|M_{50}-22\right|\geqslant3\right)\leqslant\dfrac{13}{90}.$$
   4. L'évènement $19<M_{50}<25$ s'écrit aussi $-3<M_{50}-22<3$, c'est-à-dire $\left|M_{50}-22\right|<3$. C'est l'évènement contraire de $\left|M_{50}-22\right|\geqslant3$. Donc :

      $$\begin{array}{rcl}P(19<M_{50}<25)&=&1-P\left(\left|M_{50}-22\right|\geqslant3\right)\\
      &\geqslant&1-\dfrac{13}{90}\end{array}$$

      Or $1-\dfrac{13}{90}=\dfrac{77}{90}\approx0{,}856$, et $\dfrac{77}{90}>0{,}85$. La probabilité est donc strictement supérieure à $0{,}85$.
2. **L'affirmation est fausse.**

   Soit $n$ un entier strictement positif. $M_n$ est la moyenne d'un échantillon de taille $n$ de la loi de $X$. D'après l'inégalité de concentration, avec $\delta=3$ :

   $$P\left(\left|M_n-22\right|\geqslant3\right)\leqslant\dfrac{65}{n\times3^2}$$

   On cherche un entier $n$ pour lequel ce majorant est strictement inférieur à $0{,}01$ :

   $$\begin{array}{rcl}\dfrac{65}{9n}<0{,}01&\iff&65<0{,}09\,n\\
   &\iff&n>\dfrac{65}{0{,}09}\end{array}$$

   Or $\dfrac{65}{0{,}09}\approx722{,}2$. Par exemple, pour $n=723$, on a $P\left(\left|M_{723}-22\right|\geqslant3\right)<0{,}01$. Il existe donc bien un entier $n$ qui convient.
