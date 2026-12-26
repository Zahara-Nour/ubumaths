Three points are enough to determine a circle. We then check that the other six points are on it too, first with numbers, then with letters.

1. The midpoints are $A'(2\,;0)$, $B'(3\,;3)$ and $C'(-1\,;3)$. We replace ~x~ and ~y~ with their coordinates in the equation:

   $$\begin{align*} 4+2m+p &= 0 \\ 18+3m+3n+p &= 0 \\ 10-m+3n+p &= 0 \end{align*}$$

   We subtract the third equation from the second: ~8+4m=0~, so ~m=-2~. The first gives ~p=0~, then the second gives ~n=-4~. The circle $\mathcal{E}$ has equation **~x^2+y^2-2x-4y=0~**, that is, ~(x-1)^2+(y-2)^2=5~. Its **centre is $N(1\,;2)$ and its radius $\sqrt{5}$**.

2. The line ~(AC)~ has equation ~x+y-6=0~. The normal vector $\begin{pmatrix}1\\1\end{pmatrix}$ is a direction vector of the altitude from ~B~: its equation is ~y=x+2~. At the point ~K~, ~2x-4=0~, so **$K(2\,;4)$**.

   The line ~(AB)~ has equation ~y=3x+6~, that is, ~3x-y+6=0~. The vector $\begin{pmatrix}3\\-1\end{pmatrix}$ is a direction vector of the altitude from ~C~: its equation is ~x+3y-6=0~. At the point ~L~, ~x+3(3x+6)-6=0~, that is, ~10x+12=0~. So **$L\left(-\dfrac{6}{5}\,;\dfrac{12}{5}\right)$**.

   The altitude from ~A~ is the ~y~-axis. It meets the altitude with equation ~y=x+2~ at **$H(0\,;2)$**. We do have ~0+6-6=0~: ~H~ is also on the third altitude.

   We deduce the midpoints $U(0\,;4)$, $V(-1\,;1)$ and $W(3\,;1)$. The points $A'$, $B'$ and $C'$ are on $\mathcal{E}$ by construction. We calculate ~x^2+y^2-2x-4y~ for the other six:

   $$\begin{align*} O &: 0 \\ K &: 4+16-4-16=0 \\ L &: \dfrac{36}{25}+\dfrac{144}{25}+\dfrac{12}{5}-\dfrac{48}{5}=0 \\ U &: 0+16-0-16=0 \\ V &: 1+1+2-4=0 \\ W &: 9+1-6-4=0 \end{align*}$$

   **The nine points are on $\mathcal{E}$.** On the figure, the midpoints of the sides are in blue, the feet of the altitudes in orange, the midpoints of $[HA]$, $[HB]$ and $[HC]$ in red.

   ```figure
   fenetre: -3 ; 7 ; -1 ; 7
   axes: oui
   graduations: non
   taille: grande
   description: The triangle ABC, its altitudes and the circle with centre N which passes through the three midpoints of the sides, the three feet of the altitudes O, K, L and the midpoints U, V, W.
   ---
   A = point(0, 6, etiquette="haut-droite")
   B = point(-2, 0, etiquette="bas")
   C = point(6, 0, etiquette="bas")
   polygone(A, B, C, couleur="gris", epaisseur=2)
   O = point(0, 0, etiquette="bas-gauche", couleur="orange")
   K = point(2, 4, etiquette="haut-droite", couleur="orange")
   L = point(-1.2, 2.4, etiquette="gauche", couleur="orange")
   segment(A, O, couleur="gris", trait="tirets")
   segment(B, K, couleur="gris", trait="tirets")
   segment(C, L, couleur="gris", trait="tirets")
   N = point(1, 2, etiquette="droite")
   cercle(N, passant=O, couleur="noir", epaisseur=2)
   H = point(0, 2, etiquette="aucune")
   texte(0.32, 1.45, "H")
   A' = point(2, 0, etiquette="bas", couleur="bleu")
   B' = point(3, 3, etiquette="haut-droite", couleur="bleu")
   C' = point(-1, 3, etiquette="haut-gauche", couleur="bleu")
   U = point(0, 4, etiquette="haut-gauche", couleur="rouge")
   V = point(-1, 1, etiquette="gauche", couleur="rouge")
   W = point(3, 1, etiquette="aucune", couleur="rouge")
   texte(3.3, 0.5, "W")
   ```

3. We calculate the squares of the distances from ~J~ to the vertices:

   $$\begin{align*} JA^2 &= (0-2)^2+(6-2)^2=20 \\ JB^2 &= (-2-2)^2+(0-2)^2=20 \\ JC^2 &= (6-2)^2+(0-2)^2=20 \end{align*}$$

   So ~JA=JB=JC~: **~J~ is the centre of the circumscribed circle**. Its radius is $\sqrt{20}=2\sqrt{5}$, **twice that of $\mathcal{E}$**. The midpoint of $[HJ]$ has coordinates $\left(\dfrac{0+2}{2}\,;\dfrac{2+2}{2}\right)$, that is, $(1\,;2)$: **it is ~N~**.

4.
   a. The point $\left(0\,;-\dfrac{bc}{a}\right)$ is on the ~y~-axis, which is the altitude from ~A~. Calling it ~H~, we have $\overrightarrow{BH}\begin{pmatrix}-b\\-\frac{bc}{a}\end{pmatrix}$ and $\overrightarrow{AC}\begin{pmatrix}c\\-a\end{pmatrix}$, so:

      $$\overrightarrow{BH}\cdot\overrightarrow{AC}=-bc+\dfrac{bc}{a}\times a=0$$

      Since $b\neq0$, ~H~ is different from ~B~: ~(BH)~ is the altitude from ~B~. Swapping ~b~ and ~c~, we show in the same way that ~(CH)~ is the altitude from ~C~. **The point ~H~ is on the three altitudes: it is the orthocentre.**

   b. We replace ~x~ and ~y~ with the coordinates of each point in the left-hand side of the equation. For ~O~, we find ~0~. For $A'\left(\dfrac{b+c}{2}\,;0\right)$:

      $$\left(\dfrac{b+c}{2}\right)^2-\dfrac{b+c}{2}\times\dfrac{b+c}{2}=0$$

      For $B'\left(\dfrac{c}{2}\,;\dfrac{a}{2}\right)$:

      $$\begin{align*} &\dfrac{c^2}{4}+\dfrac{a^2}{4}-\dfrac{(b+c)c}{4}-\dfrac{a^2-bc}{4} \\ &= \dfrac{c^2+a^2-bc-c^2-a^2+bc}{4} \\ &= 0 \end{align*}$$

      For $U\left(0\,;\dfrac{a^2-bc}{2a}\right)$:

      $$\left(\dfrac{a^2-bc}{2a}\right)^2-\dfrac{a^2-bc}{2a}\times\dfrac{a^2-bc}{2a}=0$$

      For $V\left(\dfrac{b}{2}\,;-\dfrac{bc}{2a}\right)$:

      $$\begin{align*} &\dfrac{b^2}{4}+\dfrac{b^2c^2}{4a^2}-\dfrac{(b+c)b}{4}+\dfrac{(a^2-bc)bc}{4a^2} \\ &= \dfrac{b^2-b^2-bc}{4}+\dfrac{b^2c^2+a^2bc-b^2c^2}{4a^2} \\ &= -\dfrac{bc}{4}+\dfrac{bc}{4}=0 \end{align*}$$

      The equation does not change when we swap ~b~ and ~c~: the calculations for $C'\left(\dfrac{b}{2}\,;\dfrac{a}{2}\right)$ and $W\left(\dfrac{c}{2}\,;-\dfrac{bc}{2a}\right)$ are the same as for $B'$ and ~V~.

      Now let ~N~ be the point with coordinates $x_N=\dfrac{b+c}{4}$ and $y_N=\dfrac{a^2-bc}{4a}$. The equation is equivalent to:

      $$(x-x_N)^2+(y-y_N)^2=x_N^2+y_N^2$$

      It means that ~NM^2=NO^2~. Now ~NO~ is not zero: otherwise $\mathcal{E}$ would contain only one point, whereas $B'$ and $C'$ are different, because $b\neq c$. **So $\mathcal{E}$ is the circle with centre ~N~ which passes through ~O~, and it contains the other six points.**

   c. The midpoint of $[B'V]$ has coordinates:

      $$\begin{align*} \dfrac{1}{2}\left(\dfrac{c}{2}+\dfrac{b}{2}\right) &= \dfrac{b+c}{4} \\ \dfrac{1}{2}\left(\dfrac{a}{2}-\dfrac{bc}{2a}\right) &= \dfrac{a^2-bc}{4a} \end{align*}$$

      It is the centre ~N~, and $B'$ and ~V~ are on $\mathcal{E}$: **$[B'V]$ is a diameter of $\mathcal{E}$**. Swapping ~b~ and ~c~, we see that **$[C'W]$ is one too**.

      The points ~K~ and $B'$ are on ~(AC)~, the points ~K~ and ~V~ are on the altitude ~(BH)~. These two lines are perpendicular, so $\overrightarrow{KB'}\cdot\overrightarrow{KV}=0$ (one of the vectors may be zero). So ~K~ is on the circle with diameter $[B'V]$: **~K~ belongs to $\mathcal{E}$**.

      Similarly, ~L~ and $C'$ are on ~(AB)~, ~L~ and ~W~ are on the altitude ~(CH)~, so $\overrightarrow{LC'}\cdot\overrightarrow{LW}=0$ and **~L~ belongs to $\mathcal{E}$**.
