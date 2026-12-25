Pythagoras' theorem allows us to express the volume in terms of the height ~x~ only; we then study this function using its derivative.

1.
   a. The height is strictly positive and smaller than the diameter of the sphere, which is ~12~ cm: **~0<x<12~**.
   b. ~O~ is halfway up the cylinder, so $OH=\dfrac{x}{2}$. The triangle ~OHA~ is right-angled at ~H~, with ~OA=6~ and ~HA=r~. By Pythagoras' theorem, $r^2+\left(\dfrac{x}{2}\right)^2=6^2$, so **$r^2=36-\dfrac{x^2}{4}$**.

2. The volume of the cylinder is $\pi r^2x$, so:

   $$\begin{align*} V(x) &= \pi\left(36-\dfrac{x^2}{4}\right)x \\ &= \pi\left(36x-\dfrac{x^3}{4}\right) \end{align*}$$

3.
   a. $V'(x)=\pi\left(36-\dfrac{3x^2}{4}\right)$.
   b. We factorise by $\dfrac{3}{4}$, using $36=\dfrac{3}{4}\times48$: $V'(x)=\dfrac{3\pi}{4}(48-x^2)$. Since $\dfrac{3\pi}{4}>0$, $V'(x)$ has the same sign as ~48-x^2~. This expression is zero on $]0\,;12[$ for $x=\sqrt{48}=4\sqrt{3}$. It is positive before and negative after.
   c. We obtain:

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

      The volume is greatest for **$x=4\sqrt{3}$**.

4.
   a. For $x=4\sqrt{3}$, we have ~x^2=48~, so ~r^2=36-12=24~ and $r=\sqrt{24}=2\sqrt{6}$. The volume is:

      $$\begin{align*} V(4\sqrt{3}) &= \pi\times24\times4\sqrt{3} \\ &= 96\sqrt{3}\,\pi \end{align*}$$

      The largest cylinder has a height of $4\sqrt{3}\approx6.93$ cm, a radius of $2\sqrt{6}\approx4.90$ cm and a volume of **about ~522.4~ cm³**.

   b. The volume of the sphere is $\dfrac{4}{3}\pi\times6^3=288\pi$ (about ~904.8~ cm³). The quotient of the volumes is:

      $$\dfrac{96\sqrt{3}\,\pi}{288\pi}=\dfrac{\sqrt{3}}{3}\approx0.577$$

      The cylinder fills **$\dfrac{\sqrt{3}}{3}$ of the volume of the sphere, that is about ~57.7~%**.

   c. The quotient of the diameter by the height is:

      $$\dfrac{2r}{x}=\dfrac{4\sqrt{6}}{4\sqrt{3}}=\sqrt{\dfrac{6}{3}}=\sqrt{2}$$

      **The diameter is therefore equal to $\sqrt{2}$ times the height.**

5.
   a. The reasoning is the same with ~OA=R~: $r^2=R^2-\dfrac{x^2}{4}$ and the height is between ~0~ and ~2R~. So:

      $$\begin{align*} V(x) &= \pi r^2x \\ &= \pi\left(R^2x-\dfrac{x^3}{4}\right) \end{align*}$$

   b. ~R~ is a fixed number, so:

      $$\begin{align*} V'(x) &= \pi\left(R^2-\dfrac{3x^2}{4}\right) \\ &= \dfrac{3\pi}{4}\left(\dfrac{4R^2}{3}-x^2\right) \end{align*}$$

      $V'(x)$ is zero on $]0\,;2R[$ for $x=\dfrac{2R}{\sqrt{3}}$; it is positive before and negative after. So ~V~ is increasing, then decreasing: the volume is greatest for **$x=\dfrac{2R}{\sqrt{3}}$**.

   c. For this height, $\dfrac{x^2}{4}=\dfrac{R^2}{3}$, so $r^2=R^2-\dfrac{R^2}{3}=\dfrac{2R^2}{3}$. The quotient of the volumes is:

      $$\begin{align*} \dfrac{\pi r^2x}{\frac{4}{3}\pi R^3} &= \dfrac{3}{4R^3}\times\dfrac{2R^2}{3}\times\dfrac{2R}{\sqrt{3}} \\ &= \dfrac{1}{\sqrt{3}} \\ &= \dfrac{\sqrt{3}}{3} \end{align*}$$

      For the dimensions, we calculate the square of the quotient:

      $$\left(\dfrac{2r}{x}\right)^2=\dfrac{4r^2}{x^2}=\dfrac{8R^2}{3}\times\dfrac{3}{4R^2}=2$$

      So $\dfrac{2r}{x}=\sqrt{2}$. **The results do not change**: in any sphere, the largest cylinder fills about ~57.7~% of the volume and its diameter is equal to $\sqrt{2}$ times its height.
