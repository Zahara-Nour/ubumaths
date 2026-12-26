We calculate the scalar product $\overrightarrow{OA}\cdot\overrightarrow{OB}$ in two ways, then we use the fact that $\overrightarrow{OA}+\overrightarrow{OB}$ points towards the midpoint of the arc.

1. The points ~A~ and ~B~ are on the sphere, so ~OA=OB=R~ and $\overrightarrow{OA}\cdot\overrightarrow{OB}=R^2\cos\theta$. With the coordinates, this scalar product is equal to:

   $$\begin{align*} &R^2\cos L\cos L'(\cos\ell\cos\ell'+\sin\ell\sin\ell') \\ &+R^2\sin L\sin L' \end{align*}$$

   By the addition formula, $\cos\ell\cos\ell'+\sin\ell\sin\ell'=\cos(\ell-\ell')$. We divide by ~R^2~: **$\cos\theta=\sin L\sin L'+\cos L\cos L'\cos(\ell-\ell')$**.

2. The longitude of New York is to the west, so it is negative: $\ell'=-74.01°$ and $\ell-\ell'=76.36°$. Then:

   $$\begin{align*} \cos\theta &= \sin48.85°\sin40.71° \\ &\ \ \ +\cos48.85°\cos40.71°\cos76.36° \\ &\approx 0.6088 \end{align*}$$

   The calculator gives $\theta\approx52.50°$, about ~0.9163~ radians. Keeping all the decimals, $R\theta\approx5\,838$: **the shortest path is about $5\,838$ km long**.

   The time is $\dfrac{5\,838}{900}\approx6.487$ h, and $0.487\times60\approx29$: **the flight takes about ~6~ h ~29~ min**.

3.
   a. Let ~I~ be the midpoint of $[AB]$. The triangle ~OAB~ is isosceles with apex ~O~, so $(OI)$ is both an altitude and the bisector of the angle $\widehat{AOB}$. So the half-line $[OI)$ meets the arc at its midpoint ~N~.

      In the triangle ~OAI~, right-angled at ~I~, the angle $\widehat{AOI}$ is equal to $\alpha$, so $OI=R\cos\alpha$. Moreover, $\overrightarrow{OA}+\overrightarrow{OB}=2\overrightarrow{OI}$, so this vector has norm $2R\cos\alpha$. The vector $\overrightarrow{ON}$ is collinear with it, in the same direction and with norm ~R~. So we divide $\overrightarrow{OA}+\overrightarrow{OB}$ by $2\cos\alpha$: **this is the required equality**.
   b. The third coordinate of a point of the sphere is ~R~ times the sine of its latitude. So the sine of the latitude of ~N~ is:

      $$\dfrac{\sin48.85°+\sin40.71°}{2\cos\alpha}\approx\dfrac{1.4052}{1.7937}\approx0.7834$$

      **The latitude of ~N~ is about $51.6°$ N.**

      This is further north than Paris, which is itself the more northerly of the two cities. **So the shortest path begins by heading north**, even though New York is further south than Paris.
