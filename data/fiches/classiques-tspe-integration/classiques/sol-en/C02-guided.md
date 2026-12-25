At each height, the cross-section is a disc or a disc with a hole: its area is a polynomial in ~z~, easy to integrate.

1.
   a. A point on the edge of the cross-section is at distance ~R~ from ~O~. The triangle formed by ~O~, the centre of the cross-section and this point is right-angled. By Pythagoras' theorem, the square of the radius of the cross-section is $R^2-z^2$. **The radius is $\sqrt{R^2-z^2}$, and the area is $S(z)=\pi(R^2-z^2)$.**
   b. The function ~S~ is continuous. The volume is:

      $$\displaystyle\int_{-R}^{R}\pi(R^2-z^2)\,\mathrm{d}z=\pi\left[R^2z-\dfrac{z^3}{3}\right]_{-R}^{R}$$

      This bracket is equal to $\dfrac{2R^3}{3}+\dfrac{2R^3}{3}=\dfrac{4R^3}{3}$.

      **The volume of the ball is $\dfrac{4}{3}\pi R^3$.**

2.
   a. The cone has height ~R~ and base radius ~R~. By similar triangles, at distance ~z~ from the vertex, the radius ~r~ of the cross-section satisfies $\dfrac{r}{R}=\dfrac{z}{R}$. **So ~r=z~.**

      The cross-section of the cylinder is a disc of area $\pi R^2$. Once the cone is removed, what remains is $\pi R^2-\pi z^2=\pi(R^2-z^2)$. **This is the area $S(z)$ of the cross-section of the half-ball.**
   b. Both volumes are the same integral, that of ~S~ from ~0~ to ~R~: they are equal. The half-ball is half of the ball, so **the volume of the remaining solid is $\dfrac{2}{3}\pi R^3$**.

      The cylinder has volume $\pi R^2\times R=\pi R^3$. So the cone has volume $\pi R^3-\dfrac{2}{3}\pi R^3$. **The volume of the cone is $\dfrac{1}{3}\pi R^3$**: this is indeed $\dfrac{1}{3}\times\text{base}\times\text{height}$.
   c. This cylinder has volume $\pi R^2\times2R=2\pi R^3$. Now $\dfrac{4}{3}\pi R^3=\dfrac{2}{3}\times2\pi R^3$. **The ball fills two thirds of the cylinder.**

3.
   a. We integrate ~S~ from $R-h$ to ~R~:

      $$\begin{align*} V(h) &= \pi\left[R^2z-\dfrac{z^3}{3}\right]_{R-h}^{R} \\ &= \pi\left(R^2h-\dfrac{R^3-(R-h)^3}{3}\right) \end{align*}$$

      We expand: $(R-h)^3=R^3-3R^2h+3Rh^2-h^3$. So:

      $$\begin{align*} V(h) &= \pi\left(R^2h-R^2h+Rh^2-\dfrac{h^3}{3}\right) \\ &= \pi\left(Rh^2-\dfrac{h^3}{3}\right) \end{align*}$$

      **We obtain $V(h)=\dfrac{\pi h^2(3R-h)}{3}$.**
   b. For ~h=R~, $V(R)=\dfrac{\pi R^2\times2R}{3}=\dfrac{2}{3}\pi R^3$: **this is the half-ball**. For $h=2R$, $V(2R)=\dfrac{\pi\times4R^2\times R}{3}=\dfrac{4}{3}\pi R^3$: **this is the whole ball**.

4.
   a. The capacity is $\dfrac{2}{3}\pi\times15^3=2\,250\pi$. **The bowl holds $2\,250\pi$ cm³, that is about ~7.07~ L**, because ~1~ L is $1\,000$ cm³.
   b. With ~R=15~, the water has volume $\dfrac{\pi h^2(45-h)}{3}$. Half of the capacity is $1\,125\pi$. We multiply the equality by $\dfrac{3}{\pi}$:

      $$h^2(45-h)=3\,375$$

      **This is indeed $45h^2-h^3=3\,375$.**

      Let $g(h)=45h^2-h^3$ on $[0\,;15]$. The function ~g~ is differentiable, and $g'(h)=90h-3h^2=3h(30-h)$ is strictly positive on $]0\,;15]$: ~g~ is strictly increasing on $[0\,;15]$. It is continuous, $g(0)=0$ and $g(15)=6\,750$. The number $3\,375$ is between ~0~ and $6\,750$. By the intermediate value theorem, applied to a strictly increasing function, **the equation has exactly one solution in $[0\,;15]$**.

      The calculator gives $g(9.785)<3\,375<g(9.795)$. **The height of the water is about ~9.79~ cm.**
   c. We calculate $\dfrac{V(7.5)}{2\,250\pi}$:

      $$\dfrac{7.5^2\times(45-7.5)}{3\times2\,250}=\dfrac{2\,109.375}{6\,750}=\dfrac{5}{16}$$

      **Only $\dfrac{5}{16}$ of the capacity has been poured in, less than a third.** The bowl is narrower at the bottom: at half its height, it is far from half full.

5.
   a. The edge of the hole, at height $\dfrac{H}{2}$, is on the surface of the ball. By question 1) a), its radius is that of the cross-section at this height: **$\sqrt{R^2-\dfrac{H^2}{4}}$**.

      For ~z~ between $-\dfrac{H}{2}$ and $\dfrac{H}{2}$, the cross-section of the ring is the disc of the ball, without the disc of the hole. Its area is:

      $$\pi(R^2-z^2)-\pi\left(R^2-\dfrac{H^2}{4}\right)=\pi\left(\dfrac{H^2}{4}-z^2\right)$$

      **The radius ~R~ has disappeared.**
   b. The volume of the ring is:

      $$\displaystyle\int_{-H/2}^{H/2}\pi\left(\dfrac{H^2}{4}-z^2\right)\mathrm{d}z=\pi\left[\dfrac{H^2}{4}z-\dfrac{z^3}{3}\right]_{-H/2}^{H/2}$$

      This bracket is equal to $\dfrac{H^3}{4}-\dfrac{H^3}{12}=\dfrac{H^3}{6}$.

      **The volume of the ring is $\dfrac{\pi H^3}{6}$: it does not depend on ~R~.** It is the volume of a ball of diameter ~H~.

      For ~H=6~, this is $36\pi$ cm³, that is about ~113~ cm³. **The ring from the orange and the one from the Earth have the same volume.** The Earth's ring is huge, but extremely thin.
