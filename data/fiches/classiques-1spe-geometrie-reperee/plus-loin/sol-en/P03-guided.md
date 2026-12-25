Whatever the circle, the power contains ~x^2+y^2~. When we set two powers equal, the squares cancel out: what remains is the equation of a line.

1.
   a. The numbers $\Omega M$ and ~R~ are positive: comparing $\Omega M^2$ and $R^2$ amounts to comparing $\Omega M$ and ~R~.

      - $M$ is outside $\mathcal{C}$ if and only if $\Omega M>R$, that is, $p(M)>0$.
      - $M$ is on $\mathcal{C}$ if and only if $\Omega M=R$, that is, $p(M)=0$.
      - $M$ is inside $\mathcal{C}$ if and only if $\Omega M<R$, that is, $p(M)<0$.

   b. With $\Omega M^2=(x-a)^2+(y-b)^2$:

      $$\begin{align*} p(M) &= (x-a)^2+(y-b)^2-R^2 \\ &= x^2+y^2-2ax-2by+a^2+b^2-R^2 \end{align*}$$

      The circle is the set of points such that $p(M)=0$. So, **when its expanded equation is written in the form $x^2+y^2+\ldots=0$, $p(M)$ is the left-hand side of this equation**.

      For the circle with equation ~x^2+y^2-6x+5=0~, the power of the point $(1\,;4)$ is ~1+16-6+5~, that is, **~16~**.

   c. The tangent at $T$ is perpendicular to the radius $[\Omega T]$: triangle $\Omega TM$ is right-angled at $T$. By Pythagoras' theorem, $\Omega M^2=\Omega T^2+MT^2$. Since $\Omega T=R$, we obtain $MT^2=\Omega M^2-R^2$, that is, **$MT^2=p(M)$**.

2.
   a. The square of the radius is ~5~:

      $$\begin{align*} &(x-5)^2+(y-5)^2=5 \\ &\iff x^2-10x+25+y^2-10y+25=5 \\ &\iff x^2+y^2-10x-10y+45=0 \end{align*}$$

   b. By question 1) b), each power is the left-hand side of the expanded equation:

      $$\begin{align*} &p_1(M)=p_2(M) \\ &\iff x^2+y^2-25=x^2+y^2-10x-10y+45 \\ &\iff 10x+10y=70 \\ &\iff x+y=7 \end{align*}$$

   c. A point common to both circles satisfies $p_1(M)=0$ and $p_2(M)=0$. Its two powers are equal, so it lies on the line with equation ~x+y=7~.

      Conversely, a point on this line has the same power with respect to both circles: if it lies on $\mathcal{C}_1$, it also lies on $\mathcal{C}_2$. So it remains to find the points of the line lying on $\mathcal{C}_1$. We replace ~y~ with ~7-x~:

      $$\begin{align*} &x^2+(7-x)^2=25 \\ &\iff 2x^2-14x+24=0 \\ &\iff x^2-7x+12=0 \\ &\iff (x-3)(x-4)=0 \end{align*}$$

      For ~x=3~, ~y=4~; for ~x=4~, ~y=3~. The common points are **$(3\,;4)$ and $(4\,;3)$**. The radical axis is **the line through the two common points**.

   d. The line with equation ~x+y-7=0~ has normal vector $(1\,;1)$. The centres are $O$ and $(5\,;5)$: the line through the centres has direction vector $(5\,;5)$, collinear with $(1\,;1)$. **So the radical axis is perpendicular to the line through the centres.**

3.
   a. $\mathcal{C}_3$ has equation ~x^2+y^2-4=0~. $\mathcal{C}_4$ has equation ~(x-8)^2+y^2=16~, that is, ~x^2+y^2-16x+48=0~. So:

      $$\begin{align*} &p_3(M)=p_4(M) \\ &\iff x^2+y^2-4=x^2+y^2-16x+48 \\ &\iff 16x=52 \\ &\iff x=\dfrac{13}{4} \end{align*}$$

      The radical axis is **the line with equation $x=\dfrac{13}{4}$**.

   b. We replace ~x~ with $\dfrac{13}{4}$:

      $$\begin{align*} p_3(M) &= \left(\dfrac{13}{4}\right)^2+y^2-4 \\ &= \dfrac{169}{16}-\dfrac{64}{16}+y^2 \\ &= \dfrac{105}{16}+y^2 \end{align*}$$

      Since ~y^2>=0~, $p_3(M)>0$: $M$ is outside $\mathcal{C}_3$. Now $p_4(M)=p_3(M)$, so $p_4(M)>0$ and $M$ is also outside $\mathcal{C}_4$. In particular, the two circles have no common points, because such a point would lie on the axis.

   c. By question 1) c), $MT^2=p_3(M)$ and $MU^2=p_4(M)$. These two numbers are equal, so **$MT=MU$**: from a point on the axis, the tangents to the two circles have the same length.

4.
   a. By question 1) b):

      $$\begin{align*} p(M) &= x^2+y^2-2ax-2by+a^2+b^2-R^2 \\ p'(M) &= x^2+y^2-2cx-2dy+c^2+d^2-R'^2 \end{align*}$$

      Subtracting, ~x^2+y^2~ disappears. What remains is $(2c-2a)x+(2d-2b)y+k$, that is, the required expression, with:

      $$k=a^2+b^2-R^2-c^2-d^2+R'^2$$

   b. The equality $p(M)=p'(M)$ is equivalent to $2(c-a)x+2(d-b)y+k=0$. The centres are distinct, so ~c-a~ and ~d-b~ are not both zero: this is the equation of a line.

      This line has normal vector $(2(c-a)\,;2(d-b))$, which is equal to $2\,\overrightarrow{\Omega\Omega'}$. **So it is a line perpendicular to $(\Omega\Omega')$.**

   c. If the centres coincide, then $p(M)-p'(M)=-R^2+R'^2$ for every point $M$. The radii are positive and different, so this number is not zero: **no point** has the same power with respect to both circles, and there is no radical axis.

5.
   a. $\mathcal{C}_5$ has equation ~(x-2)^2+(y-6)^2=1~, that is, ~x^2+y^2-4x-12y+39=0~. So:

      $$\begin{align*} &p_3(M)=p_5(M) \\ &\iff x^2+y^2-4=x^2+y^2-4x-12y+39 \\ &\iff 4x+12y-43=0 \end{align*}$$

   b. The radical axis of $\mathcal{C}_3$ and $\mathcal{C}_4$ has equation $x=\dfrac{13}{4}$. We substitute into ~4x+12y-43=0~: we obtain ~13+12y-43=0~, so ~12y=30~ and $y=\dfrac{5}{2}$. Hence **$I\left(\dfrac{13}{4}\,;\dfrac{5}{2}\right)$**.

   c. The point $I$ lies on the first two axes, so $p_3(I)=p_4(I)$ and $p_3(I)=p_5(I)$. We deduce that $p_4(I)=p_5(I)$: **$I$ lies on the radical axis of $\mathcal{C}_4$ and $\mathcal{C}_5$**. The three radical axes pass through $I$.

   d. We work out:

      $$\begin{align*} p_3(I) &= \left(\dfrac{13}{4}\right)^2+\left(\dfrac{5}{2}\right)^2-4 \\ &= \dfrac{169}{16}+\dfrac{100}{16}-\dfrac{64}{16} \\ &= \dfrac{205}{16} \end{align*}$$

      The three powers of $I$ are equal to $\dfrac{205}{16}$, which is strictly positive: $I$ is outside the three circles. If $T$ is the point of contact of one of the six tangents, then, by question 1) c), $IT^2=\dfrac{205}{16}$. So the distance $IT$ is the same for the six points of contact:

      $$\sqrt{\dfrac{205}{16}}=\dfrac{\sqrt{205}}{4}\approx3.58$$

      **The six points of contact lie on the circle with centre $I$ and radius $\dfrac{\sqrt{205}}{4}$**, dotted in the figure. The three radical axes are dashed.

      ```figure
      fenetre: -3 ; 13 ; -5 ; 8
      taille: grande
      axes: oui
      graduations: non
      description: The three circles, their three dashed radical axes meeting at I, and the dotted circle with centre I passing through the six points of contact of the tangents from I.
      ---
      O3 = point(0, 0, couleur="bleu", etiquette="aucune")
      O4 = point(8, 0, couleur="orange", etiquette="aucune")
      O5 = point(2, 6, couleur="vert", etiquette="aucune")
      c3 = cercle(O3, rayon=2, couleur="bleu")
      c4 = cercle(O4, rayon=4, couleur="orange")
      c5 = cercle(O5, rayon=1, couleur="vert")
      I = point(3.25, 2.5, etiquette="aucune")
      A1 = point(3.25, 0, visible=faux)
      droite(I, A1, couleur="noir", trait="tirets")
      A2 = point(-0.5, 3.75, visible=faux)
      droite(I, A2, couleur="noir", trait="tirets")
      A3 = point(0.75, 0, visible=faux)
      droite(I, A3, couleur="noir", trait="tirets")
      g = cercle(I, rayon=sqrt(205)/4, couleur="noir", trait="pointilles")
      T1 = intersection(g, c3, 1)
      T2 = intersection(g, c3, 2)
      T3 = intersection(g, c4, 1)
      T4 = intersection(g, c4, 2)
      T5 = intersection(g, c5, 1)
      T6 = intersection(g, c5, 2)
      style(T1, etiquette="aucune", couleur="bleu")
      style(T2, etiquette="aucune", couleur="bleu")
      style(T3, etiquette="aucune", couleur="orange")
      style(T4, etiquette="aucune", couleur="orange")
      style(T5, etiquette="aucune", couleur="vert")
      style(T6, etiquette="aucune", couleur="vert")
      texte(-1.9, 1.9, "C₃", couleur="bleu")
      texte(11.6, 3.5, "C₄", couleur="orange")
      texte(4.1, 7, "C₅", couleur="vert")
      texte(4.5, 2.9, "I", couleur="noir")
      ```
