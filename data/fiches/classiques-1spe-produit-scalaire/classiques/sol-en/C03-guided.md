We make the point ~G~ appear in each vector with the triangle law: the sum $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}$, which is zero, then simplifies all the calculations.

1.
   a. By the triangle law, $\overrightarrow{GB}=\overrightarrow{GA}+\overrightarrow{AB}$ and $\overrightarrow{GC}=\overrightarrow{GA}+\overrightarrow{AC}$. So:

      $$\begin{align*} &\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC} \\ &= 3\overrightarrow{GA}+\overrightarrow{AB}+\overrightarrow{AC} \end{align*}$$

      This sum is zero if and only if $3\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{AC}$, that is **$\overrightarrow{AG}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)$**.

   b. The vector $\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)$ is known. Starting from the point ~A~, this vector leads to one and only one point: **the point ~G~ exists and is unique**.

2.
   a. $\overrightarrow{AB}+\overrightarrow{AC}=2\overrightarrow{AA'}+\overrightarrow{A'B}+\overrightarrow{A'C}$ by the triangle law. Since $A'$ is the midpoint of $[BC]$, $\overrightarrow{A'B}+\overrightarrow{A'C}=\vec{0}$. So **$\overrightarrow{AB}+\overrightarrow{AC}=2\overrightarrow{AA'}$**.
   b. We substitute into the result of question 1) a):

      $$\overrightarrow{AG}=\dfrac{1}{3}\times2\overrightarrow{AA'}=\dfrac{2}{3}\overrightarrow{AA'}$$

      **~G~ is on the median $[AA']$, two thirds of the way from the vertex ~A~.**

   c. The three vertices play the same role in the equality $\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}=\vec{0}$. The same calculation starting from ~B~, then from ~C~, shows that ~G~ is also on the two other medians, two thirds of the way from the vertex. **So the three medians meet at ~G~.**

3.
   a. $MA^2=\|\overrightarrow{MG}+\overrightarrow{GA}\|^2$. We expand: **$MA^2=MG^2+2\,\overrightarrow{MG}\cdot\overrightarrow{GA}+GA^2$**.
   b. In the same way, $MB^2=MG^2+2\,\overrightarrow{MG}\cdot\overrightarrow{GB}+GB^2$ and $MC^2=MG^2+2\,\overrightarrow{MG}\cdot\overrightarrow{GC}+GC^2$. When we add the three equalities, the double products can be grouped:

      $$2\,\overrightarrow{MG}\cdot\left(\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}\right)=2\,\overrightarrow{MG}\cdot\vec{0}=0$$

      What remains is **$MA^2+MB^2+MC^2=3MG^2+GA^2+GB^2+GC^2$**.

   c. ~GA^2+GB^2+GC^2~ does not depend on ~M~ and ~3MG^2>=0~, with equality only if ~M=G~. The sum is as small as possible **when ~M~ is at the centroid ~G~**.

4.
   a. $AB^2=\|\overrightarrow{GB}-\overrightarrow{GA}\|^2$. We expand: **$AB^2=GA^2+GB^2-2\,\overrightarrow{GA}\cdot\overrightarrow{GB}$**. In the same way:

      $$\begin{align*} BC^2 &= GB^2+GC^2-2\,\overrightarrow{GB}\cdot\overrightarrow{GC} \\ CA^2 &= GC^2+GA^2-2\,\overrightarrow{GC}\cdot\overrightarrow{GA} \end{align*}$$

   b. Expanding gives $\|\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}\|^2=GA^2+GB^2+GC^2+2s$. But this vector is zero, so its square is ~0~. Hence **~2s=-(GA^2+GB^2+GC^2)~**.
   c. We add the three equalities of question 4) a):

      $$\begin{align*} &AB^2+BC^2+CA^2 \\ &= 2(GA^2+GB^2+GC^2)-2s \\ &= 3(GA^2+GB^2+GC^2) \end{align*}$$

      We divide by ~3~:

      $$GA^2+GB^2+GC^2=\dfrac{1}{3}(AB^2+BC^2+CA^2)$$

5.
   a. The relay station must be placed at the centroid ~G~. Since ~A~ is the origin of the coordinate system, the equality $\overrightarrow{AG}=\dfrac{1}{3}\left(\overrightarrow{AB}+\overrightarrow{AC}\right)$ gives $G\left(\dfrac{6+0}{3}\,;\dfrac{0+9}{3}\right)$, that is **$G(2\,;3)$**. Then:

      $$\begin{align*} GA^2 &= 2^2+3^2=13 \\ GB^2 &= 4^2+3^2=25 \\ GC^2 &= 2^2+6^2=40 \end{align*}$$

      The sum is **~13+25+40=78~**. We find the same result with the sides: ~AB^2=36~, ~CA^2=81~, ~BC^2=36+81=117~ and $\dfrac{36+117+81}{3}=78$.

   b. By question 3) b), ~MA^2+MB^2+MC^2=3MG^2+78~. This sum is equal to ~90~ when ~3MG^2=12~, so ~MG^2=4~, that is ~MG=2~. The set is **the circle with centre ~G~ and radius ~2~** (~2~ km on the ground).
   c. For ~78~, we get ~3MG^2=0~: the set contains **only the point ~G~**. For ~60~, we get ~3MG^2=-18~, which is impossible: **there is no such point**.

   Be careful: we have minimised the sum of the **squares** of the distances. Minimising the sum of the distances is a different problem.
