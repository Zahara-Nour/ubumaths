The idea: the product $(MF'-MF)(MF'+MF)$ is easy to work out, and the sum $MF'+MF$ is known. This gives each of the two distances, without square roots.

1. **Direct part.** Let $M(x\,;y)$ be a point on the ellipse. We expand:

   $$\begin{align*} MF^2 &= (x-4)^2+y^2=x^2-8x+16+y^2 \\ MF'^2 &= (x+4)^2+y^2=x^2+8x+16+y^2 \end{align*}$$

   So $MF'^2-MF^2=16x$, that is, $(MF'-MF)(MF'+MF)=16x$. Since $MF'+MF=10$:

   $$\begin{align*} MF'+MF &= 10 \\ MF'-MF &= \dfrac{8x}{5} \end{align*}$$

   Adding and subtracting these equalities, then dividing by ~2~, we obtain $MF'=5+\dfrac{4x}{5}$ and $MF=5-\dfrac{4x}{5}$. We then write $MF^2$ in two ways:

   $$\begin{align*} x^2-8x+16+y^2 &= 25-8x+\dfrac{16x^2}{25} \\ \dfrac{9x^2}{25}+y^2 &= 9 \\ \dfrac{x^2}{25}+\dfrac{y^2}{9} &= 1 \end{align*}$$

   **Converse.** Let $M(x\,;y)$ be such that $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$. Then $\dfrac{x^2}{25}\leqslant1$, so ~-5<=x<=5~, and $y^2=9-\dfrac{9x^2}{25}$. So:

   $$\begin{align*} MF^2 &= x^2-8x+16+9-\dfrac{9x^2}{25} \\ &= \dfrac{16x^2}{25}-8x+25 \\ &= \left(5-\dfrac{4x}{5}\right)^2 \end{align*}$$

   Since ~x<=5~, we have $5-\dfrac{4x}{5}\geqslant1$, so $MF=5-\dfrac{4x}{5}$. In the same way, $MF'^2=\left(5+\dfrac{4x}{5}\right)^2$ and, since ~x>=-5~, $MF'=5+\dfrac{4x}{5}$. The sum is ~10~: $M$ lies on the ellipse.

   **The ellipse is exactly the set of points $M(x\,;y)$ such that $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$.**

2. **Direct part.** Let $M(x\,;y)$ be a point on the ellipse. We have $MF^2=(x-c)^2+y^2$ and $MF'^2=(x+c)^2+y^2$, so $MF'^2-MF^2=4cx$. Dividing by $MF'+MF=2a$, we obtain $MF'-MF=\dfrac{2cx}{a}$, then $MF=a-\dfrac{cx}{a}$ and $MF'=a+\dfrac{cx}{a}$. We write $MF^2$ in two ways, with $b^2=a^2-c^2$:

   $$\begin{align*} x^2-2cx+c^2+y^2 &= a^2-2cx+\dfrac{c^2x^2}{a^2} \\ \dfrac{a^2-c^2}{a^2}\,x^2+y^2 &= a^2-c^2 \\ \dfrac{b^2x^2}{a^2}+y^2 &= b^2 \end{align*}$$

   Since ~c<a~, we have ~b>0~: we divide by $b^2$ and obtain $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$.

   **Converse.** Let $M(x\,;y)$ be such that $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$. Then ~-a<=x<=a~ and $y^2=b^2-\dfrac{b^2x^2}{a^2}$. Since $c^2+b^2=a^2$:

   $$\begin{align*} MF^2 &= x^2-2cx+c^2+b^2-\dfrac{b^2x^2}{a^2} \\ &= \dfrac{(a^2-b^2)x^2}{a^2}-2cx+a^2 \\ &= \dfrac{c^2x^2}{a^2}-2cx+a^2 \\ &= \left(a-\dfrac{cx}{a}\right)^2 \end{align*}$$

   Now $\dfrac{cx}{a}$ lies between ~-c~ and ~c~, so $a-\dfrac{cx}{a}\geqslant a-c>0$ and $MF=a-\dfrac{cx}{a}$. In the same way $MF'=a+\dfrac{cx}{a}$: the sum is ~2a~, and $M$ lies on the ellipse.

   **The flower bed.** For ~y=0~, we find ~x=a~ or ~x=-a~; for ~x=0~, we find ~y=b~ or ~y=-b~. Moreover, the equation requires ~-a<=x<=a~ and ~-b<=y<=b~. So the ellipse has length ~2a~ and width ~2b~. We want ~2a=4~ and ~2b=2.4~, so ~a=2~ and ~b=1.2~. Then $c^2=a^2-b^2=2.56$ and, since ~c>0~, ~c=1.6~.

   **The pegs are on the long axis, ~1.6~ m either side of the centre, so ~3.2~ m apart, with ~4~ m of string between them.**

3. We replace ~x~ and ~y~ with the coordinates of $Q$ in the left-hand side of the equation of the ellipse:

   $$\begin{align*} \dfrac{x^2}{25}+\dfrac{1}{9}\left(\dfrac{3y}{5}\right)^2 &= \dfrac{x^2}{25}+\dfrac{1}{9}\times\dfrac{9y^2}{25} \\ &= \dfrac{x^2+y^2}{25} \end{align*}$$

   So $Q$ lies on the ellipse if and only if ~x^2+y^2=25~, that is, if and only if $P$ lies on $\mathcal{C}$. Moreover, every point $(x\,;Y)$ on the ellipse is obtained in this way, from $P\left(x\,;\dfrac{5Y}{3}\right)$: **the ellipse is the flattened circle**.

   ```figure
   fenetre: -6 ; 6 ; -5.8 ; 5.8
   axes: oui
   graduations: non
   description: The ellipse with foci F and F′, which meets the axes at 5, −5, 3 and −3, inside the dashed circle with centre O and radius 5. The point P(3 ; 4) of the circle moves down to Q(3 ; 2.4) on the ellipse.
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
   texte(-4.4, 4.2, "circle", couleur="bleu")
   texte(-1.5, 2.2, "ellipse", couleur="orange")
   ```

   When the disc is flattened, each strip keeps its width and its height is multiplied by $\dfrac{3}{5}$. So its area is multiplied by $\dfrac{3}{5}$, and so is the total area:

   $$\pi\times5^2\times\dfrac{3}{5}=15\pi\approx47.1$$

   The area inside the ellipse is $15\pi$ m², that is, about **~47.1~ m²**.

4. We place the Sun at $F(c\,;0)$. By question 2), the distance from the comet $M(x\,;y)$ to the Sun is $MF=a-\dfrac{cx}{a}$, with ~-a<=x<=a~. As ~x~ increases, this distance decreases. So it is smallest for ~x=a~, where it is ~a-c~, and greatest for ~x=-a~, where it is ~a+c~:

   $$\begin{align*} a-c &\approx 17.8-17.2=0.6 \\ a+c &\approx 17.8+17.2=35 \end{align*}$$

   At its closest, the comet is about **~0.6~ au** from the Sun, and it moves as far away as about **~35~ au**.
