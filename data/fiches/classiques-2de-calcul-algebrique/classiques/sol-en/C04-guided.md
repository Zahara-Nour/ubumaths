The idea is to look at the same figure in two ways: triangle and small half-discs on the one hand, large half-disc and lunes on the other.

1.
   a. A right-angled triangle is inscribed in the circle whose diameter is its hypotenuse. The triangle $ABC$ has a right angle at $A$ and its hypotenuse is $[BC]$: so the point $A$ lies on the circle with diameter $[BC]$. Since the semicircle is drawn on the same side as $A$, it goes through $A$.
   b. By Pythagoras' theorem in $ABC$, which has a right angle at $A$:

      $$BC^2=6^2+8^2=36+64=100$$

      A length is positive, so $BC=10$ cm.

2.
   a. The area of the triangle is $\dfrac{6\times8}{2}=24$ cm². The half-discs have radii ~3~ cm, ~4~ cm and ~5~ cm. Their areas, in cm², are:

      - on $[AB]$: $\dfrac{\pi\times3^2}{2}=4.5\pi$;
      - on $[AC]$: $\dfrac{\pi\times4^2}{2}=8\pi$;
      - on $[BC]$: $\dfrac{\pi\times5^2}{2}=12.5\pi$.

   b. The large half-disc covers the triangle and part of the small half-discs. When we remove it, **exactly the two lunes are left**.
   c. So the total area of the lunes, in cm², is:

      $$\begin{align*} &24+4.5\pi+8\pi-12.5\pi \\ &= 24+12.5\pi-12.5\pi \\ &= 24 \end{align*}$$

      Together, the two lunes have an area of $24$ cm², the same as the triangle. The number $\pi$ has disappeared.

3.
   a. A half-disc of diameter ~d~ has radius $\dfrac{d}{2}$. Its area is half that of the disc:

      $$\dfrac{1}{2}\times\pi\times\left(\dfrac{d}{2}\right)^2=\dfrac{1}{2}\times\dfrac{\pi d^2}{4}=\dfrac{\pi d^2}{8}$$

   b. Let $\mathcal{A}$ be the area of $ABC$. As in the example, we add the two small half-discs to the triangle, then we remove the large one. The area of the lunes is:

      $$\begin{align*} &\mathcal{A}+\dfrac{\pi AB^2}{8}+\dfrac{\pi AC^2}{8}-\dfrac{\pi BC^2}{8} \\ &= \mathcal{A}+\dfrac{\pi}{8}(AB^2+AC^2-BC^2) \end{align*}$$

   c. The triangle has a right angle at $A$. By Pythagoras' theorem, $AB^2+AC^2=BC^2$, so the bracket is equal to ~0~. **The total area of the two lunes is always equal to the area of the triangle.**

      So regions with curved edges have exactly the same area as a polygon. For the disc, people tried for a long time to construct a square of equal area with a ruler and compasses. In 1882, Lindemann proved that this is impossible.

4.
   a. The diagonal is the hypotenuse of a right-angled triangle whose other two sides have length ~s~. So its square is ~s^2+s^2=2s^2~, and the diagonal is $s\sqrt{2}$, since ~s>0~.

      The diagonal is a diameter of the circle. The radius is $\dfrac{s\sqrt{2}}{2}$, and the area of the disc is:

      $$\pi\times\left(\dfrac{s\sqrt{2}}{2}\right)^2=\pi\times\dfrac{2s^2}{4}=\dfrac{\pi s^2}{2}$$

   b. Each half-disc has diameter ~s~, so its area is $\dfrac{\pi s^2}{8}$. Together, the four of them have area:

      $$4\times\dfrac{\pi s^2}{8}=\dfrac{\pi s^2}{2}$$

      **This is the same area as the disc.**

   c. We add the four half-discs to the square, then we remove the disc. The four lunes are left, with area:

      $$s^2+\dfrac{\pi s^2}{2}-\dfrac{\pi s^2}{2}=s^2$$

      **Together, the four lunes have the same area as the square.** By symmetry, they all have the same area: each one has area $\dfrac{s^2}{4}$.

5.
   a. In an equilateral triangle, the height cuts the opposite side at its midpoint. It forms a right-angled triangle with hypotenuse ~d~, and with one side of length $\dfrac{d}{2}$. By Pythagoras' theorem, the square of the height is:

      $$d^2-\left(\dfrac{d}{2}\right)^2=d^2-\dfrac{d^2}{4}=\dfrac{3d^2}{4}$$

      So the height is $\dfrac{d\sqrt{3}}{2}$, and the area is:

      $$\dfrac{1}{2}\times d\times\dfrac{d\sqrt{3}}{2}=\dfrac{\sqrt{3}}{4}d^2$$

   b. We add the areas of the triangles built on $[AB]$ and on $[AC]$, then we use $AB^2+AC^2=BC^2$:

      $$\begin{align*} &\dfrac{\sqrt{3}}{4}AB^2+\dfrac{\sqrt{3}}{4}AC^2 \\ &= \dfrac{\sqrt{3}}{4}(AB^2+AC^2) \\ &= \dfrac{\sqrt{3}}{4}BC^2 \end{align*}$$

      **This is the area of the equilateral triangle built on the hypotenuse.**

   c. The same calculation works with any number ~k~:

      $$\begin{align*} k\times AB^2+k\times AC^2 &= k\times(AB^2+AC^2) \\ &= k\times BC^2 \end{align*}$$

      **The result is still true.** With ~k=1~, the shapes are squares, and we get Pythagoras' theorem again. With $k=\dfrac{\pi}{8}$, they are half-discs.
