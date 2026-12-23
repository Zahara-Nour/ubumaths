**Partie A**

1.
   1. Une machine transmet la valeur reçue avec la probabilité $0{,}9$ et la valeur contraire avec la probabilité $0{,}1$.

      ```probtree
      root: V_1

      V_2:0.9
        V_3:0.9
        \overline{V_3}:0.1
      \overline{V_2}:0.1
        V_3:0.1
        \overline{V_3}:0.9
      ```
   2. Les évènements $V_2$ et $\overline{V_2}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}P(V_3)&=&P(V_2\cap V_3)+P\left(\overline{V_2}\,\cap\,V_3\right)\\
      &=&0{,}9\times0{,}9+0{,}1\times0{,}1\\
      &=&0{,}82.\end{array}$$

      **Interprétation :** la troisième machine détient la valeur 1, c'est-à-dire la valeur de départ, dans $82\,\%$ des cas.
   3. On cherche la probabilité de $V_2$ sachant $V_3$ :

      $$P_{V_3}(V_2)=\dfrac{P(V_2\cap V_3)}{P(V_3)}=\dfrac{0{,}81}{0{,}82}$$

      Donc $P_{V_3}(V_2)\approx0{,}988$.
2.
   1. Soit $n\geqslant1$ un entier. Les évènements $V_n$ et $\overline{V_n}$ forment une partition de l'univers. La machine suivante détient la valeur 1 dans deux cas : la machine $n$ détient 1 et la transmission est fidèle, ou la machine $n$ détient 0 et la transmission est contraire.

      D'après la formule des probabilités totales, avec $P\left(\overline{V_n}\right)=1-p_n$ :

      $$\begin{array}{rcl}p_{n+1}&=&p_n\times0{,}9+(1-p_n)\times0{,}1\\
      &=&0{,}9\,p_n+0{,}1-0{,}1\,p_n\\
      &=&0{,}8\,p_n+0{,}1.\end{array}$$
   2. On note $\mathcal{P}(n)$ la propriété : $p_n=0{,}5\times0{,}8^{n-1}+0{,}5$.
      - **Initialisation.** Pour $n=1$ : $0{,}5\times0{,}8^0+0{,}5=0{,}5+0{,}5=1$, ce qui est la valeur de $p_1$. La propriété $\mathcal{P}(1)$ est vraie.
      - **Hérédité.** Soit $n\geqslant1$ un entier tel que $\mathcal{P}(n)$ est vraie. D'après la question précédente :

        $$\begin{array}{rcl}p_{n+1}&=&0{,}8\,p_n+0{,}1\\
        &=&0{,}8\left(0{,}5\times0{,}8^{n-1}+0{,}5\right)+0{,}1\\
        &=&0{,}5\times0{,}8^n+0{,}4+0{,}1\\
        &=&0{,}5\times0{,}8^n+0{,}5\end{array}$$

        C'est l'égalité voulue au rang $n+1$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier $n\geqslant1$, $p_n=0{,}5\times0{,}8^{n-1}+0{,}5$.
   3. Comme $-1<0{,}8<1$, on a $\lim\limits_{n\to+\infty}0{,}8^{n-1}=0$. Par produit et par somme :

      $$\lim\limits_{n\to+\infty}p_n=0{,}5.$$

      **Interprétation :** après un très grand nombre de transmissions, la probabilité qu'une machine détienne la valeur 1 est proche de $0{,}5$. Elle détient 0 ou 1 avec presque la même probabilité : la donnée reçue ne renseigne presque plus sur la valeur de départ.

**Partie B**

1. L'instruction `rand()` renvoie un nombre aléatoire de $[0\,;\,1[$. Le test `rand() < 0.1` de la ligne 5 est donc vrai avec la probabilité $0{,}1$ : il simule une transmission contraire.

   Dans ce cas, la ligne 6 remplace la donnée par sa valeur contraire : $1-1=0$ et $1-0=1$. Sinon, la donnée ne change pas : la transmission est fidèle.
2. Les transmissions sont indépendantes les unes des autres, donc on multiplie les probabilités.

   **Liste `[1, 1, 1, 1, 1]`.** La donnée ne change jamais : les 4 transmissions sont fidèles. La probabilité est :

   $$0{,}9^4=0{,}6561\approx0{,}656.$$

   **Liste `[1, 0, 1, 0, 0, 1, 1]`.** On compare chaque valeur à la suivante. La donnée change 4 fois (de 1 à 0, de 0 à 1, de 1 à 0, puis de 0 à 1) et reste la même 2 fois (de 0 à 0, puis de 1 à 1). La probabilité est :

   $$0{,}1^4\times0{,}9^2=0{,}000\,081.$$

   On garde ici la valeur exacte : l'arrondi à $10^{-3}$ serait $0$.
