Pythagoras' theorem allows us to express the volume in terms of the height ~x~ only; we then study this function using its derivative.

1. The height is strictly positive and smaller than the diameter of the sphere: **~0<x<12~**. In the triangle ~OHA~, right-angled at ~H~, we have ~OA=6~, ~HA=r~ and $OH=\dfrac{x}{2}$. By Pythagoras' theorem, $r^2=36-\dfrac{x^2}{4}$. So:

   $$\begin{align*} V(x) &= \pi r^2x \\ &= \pi\left(36x-\dfrac{x^3}{4}\right) \end{align*}$$

2. We differentiate:

   $$\begin{align*} V'(x) &= \pi\left(36-\dfrac{3x^2}{4}\right) \\ &= \dfrac{3\pi}{4}(48-x^2) \end{align*}$$

   Since $\dfrac{3\pi}{4}>0$, $V'(x)$ has the same sign as ~48-x^2~, which is zero on $]0\,;12[$ for $x=\sqrt{48}=4\sqrt{3}$, positive before and negative after.

   ```variation
   variable: x
   domain: 0, 4\sqrt{3}, 12

   sign: V'(x)
     0,4\sqrt{3}: +
     4\sqrt{3}: z
     4\sqrt{3},12: -

   variation: V(x)
     0: , bottom
     4\sqrt{3}: 96\sqrt{3}\pi, top
     12: , bottom
   ```

   The volume is greatest for $x=4\sqrt{3}$. Then ~r^2=36-12=24~, so $r=\sqrt{24}=2\sqrt{6}$, and $V(4\sqrt{3})=\pi\times24\times4\sqrt{3}=96\sqrt{3}\,\pi$.

   The largest cylinder has **a height of $4\sqrt{3}\approx6.93$ cm, a radius of $2\sqrt{6}\approx4.90$ cm and a volume of $96\sqrt{3}\,\pi\approx522.4$ cm³**.

3. The volume of the sphere is $\dfrac{4}{3}\pi\times6^3=288\pi$. So:

   $$\dfrac{96\sqrt{3}\,\pi}{288\pi}=\dfrac{\sqrt{3}}{3}\approx0.577$$

   The cylinder fills **$\dfrac{\sqrt{3}}{3}$ of the volume of the sphere, that is about ~57.7~%**. Moreover:

   $$\dfrac{2r}{x}=\dfrac{4\sqrt{6}}{4\sqrt{3}}=\sqrt{2}$$

   **The diameter is equal to $\sqrt{2}$ times the height.**

4. With a radius ~R~, we have $r^2=R^2-\dfrac{x^2}{4}$ and $V(x)=\pi\left(R^2x-\dfrac{x^3}{4}\right)$ for ~0<x<2R~. ~R~ is a fixed number, so:

   $$\begin{align*} V'(x) &= \pi\left(R^2-\dfrac{3x^2}{4}\right) \\ &= \dfrac{3\pi}{4}\left(\dfrac{4R^2}{3}-x^2\right) \end{align*}$$

   $V'(x)$ is zero on $]0\,;2R[$ for $x=\dfrac{2R}{\sqrt{3}}$, positive before and negative after: the volume is greatest for this height. Then $r^2=R^2-\dfrac{R^2}{3}=\dfrac{2R^2}{3}$. The quotient of the volumes is:

   $$\begin{align*} \dfrac{\pi r^2x}{\frac{4}{3}\pi R^3} &= \dfrac{3}{4R^3}\times\dfrac{2R^2}{3}\times\dfrac{2R}{\sqrt{3}} \\ &= \dfrac{1}{\sqrt{3}} \\ &= \dfrac{\sqrt{3}}{3} \end{align*}$$

   For the dimensions:

   $$\left(\dfrac{2r}{x}\right)^2=\dfrac{4r^2}{x^2}=\dfrac{8R^2}{3}\times\dfrac{3}{4R^2}=2$$

   So $\dfrac{2r}{x}=\sqrt{2}$. **Neither answer changes**: they are the same for all spheres.
