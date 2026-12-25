We make the point ~G~ appear in each vector with the triangle law of vector addition: the sum $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}$, which is zero, then simplifies all the calculations.

1. By the triangle law:

   $$\begin{align*} &\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC} \\ &= 3\overrightarrow{GA}+\overrightarrow{AB}+\overrightarrow{AC} \end{align*}$$

   This sum is zero if and only if $\overrightarrow{AG}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)$. This vector is known, so **the point ~G~ exists and is unique**.

   Let $A'$ be the midpoint of $[BC]$. We have $\overrightarrow{A'B}+\overrightarrow{A'C}=\vec{0}$, so $\overrightarrow{AB}+\overrightarrow{AC}=2\overrightarrow{AA'}$ and:

   $$\overrightarrow{AG}=\dfrac{2}{3}\overrightarrow{AA'}$$

   So ~G~ is on the median from ~A~. The three vertices play the same role in the equality that defines ~G~: the same calculation starting from ~B~, then from ~C~, shows that ~G~ is also on the two other medians. **The three medians meet at ~G~, which is two thirds of the way along each of them from the vertex.**

2. We write $\overrightarrow{MA}=\overrightarrow{MG}+\overrightarrow{GA}$ and expand $\|\overrightarrow{MG}+\overrightarrow{GA}\|^2$:

   $$MA^2=MG^2+2\,\overrightarrow{MG}\cdot\overrightarrow{GA}+GA^2$$

   We do the same for ~MB^2~ and ~MC^2~, then add. The double products can be grouped:

   $$2\,\overrightarrow{MG}\cdot\left(\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}\right)=2\,\overrightarrow{MG}\cdot\vec{0}=0$$

   What remains is **$MA^2+MB^2+MC^2=3MG^2+GA^2+GB^2+GC^2$**. Only ~3MG^2~ depends on ~M~; this number is positive or zero, and it is zero only if ~M=G~. The sum is as small as possible **when ~M~ is at ~G~**.

3. Since $\overrightarrow{AB}=\overrightarrow{GB}-\overrightarrow{GA}$, we have $AB^2=GA^2+GB^2-2\,\overrightarrow{GA}\cdot\overrightarrow{GB}$, and similarly for ~BC^2~ and ~CA^2~. Let $s=\overrightarrow{GA}\cdot\overrightarrow{GB}+\overrightarrow{GB}\cdot\overrightarrow{GC}+\overrightarrow{GC}\cdot\overrightarrow{GA}$. Adding gives:

   $$\begin{align*} &AB^2+BC^2+CA^2 \\ &= 2(GA^2+GB^2+GC^2)-2s \end{align*}$$

   On the other hand, $\|\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}\|^2=GA^2+GB^2+GC^2+2s$. This vector is zero, so ~-2s=GA^2+GB^2+GC^2~. Hence ~AB^2+BC^2+CA^2=3(GA^2+GB^2+GC^2)~, and so:

   $$GA^2+GB^2+GC^2=\dfrac{1}{3}(AB^2+BC^2+CA^2)$$

4. The relay station must be placed at the centroid. ~A~ is the origin of the coordinate system and $\overrightarrow{AG}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)$, so **$G(2\,;3)$**. Also ~AB^2=36~, ~CA^2=81~ and ~BC^2=36+81=117~, so by question 3):

   $$GA^2+GB^2+GC^2=\dfrac{36+117+81}{3}=78$$

   By question 2), ~MA^2+MB^2+MC^2=3MG^2+78~.

   - The sum is equal to ~90~ when ~3MG^2=12~, that is ~MG=2~: the points ~M~ form **the circle with centre ~G~ and radius ~2~**.
   - It is equal to ~78~ when ~MG=0~: **only the point ~G~** works.
   - It is equal to ~60~ when ~3MG^2=-18~, which is impossible: **there is no such point**.

   Be careful: we have minimised the sum of the **squares** of the distances. Minimising the sum of the distances is a different problem.
