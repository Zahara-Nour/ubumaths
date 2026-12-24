**Partie A**

1.
   1. 75 % des familles réservent une cabine, donc $P(C)=0{,}75$.
   2. L'énoncé donne $P(V)=0{,}3$ et $P_V(C)=0{,}8$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   V:0.3
     C:0.8
     \overline{C}:0.2
   \overline{V}:0.7
     C:\;
     \overline{C}:\;
   ```
2. On cherche la probabilité de $V\,\cap\,C$ :

   $$P(V\,\cap\,C)=P(V)\times P_V(C)$$

   Donc $P(V\,\cap\,C)=0{,}3\times0{,}8=0{,}24$.
3. On cherche la probabilité de $V$ sachant $C$ :

   $$P_C(V)=\dfrac{P(V\,\cap\,C)}{P(C)}=\dfrac{0{,}24}{0{,}75}=0{,}32.$$
4. Les évènements $V$ et $\overline{V}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$P(C)=P(V\,\cap\,C)+P(\overline{V}\,\cap\,C)$$

   Donc $P(\overline{V}\,\cap\,C)=0{,}75-0{,}24=0{,}51$. On en déduit :

   $$P_{\overline{V}}(C)=\dfrac{P(\overline{V}\,\cap\,C)}{P(\overline{V})}=\dfrac{0{,}51}{0{,}7}\approx0{,}73.$$

   **Interprétation :** parmi les familles qui ne réservent pas d'emplacement pour un véhicule, environ 73 % réservent une cabine.

**Partie B**

1. On calcule l'espérance avec la loi de $X$ :

   $$\begin{array}{rcl}E(X)&=&0\times0{,}19+70\times0{,}06\\
   &&+100\times0{,}51+170\times0{,}24\\
   &=&0+4{,}2+51+40{,}8\\
   &=&96\end{array}$$

   La variance est la moyenne des carrés des écarts à $96$, pondérée par les probabilités. Ces carrés sont :

   - pour $0$, $(0-96)^2=9\,216$ ;
   - pour $70$, $(70-96)^2=676$ ;
   - pour $100$, $(100-96)^2=16$ ;
   - pour $170$, $(170-96)^2=5\,476$.

   $$\begin{array}{rcl}V(X)&=&0{,}19\times9\,216+0{,}06\times676\\
   &&+0{,}51\times16+0{,}24\times5\,476\\
   &=&1\,751{,}04+40{,}56\\
   &&+8{,}16+1\,314{,}24\\
   &=&3\,114\end{array}$$
2.
   1. Avant réduction, la famille paie $X$ euros de suppléments et $Y$ euros d'extras, soit $X+Y$ euros en tout. Après une remise de 40 %, elle paie 60 % de ce montant. Donc $Z=0{,}6(X+Y)$.
   2. Par linéarité de l'espérance :

      $$\begin{array}{rcl}E(Z)&=&0{,}6\left(E(X)+E(Y)\right)\\
      &=&0{,}6\times(96+104)\\
      &=&120\end{array}$$

      Pour la variance, on utilise d'abord $V(aT)=a^2\,V(T)$, puis l'indépendance de $X$ et $Y$, qui donne $V(X+Y)=V(X)+V(Y)$ :

      $$\begin{array}{rcl}V(Z)&=&0{,}6^2\times V(X+Y)\\
      &=&0{,}36\times(3\,114+1\,686)\\
      &=&0{,}36\times4\,800\\
      &=&1\,728\end{array}$$
3.
   1. On note $S_n=Z_1+Z_2+\ldots+Z_n$, de sorte que $M_n=\dfrac{1}{n}S_n$.

      Chaque variable $Z_i$ a la même loi que $Z$, donc la même espérance $120$. Par linéarité, $E(S_n)=120\,n$ et :

      $$E(M_n)=\dfrac{1}{n}\,E(S_n)=\dfrac{120\,n}{n}=120.$$

      Les variables $Z_i$ sont indépendantes, donc la variance de leur somme est la somme de leurs variances : $V(S_n)=1\,728\,n$. Ainsi :

      $$V(M_n)=\dfrac{1}{n^2}\,V(S_n)=\dfrac{1\,728\,n}{n^2}=\dfrac{1\,728}{n}.$$
   2. L'encadrement $114<M_n<126$ signifie que l'écart entre $M_n$ et son espérance $120$ est strictement inférieur à $6$. L'évènement contraire est donc $|M_n-120|\geqslant6$.

      L'inégalité de Bienaymé-Tchebychev, avec $\delta=6$, donne :

      $$P(|M_n-120|\geqslant6)\leqslant\dfrac{V(M_n)}{6^2}$$

      Or $\dfrac{V(M_n)}{36}=\dfrac{1\,728}{36\,n}=\dfrac{48}{n}$. En passant à l'évènement contraire :

      $$P(114<M_n<126)\geqslant1-\dfrac{48}{n}$$

      L'inégalité permet donc d'affirmer que cette probabilité est supérieure ou égale à $0{,}85$ lorsque :

      $$1-\dfrac{48}{n}\geqslant0{,}85$$

      Cela équivaut à $\dfrac{48}{n}\leqslant0{,}15$, soit, comme $n>0$, à $n\geqslant\dfrac{48}{0{,}15}$, c'est-à-dire $n\geqslant320$.

      Le plus petit entier cherché est $n=320$.

      **Interprétation :** pour un échantillon de 320 familles, la probabilité que le prix moyen payé par famille, pour les suppléments et les extras après réduction, soit strictement compris entre 114 € et 126 € est d'au moins 0,85.
