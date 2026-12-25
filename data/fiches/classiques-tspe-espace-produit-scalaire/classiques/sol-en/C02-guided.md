We calculate the scalar product $\overrightarrow{OA}\cdot\overrightarrow{OB}$ in two ways: with the coordinates, and with the angle $\widehat{AOB}$.

1.
   a. We use the equality $\cos^2x+\sin^2x=1$ twice:

      $$\begin{align*} OM^2 &= R^2\cos^2L\,(\cos^2\ell+\sin^2\ell) \\ &\ \ \ +R^2\sin^2L \\ &= R^2(\cos^2L+\sin^2L) \\ &= R^2 \end{align*}$$

      Since ~R>0~, **~OM=R~**: the point ~M~ is indeed on the sphere.
   b. On the one hand, ~OA=OB=R~, so $\overrightarrow{OA}\cdot\overrightarrow{OB}=R^2\cos\theta$. On the other hand, with the coordinates, $\overrightarrow{OA}\cdot\overrightarrow{OB}$ is equal to:

      $$\begin{align*} &R^2\cos L\cos L'(\cos\ell\cos\ell'+\sin\ell\sin\ell') \\ &+R^2\sin L\sin L' \end{align*}$$

      By the addition formula, $\cos\ell\cos\ell'+\sin\ell\sin\ell'=\cos(\ell-\ell')$. We divide by ~R^2~: **$\cos\theta=\sin L\sin L'+\cos L\cos L'\cos(\ell-\ell')$**.

2.
   a. The longitude of New York is to the west, so it is negative: $\ell'=-74.01°$ and $\ell-\ell'=76.36°$. Then:

      $$\begin{align*} \cos\theta &= \sin48.85°\sin40.71° \\ &\ \ \ +\cos48.85°\cos40.71°\cos76.36° \\ &\approx 0.6088 \end{align*}$$

      With the $\cos^{-1}$ key of the calculator: **$\cos\theta\approx0.6088$ and $\theta\approx52.50°$**.
   b. In radians, $\theta\approx52.50\times\dfrac{\pi}{180}\approx0.9163$. Keeping all the decimals, $R\theta\approx5\,838$: **the distance is about $5\,838$ km**.

      At ~900~ km/h, the time is $\dfrac{5\,838}{900}\approx6.487$ h. Since $0.487\times60\approx29$, **the flight takes about ~6~ h ~29~ min**.

3.
   a. The tunnel is the chord $[AB]$. The triangle ~OAB~ is isosceles with apex ~O~. So the midpoint ~I~ of $[AB]$ is the foot of the altitude from ~O~, and $\widehat{AOI}=\dfrac{\theta}{2}$. In the triangle ~OAI~, right-angled at ~I~, $AI=R\sin\left(\dfrac{\theta}{2}\right)$. So **$AB=2R\sin\left(\dfrac{\theta}{2}\right)$**.

      With $\theta\approx52.50°$, we find $AB\approx5\,636$ km. Now $5\,838-5\,636=202$: **the tunnel would save only about ~202~ km**.
   b. In the same triangle, $OI=R\cos\left(\dfrac{\theta}{2}\right)$. The depth at the midpoint is:

      $$R-OI=R\left(1-\cos\left(\dfrac{\theta}{2}\right)\right)\approx657$$

      **The tunnel would be about ~657~ km deep.**

4.
   a. The parallel is a circle of radius $R\cos45°=\dfrac{R\sqrt{2}}{2}$. The difference in longitude is $90°$, a quarter of a turn:

      $$\dfrac{1}{4}\times2\pi\times\dfrac{R\sqrt{2}}{2}=\dfrac{\pi R\sqrt{2}}{4}\approx7\,076$$

      **Along the parallel, the path is about $7\,076$ km long.**
   b. By question 1) b), with $\cos90°=0$, we have $\cos\theta=(\sin45°)^2=\dfrac{1}{2}$. So $\theta=\dfrac{\pi}{3}$ and the length is $\dfrac{\pi R}{3}\approx6\,672$. **The shortest path is about $6\,672$ km long. Before rounding, the difference is ~404.7~ km: about ~405~ km less.**

5.
   a. The coordinates of ~A~ and ~B~ are:

      $$A\left(\dfrac{R\sqrt{2}}{2}\,;0\,;\dfrac{R\sqrt{2}}{2}\right),\ B\left(0\,;\dfrac{R\sqrt{2}}{2}\,;\dfrac{R\sqrt{2}}{2}\right)$$

      Let $\vec{s}=\overrightarrow{OA}+\overrightarrow{OB}$. This vector has coordinates $\left(\dfrac{R\sqrt{2}}{2}\,;\dfrac{R\sqrt{2}}{2}\,;R\sqrt{2}\right)$. So:

      $$\|\vec{s}\|^2=R^2\left(\dfrac{1}{2}+\dfrac{1}{2}+2\right)=3R^2$$

      **The norm of $\overrightarrow{OA}+\overrightarrow{OB}$ is $R\sqrt{3}$.** Now $\vec{s}=2\overrightarrow{OI}$, so $\overrightarrow{ON}$ is collinear with $\vec{s}$ and in the same direction, with ~ON=R~. Hence $\overrightarrow{ON}=\dfrac{1}{\sqrt{3}}\,\vec{s}$:

      $$N\left(\dfrac{R}{\sqrt{6}}\,;\dfrac{R}{\sqrt{6}}\,;\dfrac{2R}{\sqrt{6}}\right)$$

   b. The third coordinate of ~N~ is ~R~ times the sine of its latitude. This sine is $\dfrac{2}{\sqrt{6}}\approx0.8165$: **the latitude of ~N~ is about $54.7°$ N**. **So the shortest path goes nearly $10°$ north of the parallel.**

      In the same way, the midpoint of the arc from Paris to New York is at latitude $51.6°$ N approximately: further north than Paris, and so than both cities.
