Tout repose sur une égalité : développer $(x-a)(x-b)(x-c)$ fait apparaître la somme des racines, la somme de leurs produits deux à deux et leur produit.

1.
   a. On développe les deux premiers facteurs :

      $$(x-a)(x-b)=x^2-(a+b)x+ab$$

      On multiplie ensuite par ~x-c~ :

      $$\begin{align*} &\left(x^2-(a+b)x+ab\right)(x-c) \\ &= x^3-cx^2-(a+b)x^2 \\ &+(a+b)cx+abx-abc \\ &= x^3-(a+b+c)x^2 \\ &+(ac+bc+ab)x-abc \end{align*}$$

      Comme $ac+bc+ab=ab+bc+ca$, c'est l'égalité demandée.

   b. D'après l'outil 2, $x^3+mx^2+nx+r=(x-a)(x-b)(x-c)$ pour tout réel ~x~. On compare les coefficients avec ceux de la question a) (outil 1) : $m=-(a+b+c)$, $n=ab+bc+ca$ et $r=-abc$. Donc :

      $$\begin{align*} a+b+c &= -m \\ ab+bc+ca &= n \\ abc &= -r \end{align*}$$

   c. On multiplie ~a~, puis ~b~, puis ~c~ par la seconde parenthèse :

      $$\begin{align*} a(a+b+c) &= a^2+ab+ac \\ b(a+b+c) &= ab+b^2+bc \\ c(a+b+c) &= ca+bc+c^2 \end{align*}$$

      On additionne ces trois lignes. Chaque produit $ab$, $bc$ et $ca$ apparaît deux fois, d'où :

      $$(a+b+c)^2=a^2+b^2+c^2+2(ab+bc+ca)$$

2.
   a. On remplace les trois sommes par leurs valeurs dans l'égalité de la question 1) a). Pour tout réel ~x~ :

      $$(x-a)(x-b)(x-c)=x^3-4x^2+x+6$$

      Pour ~x=a~, ~x=b~ ou ~x=c~, l'un des facteurs est nul, donc le produit est nul. **Les trois nombres cherchés sont des solutions de ~x^3-4x^2+x+6=0~.** De plus, il n'y a pas d'autre solution, car un produit est nul seulement si l'un de ses facteurs est nul.

   b. On remplace ~x~ par ~-1~ : ~(-1)^3-4*(-1)^2+(-1)+6=-1-4-1+6=0~. Le nombre ~-1~ est bien une solution. On développe ensuite le membre de droite :

      $$\begin{align*} &(x+1)(x^2-5x+6) \\ &= x^3-5x^2+6x+x^2-5x+6 \\ &= x^3-4x^2+x+6 \end{align*}$$

   c. L'équation s'écrit $(x+1)(x^2-5x+6)=0$, c'est-à-dire ~x=-1~ ou ~x^2-5x+6=0~. Le discriminant de ~x^2-5x+6~ vaut $\Delta=(-5)^2-4\times1\times6=1$. Les deux solutions sont $\dfrac{5-1}{2}=2$ et $\dfrac{5+1}{2}=3$.

      L'équation a exactement trois solutions, qui sont donc les trois nombres cherchés : **~-1~, ~2~ et ~3~**, dans n'importe quel ordre. On vérifie :

      $$\begin{align*} -1+2+3 &= 4 \\ (-1)\times2+2\times3+3\times(-1) &= -2+6-3=1 \\ (-1)\times2\times3 &= -6 \end{align*}$$

3.
   a. Le pavé a ~4~ arêtes de chaque longueur, donc $4(a+b+c)=48$, d'où $a+b+c=12$.

      Il a ~2~ faces de chaque sorte, d'aires $ab$, $bc$ et $ca$, donc $2(ab+bc+ca)=94$, d'où $ab+bc+ca=47$.

      Son volume est $abc$, donc $abc=60$.

   b. D'après la question 1) c), $a^2+b^2+c^2=(a+b+c)^2-2(ab+bc+ca)$. Donc :

      $$d^2=12^2-2\times47=144-94=50$$

      La longueur ~d~ est positive, donc $d=\sqrt{50}=5\sqrt{2}$. **La grande diagonale mesure $5\sqrt{2}\,\text{cm}$, soit environ $7.07\,\text{cm}$**, alors qu'on ne connaît pas encore les dimensions.

   c. Comme à la question 2) a), ~a~, ~b~ et ~c~ sont des solutions de l'équation :

      $$x^3-12x^2+47x-60=0$$

      On remplace ~x~ par ~3~ : ~27-108+141-60=0~. Le nombre ~3~ est bien une solution. On développe :

      $$\begin{align*} &(x-3)(x^2+px+q) \\ &= x^3+px^2+qx-3x^2-3px-3q \\ &= x^3+(p-3)x^2+(q-3p)x-3q \end{align*}$$

      On compare les coefficients avec ceux de ~x^3-12x^2+47x-60~ :

      $$\begin{align*} p-3 &= -12 \\ q-3p &= 47 \\ -3q &= -60 \end{align*}$$

      La première égalité donne ~p=-9~ et la troisième donne ~q=20~. La deuxième est alors vérifiée : ~20-3*(-9)=47~. Donc :

      $$x^3-12x^2+47x-60=(x-3)(x^2-9x+20)$$

   d. Les dimensions sont ~3~ et les solutions de ~x^2-9x+20=0~. Le discriminant vaut $\Delta=(-9)^2-4\times1\times20=1$. Les solutions sont $\dfrac{9-1}{2}=4$ et $\dfrac{9+1}{2}=5$.

      **Le pavé a pour dimensions $3\,\text{cm}$, $4\,\text{cm}$ et $5\,\text{cm}$.** On retrouve ~d^2=9+16+25=50~, donc $d=5\sqrt{2}$.

4.
   a. On calcule les quatre valeurs :

      | $x$ | $-2$ | $-1$ | $1$ | $2$ |
      | --- | --- | --- | --- | --- |
      | $f(x)$ | $-1$ | $3$ | $-1$ | $3$ |

      La fonction ~f~ change de signe entre ~-2~ et ~-1~, entre ~-1~ et ~1~, puis entre ~1~ et ~2~. La courbe coupe donc l'axe des abscisses au moins une fois dans chacun de ces trois intervalles. **L'équation a au moins trois solutions distinctes**, avec :

      $$-2<a<-1<b<1<c<2$$

      ```courbe
      x: -3 ; 3
      y: -3 ; 4
      taille: petite
      f(x) = x^3 - 3x + 1   bleu
      description: La courbe de la fonction f coupe trois fois l'axe des abscisses.
      ```

   b. D'après l'outil 2, $f(x)=(x-a)(x-b)(x-c)$ pour tout réel ~x~. Ce produit est nul seulement si ~x=a~, ~x=b~ ou ~x=c~ : **il n'y a pas d'autre solution**.

      On écrit $f(x)=x^3+0x^2-3x+1$. Avec ~m=0~, ~n=-3~ et ~r=1~, la question 1) b) donne :

      $$\begin{align*} a+b+c &= 0 \\ ab+bc+ca &= -3 \\ abc &= -1 \end{align*}$$

   c. D'après la question 1) c) :

      $$\begin{align*} &a^2+b^2+c^2 \\ &= (a+b+c)^2-2(ab+bc+ca) \\ &= 0-2\times(-3) \\ &= 6 \end{align*}$$

      **La somme des carrés des trois solutions vaut ~6~.**

   d. On a ~f(0)=1~, donc ~0~ n'est pas une solution : ~a~, ~b~ et ~c~ ne sont pas nuls et on peut diviser par ces nombres. Le dénominateur commun est $abc$ :

      $$\begin{align*} \dfrac{1}{a}+\dfrac{1}{b}+\dfrac{1}{c} &= \dfrac{bc+ca+ab}{abc} \\ &= \dfrac{-3}{-1} \\ &= 3 \end{align*}$$

      **La somme des inverses des trois solutions vaut ~3~.**

   e. Le nombre ~a~ est une solution de l'équation, donc $a^3-3a+1=0$, c'est-à-dire $a^3=3a-1$. De même, $b^3=3b-1$ et $c^3=3c-1$. On additionne ces trois égalités :

      $$a^3+b^3+c^3=3(a+b+c)-3=-3$$

      **La somme des cubes des trois solutions vaut ~-3~.**

   f. Avec les valeurs approchées, $a^2+b^2+c^2\approx5.998$, $a^3+b^3+c^3\approx-2.997$ et :

      $$\dfrac{1}{a}+\dfrac{1}{b}+\dfrac{1}{c}\approx3.002$$

      Ces résultats sont très proches de ~6~, ~-3~ et ~3~ : les petits écarts viennent des arrondis. **On a obtenu des valeurs exactes sans connaître les solutions.**
