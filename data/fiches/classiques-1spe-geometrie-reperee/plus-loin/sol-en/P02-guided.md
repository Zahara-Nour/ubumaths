The idea: the product $(MF'-MF)(MF'+MF)$ is easy to work out, and the sum $MF'+MF$ is known. This gives each of the two distances, without square roots.

1.
   a. If ~-4<=x<=4~, the point $M$ lies on the segment $[FF']$, so $MF+MF'=FF'=8$: none of these points works.

      If ~x>4~, then $MF=x-4$ and $MF'=x+4$: the sum is ~2x~, and ~2x=10~ is equivalent to ~x=5~.

      If ~x< -4~, then $MF=4-x$ and $MF'=-4-x$: the sum is ~-2x~, and ~-2x=10~ is equivalent to ~x=-5~.

      So the ellipse meets the x-axis at **$(5\,;0)$ and $(-5\,;0)$**.

   b. A point $M(0\,;y)$ is at the same distance from $F$ and $F'$: $MF=MF'=\sqrt{16+y^2}$. It lies on the ellipse if and only if this distance is ~5~, that is, ~16+y^2=25~, or ~y^2=9~.

      The ellipse meets the y-axis at **$(0\,;3)$ and $(0\,;-3)$**.

2.
   a. We expand:

      $$\begin{align*} MF^2 &= (x-4)^2+y^2=x^2-8x+16+y^2 \\ MF'^2 &= (x+4)^2+y^2=x^2+8x+16+y^2 \end{align*}$$

      Subtracting, we obtain $MF'^2-MF^2=8x-(-8x)=16x$.

   b. We factorise: $(MF'-MF)(MF'+MF)=16x$. Since $MF'+MF=10$, we have $MF'-MF=\dfrac{16x}{10}=\dfrac{8x}{5}$. So we know the sum and the difference of the two distances:

      $$\begin{align*} MF'+MF &= 10 \\ MF'-MF &= \dfrac{8x}{5} \end{align*}$$

      Adding, $2MF'=10+\dfrac{8x}{5}$; subtracting, $2MF=10-\dfrac{8x}{5}$. We divide by ~2~: $MF'=5+\dfrac{4x}{5}$ and $MF=5-\dfrac{4x}{5}$.

   c. On the one hand $MF^2=x^2-8x+16+y^2$, on the other hand $MF^2=\left(5-\dfrac{4x}{5}\right)^2$. So:

      $$\begin{align*} x^2-8x+16+y^2 &= 25-8x+\dfrac{16x^2}{25} \\ \dfrac{9x^2}{25}+y^2 &= 9 \\ \dfrac{x^2}{25}+\dfrac{y^2}{9} &= 1 \end{align*}$$

      The last line is obtained by dividing by ~9~.

   d. Since $\dfrac{y^2}{9}\geqslant0$, we have $\dfrac{x^2}{25}\leqslant1$, so ~x^2<=25~ and ~-5<=x<=5~. Moreover, $y^2=9-\dfrac{9x^2}{25}$. We substitute into $MF^2$:

      $$\begin{align*} MF^2 &= x^2-8x+16+9-\dfrac{9x^2}{25} \\ &= \dfrac{16x^2}{25}-8x+25 \\ &= \left(5-\dfrac{4x}{5}\right)^2 \end{align*}$$

      Since ~x<=5~, we have $5-\dfrac{4x}{5}\geqslant1$: this number is positive, so $MF=5-\dfrac{4x}{5}$.

      The calculation of $MF'^2$ is the same with ~8x~ instead of ~-8x~: $MF'^2=\left(5+\dfrac{4x}{5}\right)^2$. Since ~x>=-5~, we have $5+\dfrac{4x}{5}\geqslant1$, so $MF'=5+\dfrac{4x}{5}$.

      The sum is $MF+MF'=10$: $M$ lies on the ellipse. **So the ellipse is exactly the set of points $M(x\,;y)$ such that $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$.**

3.
   a. **Direct part.** Let $M(x\,;y)$ be a point on the ellipse. We have $MF^2=(x-c)^2+y^2$ and $MF'^2=(x+c)^2+y^2$, so $MF'^2-MF^2=4cx$. Dividing by $MF'+MF=2a$, we obtain $MF'-MF=\dfrac{2cx}{a}$. With $MF'+MF=2a$, we deduce **$MF=a-\dfrac{cx}{a}$** and $MF'=a+\dfrac{cx}{a}$.

      We write $MF^2$ in two ways, with $b^2=a^2-c^2$:

      $$\begin{align*} x^2-2cx+c^2+y^2 &= a^2-2cx+\dfrac{c^2x^2}{a^2} \\ \dfrac{a^2-c^2}{a^2}\,x^2+y^2 &= a^2-c^2 \\ \dfrac{b^2x^2}{a^2}+y^2 &= b^2 \end{align*}$$

      Since ~c<a~, we have ~b>0~: we divide by $b^2$ and obtain $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$.

      **Converse.** Let $M(x\,;y)$ be such that $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$. Then ~-a<=x<=a~ and $y^2=b^2-\dfrac{b^2x^2}{a^2}$. Since $c^2+b^2=a^2$:

      $$\begin{align*} MF^2 &= x^2-2cx+c^2+b^2-\dfrac{b^2x^2}{a^2} \\ &= \dfrac{(a^2-b^2)x^2}{a^2}-2cx+a^2 \\ &= \dfrac{c^2x^2}{a^2}-2cx+a^2 \\ &= \left(a-\dfrac{cx}{a}\right)^2 \end{align*}$$

      Since ~-a<=x<=a~, the number $\dfrac{cx}{a}$ lies between ~-c~ and ~c~, so $a-\dfrac{cx}{a}\geqslant a-c>0$. Hence $MF=a-\dfrac{cx}{a}$. In the same way $MF'=a+\dfrac{cx}{a}$, and the sum is ~2a~: $M$ lies on the ellipse.

   b. For ~y=0~, the equation gives $x^2=a^2$: the points are **$(a\,;0)$ and $(-a\,;0)$**. For ~x=0~, it gives $y^2=b^2$: the points are **$(0\,;b)$ and $(0\,;-b)$**.

      For every point on the ellipse, $\dfrac{x^2}{a^2}\leqslant1$ and $\dfrac{y^2}{b^2}\leqslant1$, so ~-a<=x<=a~ and ~-b<=y<=b~. So the ellipse has length **~2a~** and width **~2b~**.

   c. We want ~2a=4~ and ~2b=2.4~, so ~a=2~ and ~b=1.2~. Now $b^2=a^2-c^2$, so:

      $$\begin{align*} c^2 &= a^2-b^2 \\ &= 4-1.44=2.56 \end{align*}$$

      Since ~c>0~, ~c=1.6~. **The pegs must be $2c=3.2$ m apart, with ~4~ m of string between them.**

4.
   a. We replace ~x~ and ~y~ with the coordinates of $Q$ in the left-hand side of the equation of the ellipse:

      $$\begin{align*} \dfrac{x^2}{25}+\dfrac{1}{9}\left(\dfrac{3y}{5}\right)^2 &= \dfrac{x^2}{25}+\dfrac{1}{9}\times\dfrac{9y^2}{25} \\ &= \dfrac{x^2+y^2}{25} \end{align*}$$

      So $Q$ lies on the ellipse if and only if $\dfrac{x^2+y^2}{25}=1$, that is, ~x^2+y^2=25~: this means that $P$ lies on $\mathcal{C}$.

      Moreover, every point $(x\,;Y)$ on the ellipse is obtained in this way, from $P\left(x\,;\dfrac{5Y}{3}\right)$. **The ellipse is the flattened circle**: we keep the x-coordinates and multiply the y-coordinates by $\dfrac{3}{5}$.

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

   b. Each strip keeps its width, and its height is multiplied by $\dfrac{3}{5}$: so its area is multiplied by $\dfrac{3}{5}$. The same is true for the sum of all the strips:

      $$\pi\times5^2\times\dfrac{3}{5}=15\pi\approx47.1$$

      The area inside the ellipse is $15\pi$ m², that is, about **~47.1~ m²**.

5.
   a. On the ellipse, ~-a<=x<=a~. As ~x~ increases, $a-\dfrac{cx}{a}$ decreases, because $\dfrac{c}{a}>0$. For ~x=a~, $MF=a-c$; for ~x=-a~, $MF=a+c$. So **$MF$ varies between ~a-c~ and ~a+c~**, and these two values are reached at the points $(a\,;0)$ and $(-a\,;0)$.

   b. $$\begin{align*} a-c &\approx 17.8-17.2=0.6 \\ a+c &\approx 17.8+17.2=35 \end{align*}$$

      At its closest, the comet is about **~0.6~ au** from the Sun, closer than the Earth, and it moves as far away as about **~35~ au**.
