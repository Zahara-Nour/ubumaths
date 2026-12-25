We compare a length with a scalar product, which is easier to add: the unit vectors, well chosen, have a zero sum, and the point $M$ disappears from the calculation.

1.
   a. The vector with coordinates $(3\,;4)$ has magnitude $\sqrt{3^2+4^2}=5$. We divide its coordinates by ~5~: **$\vec{e}\left(\dfrac{3}{5}\,;\dfrac{4}{5}\right)$**.

      On the one hand, $\vec{d}\cdot\vec{e}=2\times\dfrac{3}{5}+1\times\dfrac{4}{5}=2$. On the other hand, $\|\vec{d}\|=\sqrt{2^2+1^2}=\sqrt{5}\approx2.24$. We do have $2\leq\sqrt{5}$.

   b. If $\vec{d}$ is the zero vector, both sides equal ~0~: the inequality is true. Otherwise, let $\theta$ be the angle between $\vec{d}$ and $\vec{e}$. Since $\|\vec{e}\|=1$:

      $$\vec{d}\cdot\vec{e}=\|\vec{d}\|\times1\times\cos\theta$$

      But $\cos\theta\leq1$ and $\|\vec{d}\|>0$, so **$\vec{d}\cdot\vec{e}\leq\|\vec{d}\|$**.

   c. $\vec{u}\cdot\vec{v}=1\times1\times\cos120^\circ=-\dfrac{1}{2}$, and similarly $\vec{v}\cdot\vec{w}=\vec{u}\cdot\vec{w}=-\dfrac{1}{2}$. We expand the square of the magnitude:

      $$\begin{align*} &\|\vec{u}+\vec{v}+\vec{w}\|^2 \\ &=\|\vec{u}\|^2+\|\vec{v}\|^2+\|\vec{w}\|^2 \\ &\ +2\,\vec{u}\cdot\vec{v}+2\,\vec{v}\cdot\vec{w}+2\,\vec{u}\cdot\vec{w} \\ &=3+6\times\left(-\dfrac{1}{2}\right)=0 \end{align*}$$

      Only the zero vector has magnitude zero, so **$\vec{u}+\vec{v}+\vec{w}=\vec{0}$**.

2.
   a. The vectors $\overrightarrow{FA}$ and $\vec{u}$ have the same direction. So their scalar product is the product of their magnitudes: $\overrightarrow{FA}\cdot\vec{u}=FA\times1=FA$.

   b. By the inequality of question 1) b), applied to $\overrightarrow{MA}$ and the unit vector $\vec{u}$:

      $$\begin{align*} MA &\geq \overrightarrow{MA}\cdot\vec{u} \\ &= \left(\overrightarrow{MF}+\overrightarrow{FA}\right)\cdot\vec{u} \\ &= \overrightarrow{MF}\cdot\vec{u}+\overrightarrow{FA}\cdot\vec{u} \\ &= \overrightarrow{MF}\cdot\vec{u}+FA \end{align*}$$

   c. Similarly, $MB\geq\overrightarrow{MF}\cdot\vec{v}+FB$ and $MC\geq\overrightarrow{MF}\cdot\vec{w}+FC$. We add the three inequalities. The right-hand side is:

      $$\overrightarrow{MF}\cdot(\vec{u}+\vec{v}+\vec{w})+FA+FB+FC$$

      Any two of the vectors $\vec{u}$, $\vec{v}$ and $\vec{w}$ make an angle of $120^\circ$: their sum is the zero vector and the first term equals ~0~. So, for every point $M$:

      $$MA+MB+MC\geq FA+FB+FC$$

      The sum of the distances is never smaller than at $F$: **placing the junction at $F$ gives the shortest network**.

3.
   a. $\overrightarrow{FB}(-3\,;-\sqrt{3})$ and $\overrightarrow{FC}(3\,;-\sqrt{3})$. So $\overrightarrow{FB}\cdot\overrightarrow{FC}=-9+3=-6$, and $FB=FC=\sqrt{9+3}=\sqrt{12}=2\sqrt{3}$. Hence:

      $$\cos\widehat{BFC}=\dfrac{-6}{2\sqrt{3}\times2\sqrt{3}}=\dfrac{-6}{12}=-\dfrac{1}{2}$$

      A geometric angle is between $0^\circ$ and $180^\circ$, so **$\widehat{BFC}=120^\circ$**.

   b. $\overrightarrow{FA}(0\,;4-\sqrt{3})$ and $FA=4-\sqrt{3}$, because $4>\sqrt{3}$. Moreover $\overrightarrow{FA}\cdot\overrightarrow{FB}=-\sqrt{3}(4-\sqrt{3})$. So:

      $$\cos\widehat{AFB}=\dfrac{-\sqrt{3}(4-\sqrt{3})}{(4-\sqrt{3})\times2\sqrt{3}}=-\dfrac{1}{2}$$

      So **$\widehat{AFB}=120^\circ$**. The ~y~-axis is a line of symmetry of the triangle and it passes through $F$, so $\widehat{CFA}=120^\circ$ as well: $F$ is the point of question 2).

   c. $$\begin{align*} FA+FB+FC &= 4-\sqrt{3}+2\sqrt{3}+2\sqrt{3} \\ &= 4+3\sqrt{3} \end{align*}$$

      The network is $4+3\sqrt{3}$ km long, that is, about **~9.20~ km**.

   d. **Junction at $A$.** $AB=AC=\sqrt{3^2+4^2}=5$: the network is ~10~ km long.

      **Junction at $G$.** $GA=4-\dfrac{4}{3}=\dfrac{8}{3}$ and $GB=GC=\sqrt{9+\dfrac{16}{9}}=\dfrac{\sqrt{97}}{3}$:

      $$GA+GB+GC=\dfrac{8+2\sqrt{97}}{3}\approx9.23$$

      The point $F$ does better than the other two: it saves about ~800~ m of road compared with the junction at $A$, and about ~40~ m compared with the centroid.

4.
   a. The vectors $\vec{p}$ and $\vec{q}$ are unit vectors and the angle between them is $\widehat{BAC}$, so $\vec{p}\cdot\vec{q}=\cos\widehat{BAC}$:

      $$\begin{align*} \|\vec{p}+\vec{q}\|^2 &= \|\vec{p}\|^2+2\,\vec{p}\cdot\vec{q}+\|\vec{q}\|^2 \\ &= 2+2\cos\widehat{BAC} \end{align*}$$

      The angle is between $120^\circ$ and $180^\circ$: on the unit circle, we can read that its cosine is less than or equal to $-\dfrac{1}{2}$. So $\|\vec{p}+\vec{q}\|^2\leq2-1=1$, and **$\|\vec{p}+\vec{q}\|\leq1$**.

   b. We reason as in question 2) b):

      $$\begin{align*} MB &\geq \overrightarrow{MB}\cdot\vec{p} \\ &= \overrightarrow{MA}\cdot\vec{p}+\overrightarrow{AB}\cdot\vec{p} \\ &= \overrightarrow{MA}\cdot\vec{p}+AB \end{align*}$$

      Similarly, $MC\geq\overrightarrow{MA}\cdot\vec{q}+AC$.

   c. If one of the vectors $\overrightarrow{MA}$ and $\vec{p}+\vec{q}$ is zero, both sides of the first inequality equal ~0~. Otherwise, let $\beta$ be the angle between these two vectors. Since $\cos\beta\geq-1$ and the magnitudes are positive:

      $$\begin{align*} \overrightarrow{MA}\cdot(\vec{p}+\vec{q}) &= MA\times\|\vec{p}+\vec{q}\|\times\cos\beta \\ &\geq -MA\times\|\vec{p}+\vec{q}\| \end{align*}$$

      But $\|\vec{p}+\vec{q}\|\leq1$, so $MA\times\|\vec{p}+\vec{q}\|\leq MA$. Taking opposites reverses the order: $-MA\times\|\vec{p}+\vec{q}\|\geq-MA$. So **$\overrightarrow{MA}\cdot(\vec{p}+\vec{q})\geq-MA$**.

   d. We add the two inequalities of question 4) b), then use question 4) c):

      $$\begin{align*} MB+MC &\geq \overrightarrow{MA}\cdot(\vec{p}+\vec{q})+AB+AC \\ &\geq -MA+AB+AC \end{align*}$$

      We add $MA$ to both sides: $MA+MB+MC\geq AB+AC$, for every point $M$. But $AB+AC$ is the length of the network when the junction is at $A$. **The junction should be placed in town $A$**, the one with the large angle.

   e. $\overrightarrow{DB}(-3\,;-1)$ and $\overrightarrow{DC}(3\,;-1)$, so $\overrightarrow{DB}\cdot\overrightarrow{DC}=-9+1=-8$ and $DB=DC=\sqrt{10}$. Hence:

      $$\cos\widehat{BDC}=\dfrac{-8}{\sqrt{10}\times\sqrt{10}}=-0.8$$

      With a calculator, $\widehat{BDC}\approx143^\circ$, which is greater than $120^\circ$. By question 4) d), the best junction is town $D$, and the network is $DB+DC=2\sqrt{10}$ km long, that is, about **~6.32~ km**.
