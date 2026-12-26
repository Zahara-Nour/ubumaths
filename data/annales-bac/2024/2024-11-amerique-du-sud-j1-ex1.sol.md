**Partie A**

1. La fonction $g$ est dérivable sur $[0\,;\,+\infty[$ comme produit de fonctions dérivables. Pour tout $x\geqslant0$ :

   $$\begin{array}{rcl}g'(x)&=&a\,\mathrm{e}^{-\frac{1}{4}x}-\frac{1}{4}ax\,\mathrm{e}^{-\frac{1}{4}x}\\
   &=&a\,\mathrm{e}^{-\frac{1}{4}x}-\frac{1}{4}g(x)\end{array}$$

   Donc $g'(x)+\dfrac{1}{4}g(x)=a\,\mathrm{e}^{-\frac{1}{4}x}.$

   La fonction $g$ est solution de $(E)$ si et seulement si, pour tout $x\geqslant0$, $a\,\mathrm{e}^{-\frac{1}{4}x}=20\,\mathrm{e}^{-\frac{1}{4}x}.$ Comme $\mathrm{e}^{-\frac{1}{4}x}$ n'est jamais nul, cela équivaut à $a=20.$
2. L'équation $(E')$ s'écrit $y'=-\dfrac{1}{4}y.$ Ses solutions sont les fonctions $x\mapsto C\,\mathrm{e}^{-\frac{1}{4}x}$, où $C$ est un réel.
3. Les solutions de $(E)$ s'obtiennent en ajoutant la solution particulière $g:x\mapsto20x\,\mathrm{e}^{-\frac{1}{4}x}$ aux solutions de $(E').$ Ce sont les fonctions :

   $$x\mapsto(20x+C)\,\mathrm{e}^{-\frac{1}{4}x},\quad\text{où }C\in\mathbb{R}.$$
4. La fonction $f$ est une solution de $(E)$, donc $f(x)=(20x+C)\,\mathrm{e}^{-\frac{1}{4}x}$ avec $C$ réel. Alors $f(0)=C\,\mathrm{e}^0=C$, et la condition $f(0)=8$ donne $C=8.$ Pour tout $x\geqslant0$ :

   $$f(x)=(20x+8)\,\mathrm{e}^{-\frac{1}{4}x}.$$

**Partie B**

1.
   1. On dérive un produit. Pour tout $x\geqslant0$ :

      $$\begin{array}{rcl}f'(x)&=&20\,\mathrm{e}^{-\frac{1}{4}x}-\frac{1}{4}(20x+8)\,\mathrm{e}^{-\frac{1}{4}x}\\
      &=&(20-5x-2)\,\mathrm{e}^{-\frac{1}{4}x}\\
      &=&(18-5x)\,\mathrm{e}^{-\frac{1}{4}x}.\end{array}$$
   2. Comme $\mathrm{e}^{-\frac{1}{4}x}>0$, $f'(x)$ a le signe de $18-5x.$ Or $18-5x>0$ équivaut à $x<\dfrac{18}{5}$, c'est-à-dire $x<3{,}6.$

      On calcule $f(0)=8\,\mathrm{e}^0=8$ et la valeur en $3{,}6$ :

      $$f(3{,}6)=(20\times3{,}6+8)\,\mathrm{e}^{-\frac{3{,}6}{4}}=80\,\mathrm{e}^{-0{,}9}$$

      La limite en $+\infty$ est donnée par l'énoncé.

      ```variation
      variable: x
      domain: 0, 3.6, +inf

      sign: f'(x)
        0,3.6: +
        3.6: z
        3.6,+inf: -

      variation: f(x)
        0: 8, bottom
        3.6: f(3.6), top
        +inf: 0, bottom
      ```

      Le maximum de $f$ sur $[0\,;\,+\infty[$ est donc $80\,\mathrm{e}^{-0{,}9}$, atteint pour $x=3{,}6.$
2.
   1. La fonction $f$ est dérivable, donc continue, sur $[14\,;\,15].$ D'après la question précédente, elle est strictement décroissante sur cet intervalle.

      De plus, à la calculatrice, $f(14)\approx8{,}70$ et $f(15)\approx7{,}24$, donc $8$ est compris entre $f(15)$ et $f(14).$

      D'après le corollaire du théorème des valeurs intermédiaires, l'équation $f(x)=8$ admet une unique solution $\alpha$ dans $[14\,;\,15].$
   2. À chaque étape, on calcule le milieu $m$ de $[a\,;\,b].$ Si $f(m)>8$, $m$ remplace $a$ ; sinon, $m$ remplace $b.$

      À la calculatrice :

      – $f(14{,}5)\approx7{,}94$, donc $b$ devient $14{,}5$ ;

      – $f(14{,}25)\approx8{,}31$, donc $a$ devient $14{,}25$ ;

      – $f(14{,}375)\approx8{,}12$, donc $a$ devient $14{,}375$ ;

      – $f(14{,}4375)\approx8{,}03$, donc $a$ devient $14{,}4375.$

      Alors $b-a=0{,}0625$, qui n'est plus supérieur à $0{,}1$ : la boucle s'arrête.

      | $a$ | $14$ | $14$ | $14{,}25$ | $14{,}375$ | $14{,}4375$ |
      | :-: | :-: | :-: | :-: | :-: | :-: |
      | $b$ | $15$ | $14{,}5$ | $14{,}5$ | $14{,}5$ | $14{,}5$ |
      | $b-a$ | $1$ | $0{,}5$ | $0{,}25$ | $0{,}125$ | $0{,}0625$ |
      | $m$ | $14{,}5$ | $14{,}25$ | $14{,}375$ | $14{,}4375$ | ■ |
      | $f(m)>8$ | FAUX | VRAI | VRAI | VRAI | ■ |
   3. La fonction `solution_equation` applique la méthode de dichotomie. Elle renvoie les bornes d'un intervalle de longueur inférieure ou égale à $0{,}1$ qui contient la solution $\alpha$ de l'équation $f(x)=8.$

      Ici, elle renvoie $14{,}4375$ et $14{,}5$, donc :

      $$14{,}4375\leqslant\alpha\leqslant14{,}5.$$
