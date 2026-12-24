**Partie A**

1.
   1. On factorise par $x$ : $f(x)=0{,}06\,x\,(13{,}7-x)$.

      Or $\lim\limits_{x\to+\infty}0{,}06\,x=+\infty$ et $\lim\limits_{x\to+\infty}(13{,}7-x)=-\infty$. Par produit :

      $$\lim\limits_{x\to+\infty}f(x)=-\infty.$$
   2. Pour tout $x$ de $[0\,;\,+\infty[$, $f'(x)=0{,}06(-2x+13{,}7)$. Donc $f'(x)$ a le signe de $-2x+13{,}7$, qui s'annule en $x=\dfrac{13{,}7}{2}=6{,}85$.

      Si $x<6{,}85$, alors $f'(x)>0$ ; si $x>6{,}85$, alors $f'(x)<0$. La fonction $f$ est donc croissante sur $[0\,;\,6{,}85]$, puis décroissante sur $[6{,}85\,;\,+\infty[$.
   3. D'après la forme factorisée, $f(x)=0$ équivaut à $x=0$ ou $13{,}7-x=0$. L'équation a deux solutions : $0$ et $13{,}7$.
2.
   1. On a $\lim\limits_{x\to+\infty}(-0{,}15x+2{,}2)=-\infty$ et $\lim\limits_{x\to+\infty}\mathrm{e}^{0{,}2x}=+\infty$. Par produit, puis par somme :

      $$\lim\limits_{x\to+\infty}g(x)=-\infty.$$
   2. On dérive un produit. Pour tout $x$ de $[0\,;\,+\infty[$ :

      $$\begin{array}{rcl}g'(x)&=&-0{,}15\,\mathrm{e}^{0{,}2x}\\
      &&+\;(-0{,}15x+2{,}2)\times0{,}2\,\mathrm{e}^{0{,}2x}\\
      &=&(-0{,}15-0{,}03x+0{,}44)\,\mathrm{e}^{0{,}2x}\\
      &=&(-0{,}03x+0{,}29)\,\mathrm{e}^{0{,}2x}.\end{array}$$
   3. Comme $\mathrm{e}^{0{,}2x}>0$, $g'(x)$ a le signe de $-0{,}03x+0{,}29$. Cette expression s'annule en $x_0=\dfrac{0{,}29}{0{,}03}=\dfrac{29}{3}$. Elle est positive avant $x_0$ et négative après.

      ```variation
      variable: x
      domain: 0, x_0, +inf

      sign: g'(x)
        0,x_0: +
        x_0: z
        x_0,+inf: -

      variation: g(x)
        0: 0, bottom
        x_0: g(x_0), top
        +inf: -inf, bottom
      ```

      On a $g(0)=2{,}2\,\mathrm{e}^0-2{,}2=0$. Le maximum de $g$ est $g\left(\dfrac{29}{3}\right)\approx2{,}98$.
   4. On étudie l'équation sur deux intervalles.

      **Sur $[0\,;\,x_0]$.** La fonction $g$ est strictement croissante et $g(0)=0$. Pour $0<x\leqslant x_0$, on a donc $g(x)>0$ : la seule solution sur cet intervalle est $0$.

      **Sur $[x_0\,;\,+\infty[$.** La fonction $g$ est continue, car dérivable, et strictement décroissante. De plus $g(x_0)\approx2{,}98$ est positif et $\lim\limits_{x\to+\infty}g(x)=-\infty$. D'après le corollaire du théorème des valeurs intermédiaires, l'équation $g(x)=0$ admet une unique solution sur cet intervalle.

      L'équation $g(x)=0$ admet donc une unique solution non nulle.

      À la calculatrice, $g(13{,}72)\approx0{,}008$ et $g(13{,}73)\approx-0{,}011$. La solution est comprise entre $13{,}72$ et $13{,}73$. Une valeur approchée à $10^{-2}$ près est $13{,}72$.

**Partie B**

1.
   1. D'après la partie A, le maximum de $f$ est $f(6{,}85)=0{,}06\times6{,}85^2\approx2{,}815$. L'unité est la dizaine de yards : la hauteur maximale de la balle est d'environ $28{,}2$ yards.
   2. On a $f'(x)=0{,}06(-2x+13{,}7)$, donc $f'(0)=0{,}06\times13{,}7=0{,}822$.
   3. Le coefficient directeur de la tangente au point d'abscisse $0$ est $f'(0)$, donc $\tan(d)=0{,}822$. Dans le tableau, la colonne I donne $39{,}42$ degrés. L'angle de décollage mesure environ $39{,}4$ degrés.
   4. La courbe $\mathcal{C}_f$ est une parabole. Elle a pour axe de symétrie la droite d'équation $x=6{,}85$, qui passe par son sommet.

      Cette symétrie échange les points d'abscisses $0$ et $13{,}7$ : elle échange donc les tangentes en ces points. Les angles de décollage et d'atterrissage sont égaux.
2.
   1. Le maximum de $g$ est $g\left(\dfrac{29}{3}\right)\approx2{,}98$. La hauteur maximale de la balle est donc d'environ $29{,}8$ yards.
   2. On a $\tan(d)=g'(0)=0{,}29$. Dans le tableau, la colonne G donne $16{,}17$ degrés. L'angle de décollage mesure environ $16{,}2$ degrés.
   3. L'angle d'atterrissage vérifie $\tan(a)=-g'(13{,}7)\approx1{,}87$. À la calculatrice, réglée en degrés, on trouve $a\approx61{,}9$. L'arrondi à l'unité est bien $62$.

**Partie C**

On compare les résultats des deux modèles aux observations. Les angles sont en degrés et les longueurs en yards.

|     | $\mathcal{C}_f$ | $\mathcal{C}_g$ | Joueurs |
| :--- | :---: | :---: | :---: |
| Décollage | 39,4 | 16,2 | 24 |
| Hauteur | 28,2 | 29,8 | 32 |
| Atterrissage | 39,4 | 62 | 52 |
| Distance | 137 | 137 | 137 |

Les deux modèles donnent la bonne distance : $13{,}7$ dizaines de yards, soit $137$ yards.

Pour les trois autres mesures, le second modèle est plus proche des observations :

- pour l'angle de décollage, l'écart est de $7{,}8$ degrés, contre $15{,}4$ avec le premier ;
- pour la hauteur maximale, l'écart est de $2{,}2$ yards, contre $3{,}8$ avec le premier ;
- pour l'angle d'atterrissage, l'écart est de $10$ degrés, contre $12{,}6$ avec le premier.

De plus, chez les joueurs professionnels, l'angle d'atterrissage est plus grand que l'angle de décollage. Seul le second modèle rend compte de cette différence.

**Le second modèle, celui de la fonction $g$, semble donc le plus adapté.**
