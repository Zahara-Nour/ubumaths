We turn each distance condition into an equation by squaring: the third coordinate only adds one more term.

1. Two lengths are equal if and only if their squares are equal. We first expand these squares:

   $$\begin{align*} MA^2 &= (x-1)^2+(y-2)^2+z^2 \\ &= x^2+y^2+z^2-2x-4y+5 \end{align*}$$

   $$\begin{align*} MB^2 &= (x-3)^2+y^2+(z-4)^2 \\ &= x^2+y^2+z^2-6x-8z+25 \end{align*}$$

   The terms ~x^2~, ~y^2~ and ~z^2~ cancel out:

   $$\begin{align*} &MA=MB \\ &\iff -2x-4y+5=-6x-8z+25 \\ &\iff 4x-4y+8z-20=0 \\ &\iff x-y+2z-5=0 \end{align*}$$

   The equation can also be written ~x-y+2z=5~: the required set is **a plane**, by tool 3.

   The midpoint of $[AB]$ is $I(2\,;1\,;2)$, and ~2-1+2*2-5=0~: it does lie in the plane.

   The vector $\overrightarrow{AB}$ has coordinates $(2\,;-2\,;4)$: this is twice $(1\,;-1\,;2)$, formed by the coefficients of the equation. The two vectors are **collinear**. In the plane, in the same way, the line with equation ~ax+by+c=0~ has normal vector $(a\,;b)$, and the perpendicular bisector of $[AB]$ has normal vector $\overrightarrow{AB}$. The perpendicular bisector plane is the plane perpendicular to $(AB)$ through the midpoint of $[AB]$.

2. The radius is $\Omega O=\sqrt{1^2+2^2+2^2}=\sqrt{9}=3$. A point $M(x\,;y\,;z)$ lies on $\mathcal{S}$ if and only if $\Omega M^2=9$, so an equation of $\mathcal{S}$ is:

   $$(x-1)^2+(y-2)^2+(z-2)^2=9$$

   We expand; the constants add up to ~1+4+4=9~:

   $$\begin{align*} &x^2+y^2+z^2-2x-4y-4z+9=9 \\ &\iff x^2+y^2+z^2-2x-4y-4z=0 \end{align*}$$

3. A point $M(x\,;y\,;k)$ of the plane lies on $\mathcal{S}$ if and only if:

   $$(x-1)^2+(y-2)^2=9-(k-2)^2$$

   Everything depends on the sign of the right-hand side. We have:

   $$\begin{align*} &9-(k-2)^2>0 \\ &\iff (k-2)^2<9 \\ &\iff -3<k-2<3 \\ &\iff -1<k<5 \end{align*}$$

   - If ~-1<k<5~, the cross-section is **a circle** with centre $(1\,;2\,;k)$ and radius $\sqrt{9-(k-2)^2}$.
   - If ~k=-1~ or ~k=5~, the equation becomes ~(x-1)^2+(y-2)^2=0~. A sum of two squares is zero if and only if both squares are zero: the cross-section is **a single point**, $(1\,;2\,;-1)$ or $(1\,;2\,;5)$.
   - If ~k< -1~ or ~k>5~, a sum of squares would be strictly negative, which is impossible: the cross-section is **empty**.

   For ~k=0~, we obtain ~(x-1)^2+(y-2)^2=5~: this is the circle with centre $(1\,;2\,;0)$ and radius $\sqrt{5}$. For ~k=5~, it is the point $(1\,;2\,;5)$. For ~k=6~, the right-hand side is ~-7~: the cross-section is empty.

4. The numbers $MO$ and $2MC$ are positive: they are equal if and only if their squares are equal. Let $M(x\,;y\,;z)$.

   $$\begin{align*} &MO=2MC \\ &\iff MO^2=4MC^2 \\ &\iff x^2+y^2+z^2=4\left(x^2+y^2+(z-3)^2\right) \\ &\iff 3x^2+3y^2+3z^2-24z+36=0 \\ &\iff x^2+y^2+z^2-8z+12=0 \end{align*}$$

   Now ~z^2-8z=(z-4)^2-16~. So the equation is equivalent to:

   $$x^2+y^2+(z-4)^2=4$$

   The required set is **the sphere with centre $(0\,;0\,;4)$ and radius ~2~**.
