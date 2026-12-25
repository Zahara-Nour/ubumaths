L'idée : le produit $(MF'-MF)(MF'+MF)$ se calcule facilement, et la somme $MF'+MF$ est connue. On trouve ainsi chacune des deux distances, sans racine carrée.

1. **Sens direct.** Soit $M(x\,;y)$ un point de l'ellipse. On développe :

   $$\begin{align*} MF^2 &= (x-4)^2+y^2=x^2-8x+16+y^2 \\ MF'^2 &= (x+4)^2+y^2=x^2+8x+16+y^2 \end{align*}$$

   Donc $MF'^2-MF^2=16x$, c'est-à-dire $(MF'-MF)(MF'+MF)=16x$. Comme $MF'+MF=10$ :

   $$\begin{align*} MF'+MF &= 10 \\ MF'-MF &= \dfrac{8x}{5} \end{align*}$$

   En ajoutant et en soustrayant ces égalités, puis en divisant par ~2~, on obtient $MF'=5+\dfrac{4x}{5}$ et $MF=5-\dfrac{4x}{5}$. On écrit alors $MF^2$ de deux façons :

   $$\begin{align*} x^2-8x+16+y^2 &= 25-8x+\dfrac{16x^2}{25} \\ \dfrac{9x^2}{25}+y^2 &= 9 \\ \dfrac{x^2}{25}+\dfrac{y^2}{9} &= 1 \end{align*}$$

   **Réciproque.** Soit $M(x\,;y)$ tel que $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$. Alors $\dfrac{x^2}{25}\leqslant1$, donc ~-5<=x<=5~, et $y^2=9-\dfrac{9x^2}{25}$. Donc :

   $$\begin{align*} MF^2 &= x^2-8x+16+9-\dfrac{9x^2}{25} \\ &= \dfrac{16x^2}{25}-8x+25 \\ &= \left(5-\dfrac{4x}{5}\right)^2 \end{align*}$$

   Comme ~x<=5~, on a $5-\dfrac{4x}{5}\geqslant1$, donc $MF=5-\dfrac{4x}{5}$. De même, $MF'^2=\left(5+\dfrac{4x}{5}\right)^2$ et, comme ~x>=-5~, $MF'=5+\dfrac{4x}{5}$. La somme vaut ~10~ : $M$ est sur l'ellipse.

   **L'ellipse est exactement l'ensemble des points $M(x\,;y)$ tels que $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$.**

2. **Sens direct.** Soit $M(x\,;y)$ un point de l'ellipse. On a $MF^2=(x-c)^2+y^2$ et $MF'^2=(x+c)^2+y^2$, donc $MF'^2-MF^2=4cx$. En divisant par $MF'+MF=2a$, on obtient $MF'-MF=\dfrac{2cx}{a}$, puis $MF=a-\dfrac{cx}{a}$ et $MF'=a+\dfrac{cx}{a}$. On écrit $MF^2$ de deux façons, avec $b^2=a^2-c^2$ :

   $$\begin{align*} x^2-2cx+c^2+y^2 &= a^2-2cx+\dfrac{c^2x^2}{a^2} \\ \dfrac{a^2-c^2}{a^2}\,x^2+y^2 &= a^2-c^2 \\ \dfrac{b^2x^2}{a^2}+y^2 &= b^2 \end{align*}$$

   Comme ~c<a~, on a ~b>0~ : on divise par $b^2$ et on obtient $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$.

   **Réciproque.** Soit $M(x\,;y)$ tel que $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$. Alors ~-a<=x<=a~ et $y^2=b^2-\dfrac{b^2x^2}{a^2}$. Comme $c^2+b^2=a^2$ :

   $$\begin{align*} MF^2 &= x^2-2cx+c^2+b^2-\dfrac{b^2x^2}{a^2} \\ &= \dfrac{(a^2-b^2)x^2}{a^2}-2cx+a^2 \\ &= \dfrac{c^2x^2}{a^2}-2cx+a^2 \\ &= \left(a-\dfrac{cx}{a}\right)^2 \end{align*}$$

   Or $\dfrac{cx}{a}$ est compris entre ~-c~ et ~c~, donc $a-\dfrac{cx}{a}\geqslant a-c>0$ et $MF=a-\dfrac{cx}{a}$. De même $MF'=a+\dfrac{cx}{a}$ : la somme vaut ~2a~, et $M$ est sur l'ellipse.

   **Le massif.** Pour ~y=0~, on trouve ~x=a~ ou ~x=-a~ ; pour ~x=0~, on trouve ~y=b~ ou ~y=-b~. De plus, l'équation impose ~-a<=x<=a~ et ~-b<=y<=b~. L'ellipse a donc pour longueur ~2a~ et pour largeur ~2b~. On veut ~2a=4~ et ~2b=2.4~, donc ~a=2~ et ~b=1.2~. Alors $c^2=a^2-b^2=2.56$ et, comme ~c>0~, ~c=1.6~.

   **Les piquets sont sur le grand axe, à ~1.6~ m de part et d'autre du centre, donc à ~3.2~ m l'un de l'autre, avec ~4~ m de corde entre eux.**

3. On remplace ~x~ et ~y~ par les coordonnées de $Q$ dans le premier membre de l'équation de l'ellipse :

   $$\begin{align*} \dfrac{x^2}{25}+\dfrac{1}{9}\left(\dfrac{3y}{5}\right)^2 &= \dfrac{x^2}{25}+\dfrac{1}{9}\times\dfrac{9y^2}{25} \\ &= \dfrac{x^2+y^2}{25} \end{align*}$$

   Donc $Q$ est sur l'ellipse si et seulement si ~x^2+y^2=25~, c'est-à-dire si et seulement si $P$ est sur $\mathcal{C}$. De plus, tout point $(x\,;Y)$ de l'ellipse s'obtient ainsi, à partir de $P\left(x\,;\dfrac{5Y}{3}\right)$ : **l'ellipse est le cercle aplati**.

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

   Quand on aplatit le disque, chaque bande garde sa largeur et sa hauteur est multipliée par $\dfrac{3}{5}$. Son aire est donc multipliée par $\dfrac{3}{5}$, et l'aire totale aussi :

   $$\pi\times5^2\times\dfrac{3}{5}=15\pi\approx47.1$$

   L'aire de l'intérieur de l'ellipse est $15\pi$ m², soit environ **~47.1~ m²**.

4. On place le Soleil en $F(c\,;0)$. D'après la question 2), la distance de la comète $M(x\,;y)$ au Soleil est $MF=a-\dfrac{cx}{a}$, avec ~-a<=x<=a~. Quand ~x~ augmente, cette distance diminue. Elle est donc la plus petite pour ~x=a~, où elle vaut ~a-c~, et la plus grande pour ~x=-a~, où elle vaut ~a+c~ :

   $$\begin{align*} a-c &\approx 17.8-17.2=0.6 \\ a+c &\approx 17.8+17.2=35 \end{align*}$$

   La comète passe à environ **~0.6~ ua** du Soleil au plus près et s'en éloigne jusqu'à environ **~35~ ua**.
