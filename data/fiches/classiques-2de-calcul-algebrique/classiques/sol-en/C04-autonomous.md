The idea is to look at the same figure in two ways: triangle and small half-discs on the one hand, large half-disc and lunes on the other.

1.
   a. A right-angled triangle is inscribed in the circle whose diameter is its hypotenuse. $ABC$ has a right angle at $A$ and its hypotenuse is $[BC]$: so the point $A$ lies on the circle with diameter $[BC]$, on the side where the semicircle is drawn.
   b. A half-disc of diameter ~d~ has radius $\dfrac{d}{2}$. Its area is:

      $$\dfrac{1}{2}\times\pi\times\left(\dfrac{d}{2}\right)^2=\dfrac{1}{2}\times\dfrac{\pi d^2}{4}=\dfrac{\pi d^2}{8}$$

      The whole figure is made of the triangle and the two small half-discs. If we remove the large half-disc from it, the two lunes are left. Let $\mathcal{A}$ be the area of $ABC$. So the area of the lunes is:

      $$\begin{align*} &\mathcal{A}+\dfrac{\pi AB^2}{8}+\dfrac{\pi AC^2}{8}-\dfrac{\pi BC^2}{8} \\ &= \mathcal{A}+\dfrac{\pi}{8}(AB^2+AC^2-BC^2) \end{align*}$$

      By Pythagoras' theorem, $AB^2+AC^2=BC^2$, so the bracket is equal to ~0~. **The total area of the two lunes is equal to the area of the triangle.**

   c. The area of the lunes is that of the triangle: $\dfrac{5\times12}{2}=30$. It is $30$ cm².

      So regions with curved edges have exactly the same area as a polygon. For the disc, people tried for a long time to construct a square of equal area with a ruler and compasses. In 1882, Lindemann proved that this is impossible.

2. **The disc.** The diagonal of the square is the hypotenuse of a right-angled triangle whose other two sides have length ~s~. Its square is ~s^2+s^2=2s^2~, so its length is $s\sqrt{2}$, since ~s>0~. It is a diameter of the circle. The area of the disc is:

   $$\pi\times\left(\dfrac{s\sqrt{2}}{2}\right)^2=\pi\times\dfrac{2s^2}{4}=\dfrac{\pi s^2}{2}$$

   **The half-discs.** Each one has diameter ~s~. Together, the four of them have area:

   $$4\times\dfrac{\pi s^2}{8}=\dfrac{\pi s^2}{2}$$

   **The lunes.** We add the four half-discs to the square, then we remove the disc. The four lunes are left, with total area:

   $$s^2+\dfrac{\pi s^2}{2}-\dfrac{\pi s^2}{2}=s^2$$

   By symmetry, the four lunes have the same area: each one has area $\dfrac{s^2}{4}$.

3.
   a. Let ~d~ be the side of an equilateral triangle. Its height cuts the opposite side at its midpoint. By Pythagoras' theorem, the square of the height is:

      $$d^2-\left(\dfrac{d}{2}\right)^2=d^2-\dfrac{d^2}{4}=\dfrac{3d^2}{4}$$

      So the height is $\dfrac{d\sqrt{3}}{2}$, and the area is:

      $$\dfrac{1}{2}\times d\times\dfrac{d\sqrt{3}}{2}=\dfrac{\sqrt{3}}{4}d^2$$

      We add the areas built on $[AB]$ and on $[AC]$, then we use $AB^2+AC^2=BC^2$:

      $$\begin{align*} &\dfrac{\sqrt{3}}{4}AB^2+\dfrac{\sqrt{3}}{4}AC^2 \\ &= \dfrac{\sqrt{3}}{4}(AB^2+AC^2) \\ &= \dfrac{\sqrt{3}}{4}BC^2 \end{align*}$$

      **The area of the equilateral triangle built on the hypotenuse is the sum of the areas of the other two.**

   b. The same calculation works with any number ~k~:

      $$\begin{align*} k\times AB^2+k\times AC^2 &= k\times(AB^2+AC^2) \\ &= k\times BC^2 \end{align*}$$

      **The relation is still true.** With ~k=1~, the shapes are squares, and we get Pythagoras' theorem again. With $k=\dfrac{\pi}{8}$, they are half-discs.
