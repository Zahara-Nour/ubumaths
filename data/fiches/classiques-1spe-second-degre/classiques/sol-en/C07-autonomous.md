The real number ~m~ is a **parameter**: we calculate as if it were a known number, then discuss the result depending on its value.

1. A point common to all the parabolas lies in particular on $P_0$ and $P_1$. The equation $f_0(x)=f_1(x)$ is ~x^2+2=x^2-2x+3~ and has only one solution, $x=\dfrac{1}{2}$. So there is at most one common point, with ~x~-coordinate $\dfrac{1}{2}$.

   Conversely, for every real number ~m~:

   $$f_m\left(\dfrac{1}{2}\right)=\dfrac{1}{4}-m+m+2=\dfrac{9}{4}$$

   This value does not depend on ~m~. **All the parabolas pass through** $A\left(\dfrac{1}{2}\,;\dfrac{9}{4}\right)$, **and it is their only common point.**

2. The discriminant is:

   $$\begin{align*} \Delta_m &= (-2m)^2-4(m+2) \\ &= 4(m^2-m-2) \\ &= 4(m+1)(m-2) \end{align*}$$

   It is a quadratic in ~m~, with roots ~-1~ and ~2~ and a positive leading coefficient.

   - If ~-1<m<2~, $\Delta_m<0$: $f_m$ has **no real root**.
   - If ~m=-1~ or ~m=2~, $\Delta_m=0$: $f_m$ has **only one root**, equal to ~m~.
   - If ~m< -1~ or ~m>2~, $\Delta_m>0$: $f_m$ has **two distinct roots**.

3. When they exist, the roots have sum ~2m~ and product ~m+2~.
   a. They have opposite signs if and only if their product is strictly negative, that is ~m< -2~. In this case ~m< -1~, so there are indeed two roots. **The condition is ~m< -2~.**
   b. Two distinct roots exist if and only if ~m< -1~ or ~m>2~. They are strictly positive if and only if their sum and their product are: ~2m>0~ and ~m+2>0~, that is ~m>0~. **The condition is ~m>2~.**

4. The ~x~-coordinate of the vertex of $P_m$ is $-\dfrac{-2m}{2}=m$ and its ~y~-coordinate is $f_m(m)=-m^2+m+2$. So the vertices are the points with coordinates $(m\,;-m^2+m+2)$. As ~m~ takes all real values, we obtain all the points of the parabola $\mathcal{Q}$: **the set of all the vertices is the parabola with equation ~y=-x^2+x+2~.**

   This parabola opens downwards. Its highest point is its vertex, with ~x~-coordinate $\dfrac{1}{2}$ and ~y~-coordinate $-\dfrac{1}{4}+\dfrac{1}{2}+2=\dfrac{9}{4}$. **The highest vertex is that of $P_m$ for** $m=\dfrac{1}{2}$: it is the point ~A~, common to all the parabolas.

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
