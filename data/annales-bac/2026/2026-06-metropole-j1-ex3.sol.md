**Partie A**

1. L'équation $(E)$ est de la forme $y'=ay+b$, avec $a=-0{,}035$ et $b=0{,}91$.

   On cherche la solution constante : $0=-0{,}035\,y+0{,}91$ donne $y=\dfrac{0{,}91}{0{,}035}=26$.

   Les solutions de $(E)$ sont donc les fonctions $t\mapsto C\,\mathrm{e}^{-0{,}035\,t}+26$, où $C$ est un réel.
2. La fonction $T$ est une solution de $(E)$ : il existe un réel $C$ tel que, pour tout $t\geqslant0$, $T(t)=C\,\mathrm{e}^{-0{,}035\,t}+26$.

   Or $T(0)=18$ et $T(0)=C\,\mathrm{e}^0+26=C+26$. Donc $C=18-26=-8$ et, pour tout $t\geqslant0$ :

   $$T(t)=26-8\,\mathrm{e}^{-0{,}035\,t}.$$
3. On résout $T(t)=20$ :

   $$26-8\,\mathrm{e}^{-0{,}035\,t}=20$$

   équivaut à $8\,\mathrm{e}^{-0{,}035\,t}=6$, puis :

   $$\begin{array}{rcl}\mathrm{e}^{-0{,}035\,t}=0{,}75&\iff&-0{,}035\,t=\ln(0{,}75)\\
   &\iff&t=-\dfrac{\ln(0{,}75)}{0{,}035}\end{array}$$

   À la calculatrice, $t\approx8{,}219$ dizaines de minutes, soit environ $82{,}19$ minutes.

   La pièce atteint $20~\text{°C}$ au bout d'environ 1 heure et 22 minutes.
4. Pour tout $t\geqslant0$, $\mathrm{e}^{-0{,}035\,t}>0$, donc $8\,\mathrm{e}^{-0{,}035\,t}>0$ et :

   $$T(t)=26-8\,\mathrm{e}^{-0{,}035\,t}<26$$

   Selon ce modèle, la température reste toujours inférieure à $26~\text{°C}$. Elle ne pourra donc pas dépasser $28~\text{°C}$, même si le chauffage ne s'éteint pas.

**Partie B**

1. Avec $n=0$ et $u_0=20$ :

   $$\begin{array}{rcl}u_1&=&0{,}965\times20+0{,}35+0{,}07\,\mathrm{e}^0\\
   &=&19{,}3+0{,}35+0{,}07\\
   &=&19{,}72\end{array}$$
2. On note $\mathcal{P}(n)$ la propriété : $u_n>10$.
   - **Initialisation.** $u_0=20$ et $20>10$ : $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n>10$. En multipliant par $0{,}965$, qui est positif, puis en ajoutant $0{,}35$ :

     $$0{,}965\,u_n+0{,}35>9{,}65+0{,}35$$

     Donc $0{,}965\,u_n+0{,}35>10$. De plus, $0{,}07\,\mathrm{e}^{-0{,}1n}>0$, car une exponentielle est strictement positive. En ajoutant ce nombre positif, on obtient $u_{n+1}>10$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $u_n>10$.
3. La suite $(u_n)$ est décroissante et minorée par $10$. D'après le théorème de convergence des suites monotones, elle converge.
4.
   1. On cherche la limite de chaque membre de la relation de récurrence.

      La suite $(u_n)$ converge vers $\ell$, donc $(u_{n+1})$ converge aussi vers $\ell$.

      Comme $\lim\limits_{n\to+\infty}(-0{,}1n)=-\infty$, on a $\lim\limits_{n\to+\infty}\mathrm{e}^{-0{,}1n}=0$. Par opérations sur les limites, le membre de droite converge vers $0{,}965\,\ell+0{,}35$.

      La limite d'une suite est unique, donc $\ell=0{,}965\,\ell+0{,}35$ : $\ell$ est solution de l'équation $x=0{,}965\,x+0{,}35$.
   2. On résout cette équation :

      $$\begin{array}{rcl}\ell=0{,}965\,\ell+0{,}35&\iff&0{,}035\,\ell=0{,}35\\
      &\iff&\ell=10\end{array}$$

      **Interprétation :** si le chauffage ne se remettait pas en marche, la température de la pièce se rapprocherait de $10~\text{°C}$ au bout d'un temps assez long.
5.
   1. Le chauffage reste éteint tant que la température est strictement supérieure à 18. À chaque tour, on calcule la température suivante, puis on compte une dizaine de minutes de plus.

      ```python
      from math import exp

      def marche():
          n = 0
          u = 20
          while u > 18:
              u = (0.965*u + 0.35
                   + 0.07*exp(-0.1*n))
              n = n + 1
          return n
      ```

      Le calcul de `u`, à la ligne 5 du programme de l'énoncé, est écrit ici sur deux lignes, entre parenthèses. Il utilise la valeur de `n` avant son augmentation, comme dans la relation de récurrence.

      La fonction exponentielle doit être importée : c'est le rôle de l'instruction placée avant le programme.
   2. À la calculatrice, on calcule les termes successifs de la suite : $u_7\approx18{,}12$ et $u_8\approx17{,}87$.

      La suite est décroissante, donc $8$ est le premier rang pour lequel $u_n\leqslant18$.

      Le système de chauffage se remettra en marche au bout de 8 dizaines de minutes, soit 1 heure et 20 minutes.
