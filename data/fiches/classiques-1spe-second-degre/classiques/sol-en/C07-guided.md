The real number ~m~ is a **parameter**: we calculate as if it were a known number, then discuss the result depending on its value.

1.
   a. The four parabolas seem to pass through the same point, whose ~x~-coordinate is close to ~0.5~. We conjecture that all the parabolas $P_m$ pass through this point.
   b. We have $f_0(x)=x^2+2$ and $f_1(x)=x^2-2x+3$. The equation $f_0(x)=f_1(x)$ is equivalent to ~2=-2x+3~, so to $x=\dfrac{1}{2}$. The ~y~-coordinate is $f_0\left(\dfrac{1}{2}\right)=\dfrac{1}{4}+2=\dfrac{9}{4}$. **The common point of $P_0$ and $P_1$ is** $A\left(\dfrac{1}{2}\,;\dfrac{9}{4}\right)$.
   c. For every real number ~m~:

      $$\begin{align*} f_m\left(\dfrac{1}{2}\right) &= \dfrac{1}{4}-2m\times\dfrac{1}{2}+m+2 \\ &= \dfrac{1}{4}-m+m+2 \\ &= \dfrac{9}{4} \end{align*}$$

      The result does not depend on ~m~: all the parabolas pass through ~A~. A point common to all the parabolas lies in particular on $P_0$ and on $P_1$; but these two have only the point ~A~ in common. **So there is no other point common to all of them.**

2.
   a. The coefficients are ~1~, ~-2m~ and ~m+2~:

      $$\begin{align*} \Delta_m &= (-2m)^2-4(m+2) \\ &= 4m^2-4m-8 \\ &= 4(m^2-m-2) \end{align*}$$

      Now ~(m+1)(m-2)=m^2-2m+m-2=m^2-m-2~. So $\Delta_m=4(m+1)(m-2)$.

   b. $\Delta_m$ is a quadratic in ~m~, with roots ~-1~ and ~2~ and a positive leading coefficient. It is strictly negative between its roots and strictly positive outside them.

      - If ~-1<m<2~, $f_m$ has **no real root**.
      - If ~m=-1~ or ~m=2~, $f_m$ has **only one root**, $\dfrac{2m}{2}=m$: it is ~-1~ if ~m=-1~, and ~2~ if ~m=2~.
      - If ~m< -1~ or ~m>2~, $f_m$ has **two distinct roots**.

3. From question 2), we have ~m< -1~ or ~m>2~.
   a. The sum of the roots is $-\dfrac{-2m}{1}=2m$ and their product is $\dfrac{m+2}{1}=m+2$.
   b. Two numbers have opposite signs if and only if their product is strictly negative: ~m+2<0~, that is ~m< -2~. Then we do have ~m< -1~, so there are two distinct roots. **The roots have opposite signs if and only if ~m< -2~.**
   c. Two numbers are strictly positive if and only if their product and their sum are strictly positive. So we need ~m+2>0~ and ~2m>0~, that is ~m>0~. Since we also have ~m< -1~ or ~m>2~, **both roots are strictly positive if and only if ~m>2~.**

4.
   a. The ~x~-coordinate of the vertex is $-\dfrac{-2m}{2}=m$. Its ~y~-coordinate is:

      $$f_m(m)=m^2-2m^2+m+2=-m^2+m+2$$

      So $S_m(m\,;-m^2+m+2)$.

   b. The ~x~-coordinate of $S_m$ is ~x=m~ and its ~y~-coordinate is ~y=-m^2+m+2=-x^2+x+2~. All the vertices lie on the parabola $\mathcal{Q}$ **with equation ~y=-x^2+x+2~**.

   c. Yes. A point of $\mathcal{Q}$ with ~x~-coordinate ~a~ has ~y~-coordinate ~-a^2+a+2~: it is the vertex of $P_a$, the parabola obtained for ~m=a~.

   d. The parabola $\mathcal{Q}$ opens downwards: its highest point is its vertex, with ~x~-coordinate $-\dfrac{1}{2\times(-1)}=\dfrac{1}{2}$ and ~y~-coordinate $-\dfrac{1}{4}+\dfrac{1}{2}+2=\dfrac{9}{4}$. **The vertex $S_m$ is the highest for** $m=\dfrac{1}{2}$. It is then the point ~A~, common to all the parabolas.

      ```courbe
      x: -5 ; 7
      y: -5 ; 9
      grille: 1
      f(x) = x^2+4*x   gris
      g(x) = x^2+2   gris
      h(x) = x^2-2*x+3   gris
      k(x) = x^2-6*x+5   gris
      q(x) = -x^2+x+2   rouge   nom=\mathcal{Q}
      points: A(0.5 ; 2.25)
      taille: moyenne
      description: The four parabolas of the question, in grey, and the parabola Q, in red, opening downwards: it passes through their vertices and its own vertex is the common point A.
      ```
