1. On additionne les boules des quatre étages :

   $$1^2+2^2+3^2+4^2=1+4+9+16=30.$$

   Une pyramide de 4 étages compte 30 boules.
2.
   1. Comme $S_4=30$ et $u_5=5^2=25$ :

      $$S_5=S_4+u_5=30+25=55.$$

      **Interprétation :** une pyramide de 5 étages compte 55 boules au total.
   2. La variable `S` contient le nombre de boules déjà comptées. À chaque tour, on lui ajoute les $i^2$ boules de l'étage numéro $i$, puis on renvoie `S` :

      ```python
      def pyramide(n):
          S = 0
          for i in range(1, n+1):
              S = S + i**2
          return S
      ```
   3. Soit $n$ un entier naturel. On met le membre de gauche au même dénominateur, puis on factorise par $n+1$ :

      $$\begin{array}{l}\dfrac{n(n+1)(2n+1)+6(n+1)^2}{6}\\
      \;\\
      \quad=\dfrac{(n+1)[n(2n+1)+6(n+1)]}{6}\end{array}$$

      Le crochet vaut $2n^2+n+6n+6$, c'est-à-dire $2n^2+7n+6$. Le membre de gauche est donc égal à :

      $$\dfrac{(n+1)(2n^2+7n+6)}{6}$$

      Pour le membre de droite, $2(n+1)+1=2n+3$, et :

      $$\begin{array}{rcl}(n+2)(2n+3)&=&2n^2+3n+4n+6\\
      &=&2n^2+7n+6\end{array}$$

      Les deux membres ont la même expression : l'égalité est vraie pour tout entier naturel $n$.
   4. On note $\mathcal{P}(n)$ la propriété : $S_n=\dfrac{n(n+1)(2n+1)}{6}$.
      - **Initialisation.** $S_1=u_1=1$ et $\dfrac{1\times2\times3}{6}=1$ : $\mathcal{P}(1)$ est vraie.
      - **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie. On ajoute l'étage numéro $n+1$, qui compte $(n+1)^2$ boules :

        $$\begin{array}{rcl}S_{n+1}&=&S_n+(n+1)^2\\
        &=&\tfrac{n(n+1)(2n+1)}{6}+(n+1)^2\end{array}$$

        D'après la question **2. c)** :

        $$S_{n+1}=\tfrac{(n+1)(n+2)[2(n+1)+1]}{6}$$

        C'est la formule attendue au rang $n+1$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier $n\geqslant1$, $S_n=\dfrac{n(n+1)(2n+1)}{6}$.
3. On cherche le plus grand entier $n$ tel que $S_n\leqslant200$. La suite $(S_n)$ est croissante, car on ajoute à chaque étage un nombre positif de boules. On calcule avec la formule précédente :

   $$S_7=\dfrac{7\times8\times15}{6}=140$$

   et, pour un étage de plus :

   $$S_8=\dfrac{8\times9\times17}{6}=204$$

   Comme $S_7\leqslant200$ et $S_8>200$, la plus grande pyramide possible a 7 étages. Le marchand utilise **140 oranges** ; il lui en reste 60.
