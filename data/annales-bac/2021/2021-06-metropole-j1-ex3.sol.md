**I – Premier modèle**

En $10$ minutes, la température augmente de $1{,}3-(-19)=20{,}3$ degrés. Si l'augmentation est la même chaque minute, elle est de $2{,}03$ degrés par minute.

Au bout de $25$ minutes, la température serait donc :

$$-19+25\times2{,}03=31{,}75$$

soit $31{,}75~\text{°C}.$

**Ce modèle n'est pas pertinent** : la température ambiante est de $25~\text{°C},$ et un gâteau posé sur la terrasse ne peut pas devenir plus chaud que l'air qui l'entoure.

**II – Second modèle**

1. Soit $n$ un entier naturel. On ajoute $T_n$ aux deux membres de la relation, puis on développe :

   $$\begin{array}{rcl}T_{n+1}&=&T_n-0{,}06\,(T_n-25)\\
   &=&T_n-0{,}06\,T_n+0{,}06\times25\\
   &=&0{,}94\,T_n+1{,}5.\end{array}$$
2. Avec $T_0=-19$ :

   $$T_1=0{,}94\times(-19)+1{,}5=-16{,}36$$

   puis :

   $$T_2=0{,}94\times(-16{,}36)+1{,}5=-13{,}8784$$

   Au dixième, $T_1\approx-16{,}4$ et $T_2\approx-13{,}9$.
3. On note $\mathcal{P}(n)$ la propriété : $T_n\leqslant25$.
   - **Initialisation.** $T_0=-19$ et $-19\leqslant25$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $T_n\leqslant25$. On multiplie par $0{,}94$, qui est positif, puis on ajoute $1{,}5$ :

     $$0{,}94\,T_n+1{,}5\leqslant0{,}94\times25+1{,}5$$

     Le membre de gauche est $T_{n+1}$, celui de droite vaut $23{,}5+1{,}5=25$. Donc $T_{n+1}\leqslant25$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $T_n\leqslant25$.

   **Ce résultat était prévisible** : les gâteaux se réchauffent au contact de l'air, qui est à $25~\text{°C}.$ Leur température ne peut donc pas dépasser $25~\text{°C}.$
4. Soit $n$ un entier naturel. D'après l'énoncé :

   $$T_{n+1}-T_n=-0{,}06\,(T_n-25)$$

   D'après la question précédente, $T_n-25$ est négatif ou nul. Le produit de deux nombres négatifs est positif, donc $T_{n+1}-T_n\geqslant0$ : la suite $(T_n)$ est croissante.
5. La suite $(T_n)$ est croissante et majorée par $25$. Or toute suite croissante et majorée converge : la suite $(T_n)$ est convergente.
6.
   1. Soit $n$ un entier naturel.

      $$\begin{array}{rcl}U_{n+1}&=&T_{n+1}-25\\
      &=&0{,}94\,T_n+1{,}5-25\\
      &=&0{,}94\,T_n-23{,}5\\
      &=&0{,}94\,(T_n-25)\\
      &=&0{,}94\,U_n\end{array}$$

      car $0{,}94\times25=23{,}5$.

      La suite $(U_n)$ est donc géométrique de raison $0{,}94$. Son premier terme est $U_0=T_0-25=-19-25=-44$.
   2. Pour tout entier naturel $n$, on a donc :

      $$U_n=-44\times0{,}94^n$$

      Comme $U_n=T_n-25$, on a $T_n=U_n+25$, c'est-à-dire :

      $$T_n=-44\times0{,}94^n+25.$$
   3. Comme $-1<0{,}94<1$, on a $\lim\limits_{n\to+\infty}0{,}94^n=0$. Par produit, puis par somme :

      $$\lim\limits_{n\to+\infty}T_n=25.$$

      **Interprétation :** si on laisse les gâteaux longtemps sur la terrasse, leur température se rapproche de la température ambiante, $25~\text{°C}.$
7.
   1. Une demi-heure correspond à $n=30$. À la calculatrice :

      $$T_{30}=-44\times0{,}94^{30}+25\approx18{,}1$$

      Au bout d'une demi-heure, la température des gâteaux est d'environ $18~\text{°C}.$
   2. La suite $(T_n)$ est croissante. On cherche à partir de quel entier $n$ la température atteint $10~\text{°C},$ en utilisant la croissance de la fonction $\ln$ :

      $$\begin{array}{rcl}T_n\geqslant10&\iff&-44\times0{,}94^n\geqslant-15\\
      &\iff&0{,}94^n\leqslant\tfrac{15}{44}\\
      &\iff&n\ln(0{,}94)\leqslant\ln\left(\tfrac{15}{44}\right)\end{array}$$

      On divise par $\ln(0{,}94)$, qui est négatif car $0{,}94<1$ : le sens de l'inégalité change.

      $$T_n\geqslant10\iff n\geqslant\dfrac{\ln\left(\tfrac{15}{44}\right)}{\ln(0{,}94)}$$

      À la calculatrice, ce quotient vaut environ $17{,}4$. Cécile doit donc déguster son gâteau **entre $17$ et $18$ minutes** après sa sortie du congélateur.

      *Vérification :* $T_{17}\approx9{,}6$ et $T_{18}\approx10{,}6$.
   3. La variable `T` part de $T_0=-19$. La boucle continue tant que la température est strictement inférieure à $10$, et calcule à chaque tour le terme suivant de la suite :

      ```python
      def seuil():
          n = 0
          T = -19
          while T < 10 :
              T = 0.94*T + 1.5
              n = n + 1
          return n
      ```

      D'après la question précédente, ce programme renvoie $18$.
