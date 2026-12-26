On ramène chaque limite à celle d'une exponentielle, en posant une nouvelle variable. Près de ~0~, la croissance comparée fait le reste.

1. On pose $X=-\dfrac{1}{x}$, donc $u(x)=\mathrm{e}^X$. On raisonne par composition.

   **En $+\infty$ et en $-\infty$** : ~X~ tend vers ~0~, et $\mathrm{e}^X$ tend vers $\mathrm{e}^0=1$ quand ~X~ tend vers ~0~. Donc **~u(x)~ tend vers ~1~**.

   **En ~0~, avec ~x>0~** : ~X~ tend vers $-\infty$, et $\mathrm{e}^X$ tend vers ~0~ quand ~X~ tend vers $-\infty$. Donc :

   $$\lim\limits_{x \to 0,\ x>0} u(x)=0$$

   **En ~0~, avec ~x<0~** : ~X~ tend vers $+\infty$, et $\mathrm{e}^X$ tend vers $+\infty$ quand ~X~ tend vers $+\infty$. Donc :

   $$\lim\limits_{x \to 0,\ x<0} u(x)=+\infty$$

   **La courbe de ~u~ a deux asymptotes** : la droite d'équation ~y=1~, horizontale, en $+\infty$ et en $-\infty$ ; la droite d'équation ~x=0~, verticale, du côté gauche seulement.

2.
   a. Pour ~x>0~, on pose $X=\dfrac{1}{x}$. Alors $x^n=\dfrac{1}{X^n}$ et $f(x)=\mathrm{e}^{-X}=\dfrac{1}{\mathrm{e}^X}$. Donc :

      $$\dfrac{f(x)}{x^n}=\dfrac{X^n}{\mathrm{e}^X}$$

      Quand ~x~ tend vers ~0~ avec ~x>0~, ~X~ tend vers $+\infty$. Par croissance comparée, $\dfrac{\mathrm{e}^X}{X^n}$ tend vers $+\infty$, donc son inverse tend vers ~0~. Par composition :

      $$\lim\limits_{x \to 0,\ x>0} \dfrac{f(x)}{x^n}=0$$

      Écrite avec ~x~, c'était une forme indéterminée du type « $\dfrac{0}{0}$ ».

      L'intervalle ouvert de bornes ~-1~ et ~1~ contient cette limite ~0~. Par définition, il contient $\dfrac{f(x)}{x^n}$ pour tout ~x>0~ assez proche de ~0~. Pour ces réels, $\dfrac{f(x)}{x^n}<1$. On multiplie par ~x^n~, qui est strictement positif : **$f(x)<x^n$**. Près de ~0~, ~f~ finit par passer sous toutes les puissances.

      ```courbe
      x: -0.2 ; 0.6
      y: -0.02 ; 0.2
      grille: 0.1 ; 0.05
      z(x) = 0*sqrt(-x)   bleu
      f(x) = e^(-1/x)+0*sqrt(x)   bleu
      g(x) = x^2   rouge pointillé
      h(x) = x^3   vert pointillé
      description: La courbe de f, en bleu, est confondue avec l'axe des abscisses jusqu'à 0.1 environ. Elle reste sous celle de x², en rouge pointillé, et passe sous celle de x³, en vert pointillé, à gauche de 0.22 environ.
      ```

      En bleu, la courbe de ~f~ ; en pointillés, celles de ~x^2~ (rouge, la plus haute à droite de l'origine) et de ~x^3~ (verte). La courbe de ~f~ croise celle de ~x^3~ vers ~x=0.22~, puis, en allant vers ~0~, passe au-dessous.

   b. **Avec ~x>0~** : le taux de variation de ~f~ entre ~0~ et ~x~ est $\dfrac{f(x)-f(0)}{x-0}=\dfrac{f(x)}{x}$. D'après la question 2) a) avec ~n=1~, il tend vers ~0~.

      **Avec ~x<0~** : ~f(x)=0~, donc le taux de variation est égal à ~0~. Il tend aussi vers ~0~.

      Le taux de variation a la même limite finie des deux côtés. Donc **~f~ est dérivable en ~0~ et ~f'(0)=0~** : la courbe a pour tangente à l'origine l'axe des abscisses.

3.
   a. Les nombres ~f(x)~ et ~f(1-x)~ sont positifs ou nuls, car une exponentielle est strictement positive. Si ~x>0~, alors ~f(x)>0~. Si $x\leqslant0$, alors $1-x\geqslant1$, donc ~f(1-x)>0~. Dans les deux cas, le dénominateur est strictement positif : **~s(x)~ existe pour tout réel ~x~**.

      Si $x\leqslant0$, alors ~f(x)=0~, donc **~s(x)=0~**. Si $x\geqslant1$, alors $1-x\leqslant0$, donc ~f(1-x)=0~ et **~s(x)=1~**.

      Quand on remplace ~x~ par ~1-x~, le nombre ~1-x~ devient ~x~. Donc :

      $$s(1-x)=\dfrac{f(1-x)}{f(1-x)+f(x)}$$

      Les deux fractions ont le même dénominateur, et la somme de leurs numérateurs est ce dénominateur. Donc **~s(x)+s(1-x)=1~**.
   b. On minore le dénominateur. Soit ~x~ un réel de $\left]0\,;\dfrac{1}{2}\right]$. Alors $1-x\geqslant\dfrac{1}{2}>0$. La fonction inverse est décroissante sur $]0\,;+\infty[$, donc $\dfrac{1}{1-x}\leqslant2$, d'où $-\dfrac{1}{1-x}\geqslant-2$. La fonction exponentielle est croissante, donc $f(1-x)\geqslant\mathrm{e}^{-2}$. Ainsi :

      $$f(x)+f(1-x)\geqslant\mathrm{e}^{-2}$$

      On en déduit $0<s(x)\leqslant\dfrac{f(x)}{\mathrm{e}^{-2}}=\mathrm{e}^2f(x)$. On divise par ~x^n~, qui est strictement positif :

      $$0<\dfrac{s(x)}{x^n}\leqslant\mathrm{e}^2\times\dfrac{f(x)}{x^n}$$

      D'après la question 2) a), le membre de droite tend vers ~0~. D'après le théorème des gendarmes :

      $$\lim\limits_{x \to 0,\ x>0} \dfrac{s(x)}{x^n}=0$$

      Au départ, la luminosité reste donc plus petite que toute puissance de ~x~ : l'image quitte le noir **sans aucune secousse**. L'égalité ~1-s(x)=s(1-x)~ montre que l'arrivée est la symétrique du départ : quand ~x~ s'approche de ~1~, l'écart ~1-s(x)~ avec la pleine lumière se comporte comme ~s~ près de ~0~. **La fin est aussi douce que le début.**

      ```courbe
      x: -0.5 ; 1.5
      y: -0.2 ; 1.2
      grille: 0.5 ; 0.2
      f(x) = 0*sqrt(-x)   bleu
      s(x) = e^(-1/x)/(e^(-1/x)+e^(-1/(1-x)))+0*sqrt(x)*sqrt(1-x)   bleu
      g(x) = 1+0*sqrt(x-1)   bleu
      axes: x = temps (s) ; y = luminosité
      description: La courbe de s vaut 0 jusqu'à x = 0, monte doucement de 0 à 1 entre 0 et 1 en passant par le point (0.5 ; 0.5), puis vaut 1.
      ```

      La courbe de ~s~ est symétrique par rapport au point $(0.5\,;0.5)$.
