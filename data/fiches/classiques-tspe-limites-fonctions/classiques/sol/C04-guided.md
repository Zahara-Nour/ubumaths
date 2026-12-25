On ramène chaque limite à celle d'une exponentielle, en posant une nouvelle variable. Près de ~0~, la croissance comparée fait le reste.

1.
   a. On pose $X=-\dfrac{1}{x}$, donc $u(x)=\mathrm{e}^X$.

      **Avec ~x>0~** : quand ~x~ tend vers ~0~, ~X~ tend vers $-\infty$. Or $\mathrm{e}^X$ tend vers ~0~ quand ~X~ tend vers $-\infty$. Par composition :

      $$\lim\limits_{x \to 0,\ x>0} u(x)=0$$

      **Avec ~x<0~** : quand ~x~ tend vers ~0~, ~X~ tend vers $+\infty$. Or $\mathrm{e}^X$ tend vers $+\infty$ quand ~X~ tend vers $+\infty$. Par composition :

      $$\lim\limits_{x \to 0,\ x<0} u(x)=+\infty$$

      **La droite d'équation ~x=0~ est asymptote verticale à la courbe de ~u~**, du côté gauche seulement.
   b. Quand ~x~ tend vers $+\infty$ ou vers $-\infty$, $X=-\dfrac{1}{x}$ tend vers ~0~. Or $\mathrm{e}^X$ tend vers $\mathrm{e}^0=1$ quand ~X~ tend vers ~0~. Par composition, **~u(x)~ tend vers ~1~ en $+\infty$ et en $-\infty$**. La droite d'équation ~y=1~ est asymptote horizontale à la courbe de ~u~ en $+\infty$ et en $-\infty$.

2.
   a. Comme ~0<a<b~ et que la fonction inverse est strictement décroissante sur $]0\,;+\infty[$, on a $\dfrac{1}{a}>\dfrac{1}{b}$, donc $-\dfrac{1}{a}<-\dfrac{1}{b}$. La fonction exponentielle est strictement croissante, donc ~f(a)<f(b)~. **La fonction ~f~ est strictement croissante sur $]0\,;+\infty[$.**
   b. Soit ~x>0~. Une exponentielle est strictement positive, donc ~f(x)>0~. De plus, $-\dfrac{1}{x}<0$ et la fonction exponentielle est strictement croissante, donc $f(x)<\mathrm{e}^0=1$. Ainsi **~0<f(x)<1~**.
   c. $f(0.1)=\mathrm{e}^{-10}\approx4.5\times10^{-5}$. De plus, ~f~ est croissante sur $]0\,;+\infty[$, donc pour tout ~x~ de $]0\,;0.07]$ :

      $$f(x)\leqslant f(0.07)\approx6.2\times10^{-7}$$

      Donc **$f(x)<10^{-6}$**. Sur un écran, la courbe est confondue avec l'axe des abscisses.

3.
   a. Comme $x=\dfrac{1}{X}$, on a $x^n=\dfrac{1}{X^n}$ et $f(x)=\mathrm{e}^{-X}=\dfrac{1}{\mathrm{e}^X}$. Donc :

      $$\dfrac{f(x)}{x^n}=\dfrac{X^n}{\mathrm{e}^X}$$

      Quand ~x~ tend vers ~0~ avec ~x>0~, ~X~ tend vers $+\infty$. Par croissance comparée, $\dfrac{\mathrm{e}^X}{X^n}$ tend vers $+\infty$, donc son inverse tend vers ~0~. Par composition :

      $$\lim\limits_{x \to 0,\ x>0} \dfrac{f(x)}{x^n}=0$$

      Écrite avec ~x~, c'était une forme indéterminée du type « $\dfrac{0}{0}$ ».
   b. L'intervalle ouvert de bornes ~-1~ et ~1~ contient la limite ~0~. Par définition, il contient $\dfrac{f(x)}{x^n}$ pour tout ~x>0~ assez proche de ~0~. Pour ces réels, $\dfrac{f(x)}{x^n}<1$. On multiplie par ~x^n~, qui est strictement positif : **$f(x)<x^n$**.
   c. On calcule avec la calculatrice.

      Pour $x=\dfrac{1}{20}$, $f(x)=\mathrm{e}^{-20}\approx2.1\times10^{-9}$ et $x^{10}\approx9.8\times10^{-14}$ : ~f(x)~ est **plus grand** que ~x^{10}~.

      Pour $x=\dfrac{1}{50}$, $f(x)=\mathrm{e}^{-50}\approx1.9\times10^{-22}$ et $x^{10}\approx1.0\times10^{-17}$ : ~f(x)~ est **plus petit** que ~x^{10}~.

      **Ce n'est pas contradictoire** : le résultat de la question 3) b) vaut pour ~x~ « assez proche de ~0~ ». Pour ~n=10~, le nombre $\dfrac{1}{20}$ n'est pas encore assez proche.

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

   d. Si $n\leqslant9$, alors $\dfrac{x^{10}}{x^n}=x^{10-n}$, avec un exposant au moins égal à ~1~ : le quotient tend vers ~0~. Si ~n=10~, il vaut toujours ~1~. Si $n\geqslant11$, il est égal à $\dfrac{1}{x^{n-10}}$ et tend vers $+\infty$. **Seuls les entiers de ~1~ à ~9~ conviennent.** Pour ~f~, au contraire, tous les entiers conviennent : ~f~ est plus plate en ~0~ que toutes les puissances.

4. **Avec ~x>0~.** Le taux de variation est $\dfrac{f(x)-f(0)}{x-0}=\dfrac{f(x)}{x}$. D'après la question 3) a) avec ~n=1~, il tend vers ~0~.

   **Avec ~x<0~.** On a ~f(x)=0~, donc le taux de variation est égal à ~0~ : il tend aussi vers ~0~.

   Le taux de variation a la même limite finie des deux côtés. Donc **~f~ est dérivable en ~0~ et ~f'(0)=0~** : la courbe a pour tangente à l'origine l'axe des abscisses.

5.
   a. Les nombres ~f(x)~ et ~f(1-x)~ sont positifs ou nuls. Si ~x>0~, alors ~f(x)>0~. Si $x\leqslant0$, alors $1-x\geqslant1$, donc ~f(1-x)>0~. Dans les deux cas, ~f(x)+f(1-x)>0~ : le dénominateur ne s'annule jamais et **~s(x)~ existe pour tout réel ~x~**.

      Si $x\leqslant0$, alors ~f(x)=0~, donc **~s(x)=0~**. Si $x\geqslant1$, alors $1-x\leqslant0$, donc ~f(1-x)=0~ et $s(x)=\dfrac{f(x)}{f(x)}$, c'est-à-dire **~s(x)=1~**.
   b. Quand on remplace ~x~ par ~1-x~, le nombre ~1-x~ devient ~x~. Donc :

      $$s(1-x)=\dfrac{f(1-x)}{f(1-x)+f(x)}$$

      Les deux fractions ont le même dénominateur. La somme de leurs numérateurs est ce dénominateur, donc **~s(x)+s(1-x)=1~**. Pour $x=\dfrac{1}{2}$, on obtient $2s\left(\dfrac{1}{2}\right)=1$, donc $s\left(\dfrac{1}{2}\right)=\dfrac{1}{2}$.

      On calcule ensuite :

      $$\begin{align*} s(0.2) &= \dfrac{\mathrm{e}^{-5}}{\mathrm{e}^{-5}+\mathrm{e}^{-1.25}}\approx0.023 \\ s(0.3) &= \dfrac{f(0.3)}{f(0.3)+f(0.7)}\approx0.130 \end{align*}$$

   c. Soit ~x~ un réel de $\left]0\,;\dfrac{1}{2}\right]$. Alors ~f(x)>0~ et le dénominateur est strictement positif, donc ~s(x)>0~. De plus, $1-x\geqslant\dfrac{1}{2}$ et ~f~ est croissante sur $]0\,;+\infty[$, donc :

      $$f(x)+f(1-x)\geqslant f\left(\dfrac{1}{2}\right)=\mathrm{e}^{-2}$$

      On divise ~f(x)~, qui est positif, par ces deux nombres : $s(x)\leqslant\dfrac{f(x)}{\mathrm{e}^{-2}}=\mathrm{e}^2f(x)$. Donc **$0<s(x)\leqslant\mathrm{e}^2f(x)$**.
   d. Pour tout ~x~ de $\left]0\,;\dfrac{1}{2}\right]$, on divise par ~x^n~, qui est strictement positif :

      $$0<\dfrac{s(x)}{x^n}\leqslant\mathrm{e}^2\times\dfrac{f(x)}{x^n}$$

      D'après la question 3) a), le membre de droite tend vers ~0~. D'après le théorème des gendarmes :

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
