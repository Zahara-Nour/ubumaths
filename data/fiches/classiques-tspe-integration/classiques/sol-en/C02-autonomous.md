We express the area of each cross-section with Pythagoras' theorem, then we integrate.

1. At height ~z~, the cross-section is a disc. The triangle formed by ~O~, the centre of this disc and a point on its edge is right-angled, with hypotenuse ~R~. By Pythagoras' theorem, the square of the radius of the disc is $R^2-z^2$: **the area of the cross-section is $\pi(R^2-z^2)$**.

   This function of ~z~ is continuous. The volume of the ball is:

   $$\displaystyle\int_{-R}^{R}\pi(R^2-z^2)\,\mathrm{d}z=\pi\left[R^2z-\dfrac{z^3}{3}\right]_{-R}^{R}$$

   This bracket is equal to $\dfrac{2R^3}{3}+\dfrac{2R^3}{3}=\dfrac{4R^3}{3}$.

   **We recover $\dfrac{4}{3}\pi R^3$.**

2.
   a. The bowl is the lower half of a ball of radius ~15~. Its bottom is at height ~-15~, and the surface of the water at height $h-15$. By question 1), the volume of water is:

      $$\displaystyle\int_{-15}^{h-15}\pi(225-z^2)\,\mathrm{d}z=\pi\left[225z-\dfrac{z^3}{3}\right]_{-15}^{h-15}$$

      This bracket is equal to $225h-\dfrac{(h-15)^3+15^3}{3}$.

      Now $(h-15)^3=h^3-45h^2+675h-15^3$. What remains is $\pi\left(15h^2-\dfrac{h^3}{3}\right)$. **The volume of water is indeed $\dfrac{\pi h^2(45-h)}{3}$.**
   b. For ~h=15~, we obtain the capacity: $\dfrac{\pi\times225\times30}{3}=2\,250\pi$. Half of it is $1\,125\pi$. So we look for ~h~ such that:

      $$45h^2-h^3=3\,375$$

      Let $g(h)=45h^2-h^3$ on $[0\,;15]$. The function ~g~ is differentiable, and $g'(h)=3h(30-h)$ is strictly positive on $]0\,;15]$: ~g~ is strictly increasing. It is continuous, $g(0)=0$ and $g(15)=6\,750$. Since $3\,375$ is between these two values, the intermediate value theorem, applied to a strictly increasing function, gives **exactly one solution in $[0\,;15]$**.

      The calculator gives $g(9.785)<3\,375<g(9.795)$. **The height is about ~9.79~ cm**: much more than half of ~15~ cm, because the bowl is narrower at the bottom.

3. The edge of the hole is on the surface of the ball, at height $\dfrac{H}{2}$. By question 1), the square of the radius of the hole is $R^2-\dfrac{H^2}{4}$. For ~z~ between $-\dfrac{H}{2}$ and $\dfrac{H}{2}$, the cross-section of the ring is a disc with a hole, of area:

   $$\pi(R^2-z^2)-\pi\left(R^2-\dfrac{H^2}{4}\right)=\pi\left(\dfrac{H^2}{4}-z^2\right)$$

   So the volume of the ring is:

   $$\displaystyle\int_{-H/2}^{H/2}\pi\left(\dfrac{H^2}{4}-z^2\right)\mathrm{d}z=\pi\left[\dfrac{H^2}{4}z-\dfrac{z^3}{3}\right]_{-H/2}^{H/2}$$

   This bracket is equal to $\dfrac{H^3}{4}-\dfrac{H^3}{12}=\dfrac{H^3}{6}$.

   **The volume of the ring is $\dfrac{\pi H^3}{6}$.** The radius ~R~ has disappeared: only the height matters. **For the same height, the ring from the orange and the one from the Earth have the same volume**, that of a ball of diameter ~H~. The Earth's ring is huge, but extremely thin.
