We turn each distance condition into an equation by squaring: the third coordinate only adds one more term.

1.
   a. The points $A$ and $K$ differ only in their first coordinate: $AK=|x_B-x_A|$, so $AK^2=(x_B-x_A)^2$. In the same way, $K$ and $H$ differ only in their second coordinate: $KH^2=(y_B-y_A)^2$.

      The edges $[AK]$ and $[KH]$ of the cuboid are perpendicular, so triangle $AKH$ is right-angled at $K$. By Pythagoras' theorem:

      $$AH^2=(x_B-x_A)^2+(y_B-y_A)^2$$

   b. The edge $[HB]$ is perpendicular to the bottom face, so it is perpendicular to every line in this face, in particular to $(AH)$. Triangle $AHB$ is **right-angled at $H$**, with hypotenuse $[AB]$. Moreover, $HB^2=(z_B-z_A)^2$. We use Pythagoras' theorem a second time:

      $$\begin{align*} AB^2 &= AH^2+HB^2 \\ &= (x_B-x_A)^2+(y_B-y_A)^2+(z_B-z_A)^2 \end{align*}$$

      A distance is positive: taking the square root, we obtain the formula. If two coordinates are equal, the cuboid is flattened, but the formula remains true: the corresponding term is ~0~.

   c. $$\begin{align*} &\sqrt{(3-1)^2+(3-0)^2+(8-2)^2} \\ &= \sqrt{4+9+36} \\ &= \sqrt{49}=7 \end{align*}$$

      The distance between the two points is **~7~**.

2.
   a. $$\begin{align*} MA^2 &= (x-1)^2+(y-2)^2+z^2 \\ &= x^2+y^2+z^2-2x-4y+5 \end{align*}$$

      $$\begin{align*} MB^2 &= (x-3)^2+y^2+(z-4)^2 \\ &= x^2+y^2+z^2-6x-8z+25 \end{align*}$$

   b. Two lengths are equal if and only if their squares are equal. The terms ~x^2~, ~y^2~ and ~z^2~ cancel out:

      $$\begin{align*} &MA=MB \\ &\iff MA^2=MB^2 \\ &\iff -2x-4y+5=-6x-8z+25 \\ &\iff 4x-4y+8z-20=0 \\ &\iff x-y+2z-5=0 \end{align*}$$

      This equation can also be written ~x-y+2z=5~: by tool 3, the required set is **a plane**.

   c. $I\left(\dfrac{1+3}{2}\,;\dfrac{2+0}{2}\,;\dfrac{0+4}{2}\right)$, that is, **$I(2\,;1\,;2)$**. We work out ~2-1+2*2-5=0~: $I$ **lies** in the plane, as expected since $IA=IB$.

      For $O$, we find ~0-0+2*0-5=-5~, which is not zero: $O$ **does not lie** in the plane. Indeed $OA=\sqrt{5}$ and $OB=\sqrt{25}=5$.

   d. $\overrightarrow{AB}$ has coordinates $(3-1\,;0-2\,;4-0)$, that is, **$(2\,;-2\,;4)$**. This is twice $(1\,;-1\,;2)$, formed by the coefficients of the equation: the two vectors are collinear.

      In the plane, the line with equation ~ax+by+c=0~ has normal vector $(a\,;b)$, and the perpendicular bisector of $[AB]$ has normal vector $\overrightarrow{AB}$. The same is true in space: the perpendicular bisector plane of $[AB]$ is the plane **perpendicular to $(AB)$ through the midpoint of $[AB]$**.

3.
   a. The radius is the distance from $\Omega$ to $O$:

      $$\Omega O=\sqrt{1^2+2^2+2^2}=\sqrt{9}=3$$

      A point $M(x\,;y\,;z)$ lies on $\mathcal{S}$ if and only if $\Omega M^2=9$. So an equation of $\mathcal{S}$ is:

      $$(x-1)^2+(y-2)^2+(z-2)^2=9$$

   b. We expand the three squares; the constants add up to ~1+4+4=9~:

      $$\begin{align*} &x^2+y^2+z^2-2x-4y-4z+9=9 \\ &\iff x^2+y^2+z^2-2x-4y-4z=0 \end{align*}$$

      We can check that the coordinates of $O$ satisfy it.

   c. Completing the three squares gives:

      $$\begin{align*} x^2-2x &= (x-1)^2-1 \\ y^2-4y &= (y-2)^2-4 \\ z^2-4z &= (z-2)^2-4 \end{align*}$$

      So the expanded equation is equivalent to ~(x-1)^2+(y-2)^2+(z-2)^2=1+4+4~. The right-hand side is ~9=3^2~: we recover the sphere **with centre $(1\,;2\,;2)$ and radius ~3~**.

4.
   a. We replace ~z~ with ~k~ in the equation of $\mathcal{S}$:

      $$\begin{align*} &(x-1)^2+(y-2)^2+(k-2)^2=9 \\ &\iff (x-1)^2+(y-2)^2=9-(k-2)^2 \end{align*}$$

   b. We replace ~k~ with its value.

      - For ~k=0~, the equation becomes ~(x-1)^2+(y-2)^2=5~: the cross-section is **the circle** with centre $(1\,;2\,;0)$ and radius $\sqrt{5}$, in the plane ~z=0~.
      - For ~k=5~, it becomes ~(x-1)^2+(y-2)^2=0~. A sum of two squares is zero if and only if both squares are zero: ~x=1~ and ~y=2~. The cross-section is **a single point**, $(1\,;2\,;5)$.
      - For ~k=6~, it becomes ~(x-1)^2+(y-2)^2=-7~. A sum of squares is never negative: the cross-section is **empty**.

   c. Everything depends on the sign of ~9-(k-2)^2~. We have:

      $$\begin{align*} &9-(k-2)^2>0 \\ &\iff (k-2)^2<9 \\ &\iff -3<k-2<3 \\ &\iff -1<k<5 \end{align*}$$

      - If ~-1<k<5~, the cross-section is **a circle** with centre $(1\,;2\,;k)$ and radius $\sqrt{9-(k-2)^2}$. The largest one is obtained for ~k=2~: the plane then passes through $\Omega$ and the radius is ~3~.
      - If ~k=-1~ or ~k=5~, the cross-section is **a single point**, $(1\,;2\,;-1)$ or $(1\,;2\,;5)$.
      - If ~k< -1~ or ~k>5~, the cross-section is **empty**.

5.
   a. The numbers $MO$ and $2MC$ are positive: they are equal if and only if their squares are equal, that is, $MO^2=4MC^2$. Now $MO^2=x^2+y^2+z^2$ and $MC^2=x^2+y^2+(z-3)^2$. So:

      $$\begin{align*} &MO=2MC \\ &\iff x^2+y^2+z^2=4\left(x^2+y^2+z^2-6z+9\right) \\ &\iff 3x^2+3y^2+3z^2-24z+36=0 \\ &\iff x^2+y^2+z^2-8z+12=0 \end{align*}$$

   b. We have ~z^2-8z=(z-4)^2-16~. So the equation is equivalent to:

      $$x^2+y^2+(z-4)^2=4$$

      The required set is **the sphere with centre $(0\,;0\,;4)$ and radius ~2~**. For example, the point $(0\,;0\,;2)$ works: its distance from $O$ is ~2~ and its distance from $C$ is ~1~.
