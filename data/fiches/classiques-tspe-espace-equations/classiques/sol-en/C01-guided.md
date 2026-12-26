We follow the line that passes through the point and is orthogonal to the plane: it meets the plane at the orthogonal projection.

1.
   a. The vector $\vec{n}\begin{pmatrix}2\\-1\\2\end{pmatrix}$ is normal to ~P~: it is a direction vector of the line. The line has parametric equations:

      $$\begin{cases} x=4+2t \\ y=-1-t \\ z=6+2t \end{cases}\ (t\in\mathbb{R})$$

      The point with parameter ~t~ is in ~P~ if and only if:

      $$\begin{align*} 2(4+2t)-(-1-t)+2(6+2t)-3 &= 0 \\ 18+9t &= 0 \\ t &= -2 \end{align*}$$

      So **$H(0\,;1\,;2)$**. Then $\overrightarrow{AH}\begin{pmatrix}-4\\2\\-4\end{pmatrix}$ and $AH=\sqrt{16+4+16}$: **~AH=6~**.
   b. The line $(AH)$ is orthogonal to ~P~, so $\overrightarrow{AH}\cdot\overrightarrow{HM}=0$ for every point ~M~ of ~P~. Hence:

      $$\begin{align*} AM^2 &= \|\overrightarrow{AH}+\overrightarrow{HM}\|^2 \\ &= AH^2+2\,\overrightarrow{AH}\cdot\overrightarrow{HM}+HM^2 \\ &= AH^2+HM^2 \end{align*}$$

      Since $HM^2\geqslant0$, we have $AM\geqslant AH$, with equality only if ~M=H~. **The length ~AH~ is the shortest distance from ~A~ to the points of ~P~**, hence its name.

2.
   a. The line $(EG)$ is orthogonal to ~R~, so $\overrightarrow{EG}$ is collinear with $\vec{n}$: there is a real number ~t~ such that $\overrightarrow{EG}=t\,\vec{n}$. (If ~E~ is in ~R~, then ~G=E~ and ~t=0~.) The point ~G~ has coordinates $(x_0+ta\,;y_0+tb\,;z_0+tc)$. It is in ~R~, so:

      $$\begin{align*} a(x_0+ta)+b(y_0+tb)& \\ +\,c(z_0+tc)+d &= 0 \end{align*}$$

      Collecting the terms in ~t~:

      $$\begin{align*} t(a^2+b^2+c^2) &= -(ax_0+by_0+cz_0+d) \end{align*}$$

      Since $\vec{n}$ is not zero, $a^2+b^2+c^2$ is not zero. Dividing by it, **we obtain the expression for ~t~**.
   b. We have $EG=|t|\times\|\vec{n}\|$ and $\|\vec{n}\|=\sqrt{a^2+b^2+c^2}$. So:

      $$\begin{align*} EG &= \dfrac{|ax_0+by_0+cz_0+d|}{a^2+b^2+c^2}\times\sqrt{a^2+b^2+c^2} \\ &= \dfrac{|ax_0+by_0+cz_0+d|}{\sqrt{a^2+b^2+c^2}} \end{align*}$$

      **This is the required formula.** For ~A~ and ~P~:

      $$\begin{align*} AH &= \dfrac{|2\times4-(-1)+2\times6-3|}{\sqrt{2^2+(-1)^2+2^2}} \\ &= \dfrac{18}{3} \\ &= 6 \end{align*}$$

      **We find ~AH=6~ again.**

3.
   a. **$k(A)=18$**, and $k(B)=2-3-2-3$, so **$k(B)=-6$**. The distance from ~B~ to ~P~ is $\dfrac{|k(B)|}{3}=\dfrac{6}{3}$: **it is equal to ~2~**.
   b. We have $\overrightarrow{AB}\begin{pmatrix}-3\\4\\-7\end{pmatrix}$, so $M_s(4-3s\,;-1+4s\,;6-7s)$ and:

      $$\begin{align*} k(M_s) &= 2(4-3s)-(-1+4s) \\ &\ \ \ +2(6-7s)-3 \\ &= 18-24s \end{align*}$$

      The point $M_s$ is in ~P~ if and only if $k(M_s)=0$, that is, $s=\dfrac{3}{4}$. **The segment $[AB]$ crosses ~P~ at the point $I\left(\dfrac{7}{4}\,;2\,;\dfrac{3}{4}\right)$.**
   c. Along $[AB]$, $k(M_s)$ is positive before ~I~, zero at ~I~ and negative after it. This is general: along a segment with endpoints ~C~ and ~D~, ~k~ is a linear function of ~s~, which goes from $k(C)$ to $k(D)$. If these numbers have opposite signs, it takes the value zero: the segment crosses ~P~. If they have the same sign, it is never zero: the segment does not meet ~P~.

      **The sign of $k(M)$ tells us on which side of ~P~ the point ~M~ lies.** Here, ~A~ and ~B~ are on opposite sides of ~P~.

4.
   a. The vector $\vec{n}\begin{pmatrix}2\\-1\\2\end{pmatrix}$ is normal to ~P~ and to $P'$: **the two planes are parallel**. A point ~M~ of $P'$ satisfies $2x-y+2z=-9$, so $k(M)=-9-3=-12$. Its distance to ~P~ is $\dfrac{|k(M)|}{3}=\dfrac{12}{3}$: **it is equal to ~4~**, whichever point of $P'$ we choose.
   b. A point ~M~ is at distance ~2~ from ~P~ if and only if $\dfrac{|k(M)|}{3}=2$, that is, $k(M)=6$ or $k(M)=-6$. **The required set is made up of two planes parallel to ~P~**, one on each side:

      $$\begin{align*} 2x-y+2z-9 &= 0 \\ 2x-y+2z+3 &= 0 \end{align*}$$

5.
   a. The vector $\begin{pmatrix}2\\2\\-1\end{pmatrix}$, normal to ~Q~, also has norm ~3~. So the two distances are equal if and only if:

      $$|2x-y+2z-3|=|2x+2y-z-3|$$

      Two numbers have the same absolute value if they are equal or opposite.

      - If they are equal: $-y+2z=2y-z$, so $3z=3y$, that is, **~y=z~**.
      - If they are opposite, their sum is zero: **$4x+y+z-6=0$**.

      Each step is an equivalence, so the converse is also true.
   b. These two planes have normal vectors $\begin{pmatrix}0\\1\\-1\end{pmatrix}$ and $\begin{pmatrix}4\\1\\1\end{pmatrix}$. Their scalar product is $0+1-1=0$: **the normal vectors are orthogonal, so the two planes are perpendicular**. They play the role of the two bisectors of two intersecting lines: they are sometimes called bisector planes.

6.
   a. The coordinates of the three points satisfy the equation:

      - for ~U~: $12+0+0-12=0$;
      - for ~V~: $0+2\times6+0-12=0$;
      - for ~W~: $0+0+2\times6-12=0$.

      The points ~U~, ~V~ and ~W~ are not collinear, so they define a single plane: **$(UVW)$ has equation $x+2y+2z-12=0$**.
   b. The other three faces are in the planes with equations ~x=0~, ~y=0~ and ~z=0~. The distances from $\Omega(x\,;y\,;z)$ to these planes are $|x|$, $|y|$ and $|z|$. Inside the tetrahedron, the coordinates are positive, so ~x=y=z=r~: **$\Omega(r\,;r\,;r)$**.

      A normal vector to $(UVW)$ is $\begin{pmatrix}1\\2\\2\end{pmatrix}$, with norm ~3~. The distance from $\Omega$ to $(UVW)$ is ~r~, so:

      $$\dfrac{|5r-12|}{3}=r$$

      The point $\Omega$ is on the same side of $(UVW)$ as ~O~. For ~O~, the left-hand side of the equation of the plane is ~-12~, so $5r-12<0$ and $|5r-12|=12-5r$. Then $12-5r=3r$, so $8r=12$: **$r=\dfrac{3}{2}$**.

      Without this remark, we also find ~r=6~: this centre is at equal distances from the four planes, but on the other side of $(UVW)$, outside the tetrahedron.
   c. The triangle ~OUV~ is right-angled at ~O~, with area $\dfrac{12\times6}{2}=36$, and the height ~OW~ is ~6~. So the volume of the tetrahedron is $\dfrac{1}{3}\times36\times6$, that is, **~72~**.

      The distance from ~O~ to $(UVW)$ is $\dfrac{12}{3}=4$. If $\mathcal{A}$ is the area of ~UVW~, then $\dfrac{1}{3}\times\mathcal{A}\times4=72$, so **$\mathcal{A}=54$**.

      The four tetrahedra with vertex $\Omega$ have the faces as bases and ~r~ as height. The triangles ~OUV~, ~OUW~, ~OVW~ and ~UVW~ have areas ~36~, ~36~, ~18~ and ~54~, a total of ~144~. So:

      $$\begin{align*} \dfrac{1}{3}\times144\times r &= 72 \\ r &= \dfrac{72}{48} \\ &= \dfrac{3}{2} \end{align*}$$

      **We find $r=\dfrac{3}{2}$ again.**
