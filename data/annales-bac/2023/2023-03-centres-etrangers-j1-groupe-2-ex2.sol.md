1. Après un jour en transports en commun, il reprend les transports avec la probabilité $0{,}8$, donc le vélo avec la probabilité $1-0{,}8=0{,}2$.

   Après un jour à vélo, il reprend le vélo avec la probabilité $0{,}4$, donc les transports avec la probabilité $1-0{,}4=0{,}6$.

   ```probtree
   root: T_1

   T_2:0.8
     T_3:0.8
     V_3:0.2
   V_2:0.2
     T_3:0.6
     V_3:0.4
   ```
2. Les évènements $T_2$ et $V_2$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}p_3&=&P(T_2\cap T_3)+P(V_2\cap T_3)\\
   &=&0{,}8\times0{,}8+0{,}2\times0{,}6\\
   &=&0{,}64+0{,}12\\
   &=&0{,}76.\end{array}$$
3. On cherche la probabilité de $T_2$ sachant que $V_3$ est réalisé. On calcule d'abord :

   $$P(T_2\cap V_3)=0{,}8\times0{,}2=0{,}16$$

   D'autre part, $V_3$ est l'évènement contraire de $T_3$, donc $P(V_3)=1-p_3=0{,}24$. Ainsi :

   $$P_{V_3}(T_2)=\dfrac{P(T_2\cap V_3)}{P(V_3)}=\dfrac{0{,}16}{0{,}24}=\dfrac{2}{3}.$$
4. L'évènement $V_n$ est le contraire de $T_n$, donc $P(V_n)=1-p_n$. Les autres probabilités ne dépendent pas du jour.

   ```probtree
   T_n:p_n
     T_{n+1}:0.8
     V_{n+1}:0.2
   V_n:1-p_n
     T_{n+1}:0.6
     V_{n+1}:0.4
   ```
5. Soit $n$ un entier naturel non nul. Les évènements $T_n$ et $V_n$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}p_{n+1}&=&P(T_n\cap T_{n+1})+P(V_n\cap T_{n+1})\\
   &=&p_n\times0{,}8+(1-p_n)\times0{,}6\\
   &=&0{,}8p_n+0{,}6-0{,}6p_n\\
   &=&0{,}2p_n+0{,}6.\end{array}$$
6. On note $\mathcal{P}(n)$ la propriété : $p_n=0{,}75+0{,}25\times0{,}2^{n-1}$.
   - **Initialisation.** Pour $n=1$ : $0{,}75+0{,}25\times0{,}2^0=0{,}75+0{,}25=1$, et $p_1=1$. Donc $\mathcal{P}(1)$ est vraie.
   - **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie. D'après la question 5 :

     $$\begin{array}{rcl}p_{n+1}&=&0{,}2p_n+0{,}6\\
     &=&0{,}2\left(0{,}75+0{,}25\times0{,}2^{n-1}\right)+0{,}6\\
     &=&0{,}15+0{,}25\times0{,}2^{n}+0{,}6\\
     &=&0{,}75+0{,}25\times0{,}2^{n}\end{array}$$

     Comme $n=(n+1)-1$, c'est la propriété $\mathcal{P}(n+1)$ : elle est vraie.
   - **Conclusion.** Pour tout entier naturel $n$ non nul, $p_n=0{,}75+0{,}25\times0{,}2^{n-1}$.
7. Comme $-1<0{,}2<1$, on a $\lim\limits_{n\to+\infty}0{,}2^{n-1}=0$. Par produit et par somme :

   $$\lim\limits_{n\to+\infty}p_n=0{,}75.$$

   **Interprétation :** après un grand nombre de jours, la probabilité que Monsieur Durand utilise les transports en commun un matin donné est proche de $0{,}75$.
