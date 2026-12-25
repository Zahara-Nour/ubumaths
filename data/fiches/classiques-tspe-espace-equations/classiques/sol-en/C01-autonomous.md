We follow the line that passes through the point and is orthogonal to the plane: it meets the plane at the orthogonal projection.

1. **The shortest distance.** Let ~M~ be a point of ~P~. The line $(AH)$ is orthogonal to ~P~, so $\overrightarrow{AH}\cdot\overrightarrow{HM}=0$. (If ~A~ is in ~P~, then ~H=A~ and the equality is still true.) Hence:

   $$\begin{align*} AM^2 &= \|\overrightarrow{AH}+\overrightarrow{HM}\|^2 \\ &= AH^2+2\,\overrightarrow{AH}\cdot\overrightarrow{HM}+HM^2 \\ &= AH^2+HM^2 \end{align*}$$

   So $AM\geqslant AH$, with equality only if ~M=H~. **The length ~AH~ is the shortest distance from ~A~ to the points of ~P~.**

   **The formula.** The vector $\vec{n}\begin{pmatrix}a\\b\\c\end{pmatrix}$ is normal to ~P~, so $\overrightarrow{AH}=t\,\vec{n}$ for some real number ~t~. The point $H(x_0+ta\,;y_0+tb\,;z_0+tc)$ is in ~P~, so:

   $$\begin{align*} a(x_0+ta)+b(y_0+tb)& \\ +\,c(z_0+tc)+d &= 0 \end{align*}$$

   Since $a^2+b^2+c^2$ is not zero, we obtain:

   $$t=-\dfrac{ax_0+by_0+cz_0+d}{a^2+b^2+c^2}$$

   Now $AH=|t|\times\|\vec{n}\|$ and $\|\vec{n}\|=\sqrt{a^2+b^2+c^2}$. Cancelling $\sqrt{a^2+b^2+c^2}$:

   $$AH=\dfrac{|ax_0+by_0+cz_0+d|}{\sqrt{a^2+b^2+c^2}}$$

   **This is the required formula.**

2. The normal vectors $\begin{pmatrix}2\\-1\\2\end{pmatrix}$ and $\begin{pmatrix}2\\2\\-1\end{pmatrix}$ both have norm $\sqrt{4+4+1}=3$. So a point $M(x\,;y\,;z)$ is at equal distances from the two planes if and only if:

   $$|2x-y+2z-3|=|2x+2y-z-3|$$

   Two numbers have the same absolute value if and only if they are equal or opposite.

   - If they are equal: $-y+2z=2y-z$, that is, ~y=z~.
   - If they are opposite, their sum is zero: $4x+y+z-6=0$.

   **The required set is made up of the planes with equations $y-z=0$ and $4x+y+z-6=0$.** They have normal vectors $\begin{pmatrix}0\\1\\-1\end{pmatrix}$ and $\begin{pmatrix}4\\1\\1\end{pmatrix}$, with scalar product $0+1-1=0$: **these vectors are orthogonal**. We say that the two planes are perpendicular.

3. We look for an equation of the form $ax+by+cz+d=0$. The coordinates of ~U~, ~V~ and ~W~ give $12a=-d$, $6b=-d$ and $6c=-d$. With $d=-12$, we obtain ~a=1~, ~b=2~ and ~c=2~: **$(UVW)$ has equation $x+2y+2z-12=0$**.

   The other faces are in the planes with equations ~x=0~, ~y=0~ and ~z=0~. Inside the tetrahedron, the coordinates of the centre $\Omega$ are positive, and they are equal to its distances from these three planes. So $\Omega(r\,;r\,;r)$. The distance from $\Omega$ to $(UVW)$ then gives:

   $$\dfrac{|5r-12|}{3}=r$$

   The point $\Omega$ is on the same side of $(UVW)$ as ~O~, for which $x+2y+2z-12$ is equal to ~-12~. So $5r-12<0$ and $12-5r=3r$, hence $r=\dfrac{3}{2}$. (The other solution, ~r=6~, puts $\Omega$ on the other side of $(UVW)$, outside the tetrahedron.)

   **The ball has centre $\Omega(1.5\,;1.5\,;1.5)$ and radius ~1.5~.**

4. **First way.** The triangle ~OUV~ is right-angled at ~O~, with area $\dfrac{12\times6}{2}=36$, and the height ~OW~ is ~6~. So the volume is $\dfrac{1}{3}\times36\times6=72$.

   **Second way.** We cut ~OUVW~ into four tetrahedra with vertex $\Omega$, with the faces as bases and ~r~ as height. The triangles ~OUV~, ~OUW~ and ~OVW~ have areas ~36~, ~36~ and ~18~. The distance from ~O~ to $(UVW)$ is $\dfrac{12}{3}=4$, so the area of ~UVW~ is $\dfrac{3\times72}{4}=54$. The total area is ~144~, and the volume is also $\dfrac{1}{3}\times144\times r=48r$.

   From $48r=72$, we get $r=\dfrac{3}{2}$: **the two calculations agree**.
