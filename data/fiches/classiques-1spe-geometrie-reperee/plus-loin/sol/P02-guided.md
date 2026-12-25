L'idée : le produit $(MF'-MF)(MF'+MF)$ se calcule facilement, et la somme $MF'+MF$ est connue. On trouve ainsi chacune des deux distances, sans racine carrée.

1.
   a. Si ~-4<=x<=4~, le point $M$ est sur le segment $[FF']$, donc $MF+MF'=FF'=8$ : aucun de ces points ne convient.

      Si ~x>4~, alors $MF=x-4$ et $MF'=x+4$ : la somme vaut ~2x~, et ~2x=10~ équivaut à ~x=5~.

      Si ~x< -4~, alors $MF=4-x$ et $MF'=-4-x$ : la somme vaut ~-2x~, et ~-2x=10~ équivaut à ~x=-5~.

      L'ellipse coupe donc l'axe des abscisses en **$(5\,;0)$ et $(-5\,;0)$**.

   b. Un point $M(0\,;y)$ est à la même distance de $F$ et de $F'$ : $MF=MF'=\sqrt{16+y^2}$. Il est sur l'ellipse si et seulement si cette distance vaut ~5~, c'est-à-dire ~16+y^2=25~, ou encore ~y^2=9~.

      L'ellipse coupe l'axe des ordonnées en **$(0\,;3)$ et $(0\,;-3)$**.

2.
   a. On développe :

      $$\begin{align*} MF^2 &= (x-4)^2+y^2=x^2-8x+16+y^2 \\ MF'^2 &= (x+4)^2+y^2=x^2+8x+16+y^2 \end{align*}$$

      En soustrayant, on obtient $MF'^2-MF^2=8x-(-8x)=16x$.

   b. On factorise : $(MF'-MF)(MF'+MF)=16x$. Comme $MF'+MF=10$, on a $MF'-MF=\dfrac{16x}{10}=\dfrac{8x}{5}$. On connaît donc la somme et la différence des deux distances :

      $$\begin{align*} MF'+MF &= 10 \\ MF'-MF &= \dfrac{8x}{5} \end{align*}$$

      En ajoutant, $2MF'=10+\dfrac{8x}{5}$ ; en soustrayant, $2MF=10-\dfrac{8x}{5}$. On divise par ~2~ : $MF'=5+\dfrac{4x}{5}$ et $MF=5-\dfrac{4x}{5}$.

   c. On a d'une part $MF^2=x^2-8x+16+y^2$, d'autre part $MF^2=\left(5-\dfrac{4x}{5}\right)^2$. Donc :

      $$\begin{align*} x^2-8x+16+y^2 &= 25-8x+\dfrac{16x^2}{25} \\ \dfrac{9x^2}{25}+y^2 &= 9 \\ \dfrac{x^2}{25}+\dfrac{y^2}{9} &= 1 \end{align*}$$

      La dernière ligne s'obtient en divisant par ~9~.

   d. Comme $\dfrac{y^2}{9}\geqslant0$, on a $\dfrac{x^2}{25}\leqslant1$, donc ~x^2<=25~ et ~-5<=x<=5~. De plus $y^2=9-\dfrac{9x^2}{25}$. On remplace dans $MF^2$ :

      $$\begin{align*} MF^2 &= x^2-8x+16+9-\dfrac{9x^2}{25} \\ &= \dfrac{16x^2}{25}-8x+25 \\ &= \left(5-\dfrac{4x}{5}\right)^2 \end{align*}$$

      Comme ~x<=5~, on a $5-\dfrac{4x}{5}\geqslant1$ : ce nombre est positif, donc $MF=5-\dfrac{4x}{5}$.

      Le calcul de $MF'^2$ est le même avec ~8x~ à la place de ~-8x~ : $MF'^2=\left(5+\dfrac{4x}{5}\right)^2$. Comme ~x>=-5~, on a $5+\dfrac{4x}{5}\geqslant1$, donc $MF'=5+\dfrac{4x}{5}$.

      La somme vaut $MF+MF'=10$ : $M$ est sur l'ellipse. **L'ellipse est donc exactement l'ensemble des points $M(x\,;y)$ tels que $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$.**

3.
   a. **Sens direct.** Soit $M(x\,;y)$ un point de l'ellipse. On a $MF^2=(x-c)^2+y^2$ et $MF'^2=(x+c)^2+y^2$, donc $MF'^2-MF^2=4cx$. En divisant par $MF'+MF=2a$, on obtient $MF'-MF=\dfrac{2cx}{a}$. Avec $MF'+MF=2a$, on en déduit **$MF=a-\dfrac{cx}{a}$** et $MF'=a+\dfrac{cx}{a}$.

      On écrit $MF^2$ de deux façons, avec $b^2=a^2-c^2$ :

      $$\begin{align*} x^2-2cx+c^2+y^2 &= a^2-2cx+\dfrac{c^2x^2}{a^2} \\ \dfrac{a^2-c^2}{a^2}\,x^2+y^2 &= a^2-c^2 \\ \dfrac{b^2x^2}{a^2}+y^2 &= b^2 \end{align*}$$

      Comme ~c<a~, on a ~b>0~ : on divise par $b^2$ et on obtient $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$.

      **Réciproque.** Soit $M(x\,;y)$ tel que $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$. Alors ~-a<=x<=a~ et $y^2=b^2-\dfrac{b^2x^2}{a^2}$. Comme $c^2+b^2=a^2$ :

      $$\begin{align*} MF^2 &= x^2-2cx+c^2+b^2-\dfrac{b^2x^2}{a^2} \\ &= \dfrac{(a^2-b^2)x^2}{a^2}-2cx+a^2 \\ &= \dfrac{c^2x^2}{a^2}-2cx+a^2 \\ &= \left(a-\dfrac{cx}{a}\right)^2 \end{align*}$$

      Comme ~-a<=x<=a~, le nombre $\dfrac{cx}{a}$ est compris entre ~-c~ et ~c~, donc $a-\dfrac{cx}{a}\geqslant a-c>0$. Ainsi $MF=a-\dfrac{cx}{a}$. De même $MF'=a+\dfrac{cx}{a}$, et la somme vaut ~2a~ : $M$ est sur l'ellipse.

   b. Pour ~y=0~, l'équation donne $x^2=a^2$ : les points sont **$(a\,;0)$ et $(-a\,;0)$**. Pour ~x=0~, elle donne $y^2=b^2$ : les points sont **$(0\,;b)$ et $(0\,;-b)$**.

      Pour tout point de l'ellipse, $\dfrac{x^2}{a^2}\leqslant1$ et $\dfrac{y^2}{b^2}\leqslant1$, donc ~-a<=x<=a~ et ~-b<=y<=b~. L'ellipse a donc pour longueur **~2a~** et pour largeur **~2b~**.

   c. On veut ~2a=4~ et ~2b=2.4~, donc ~a=2~ et ~b=1.2~. Or $b^2=a^2-c^2$, donc :

      $$\begin{align*} c^2 &= a^2-b^2 \\ &= 4-1.44=2.56 \end{align*}$$

      Comme ~c>0~, ~c=1.6~. **Les piquets doivent être à $2c=3.2$ m l'un de l'autre, avec ~4~ m de corde entre eux.**

4.
   a. On remplace ~x~ et ~y~ par les coordonnées de $Q$ dans le premier membre de l'équation de l'ellipse :

      $$\begin{align*} \dfrac{x^2}{25}+\dfrac{1}{9}\left(\dfrac{3y}{5}\right)^2 &= \dfrac{x^2}{25}+\dfrac{1}{9}\times\dfrac{9y^2}{25} \\ &= \dfrac{x^2+y^2}{25} \end{align*}$$

      Donc $Q$ est sur l'ellipse si et seulement si $\dfrac{x^2+y^2}{25}=1$, c'est-à-dire ~x^2+y^2=25~ : cela signifie que $P$ est sur $\mathcal{C}$.

      De plus, tout point $(x\,;Y)$ de l'ellipse s'obtient ainsi, à partir de $P\left(x\,;\dfrac{5Y}{3}\right)$. **L'ellipse est le cercle aplati** : on garde les abscisses et on multiplie les ordonnées par $\dfrac{3}{5}$.

      ```figure
      fenetre: -6 ; 6 ; -5.8 ; 5.8
      axes: oui
      graduations: non
      description: L'ellipse de foyers F et F′, qui coupe les axes en 5, −5, 3 et −3, à l'intérieur du cercle de centre O et de rayon 5 en tirets. Le point P(3 ; 4) du cercle descend en Q(3 ; 2.4) sur l'ellipse.
      ---
      O = point(0, 0, etiquette="bas-gauche")
      F = point(4, 0, etiquette="bas")
      F' = point(-4, 0, etiquette="bas")
      cercle(O, rayon=5, couleur="bleu", trait="tirets")
      pour i de 0 a 72:
          E[i] = point(5*cos(5*i), 3*sin(5*i), visible=faux)
      pour i de 0 a 71:
          segment(E[i], E[i+1], couleur="orange")
      P = point(3, 4, couleur="bleu")
      Q = point(3, 2.4, couleur="orange", etiquette="bas-gauche")
      segment(P, Q, couleur="noir", trait="pointilles")
      texte(-4.4, 4.2, "cercle", couleur="bleu")
      texte(-1.5, 2.2, "ellipse", couleur="orange")
      ```

   b. Chaque bande garde sa largeur, et sa hauteur est multipliée par $\dfrac{3}{5}$ : son aire est donc multipliée par $\dfrac{3}{5}$. Il en est de même pour la somme de toutes les bandes :

      $$\pi\times5^2\times\dfrac{3}{5}=15\pi\approx47.1$$

      L'aire de l'intérieur de l'ellipse est $15\pi$ m², soit environ **~47.1~ m²**.

5.
   a. Sur l'ellipse, ~-a<=x<=a~. Quand ~x~ augmente, $a-\dfrac{cx}{a}$ diminue, car $\dfrac{c}{a}>0$. Pour ~x=a~, $MF=a-c$ ; pour ~x=-a~, $MF=a+c$. Donc **$MF$ varie entre ~a-c~ et ~a+c~**, et ces deux valeurs sont atteintes aux points $(a\,;0)$ et $(-a\,;0)$.

   b. $$\begin{align*} a-c &\approx 17.8-17.2=0.6 \\ a+c &\approx 17.8+17.2=35 \end{align*}$$

      La comète passe à environ **~0.6~ ua** du Soleil au plus près, plus près que la Terre, et s'en éloigne jusqu'à environ **~35~ ua**.
