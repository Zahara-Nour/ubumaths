We write the area of the same triangle in three ways: the three expressions are equal, and they give the sine rule.

1. The area of the triangle is $S=\dfrac{1}{2}bc\sin\alpha=\dfrac{1}{2}ca\sin\beta=\dfrac{1}{2}ab\sin\gamma$. We multiply by ~2~ and divide by ~abc~, which is not zero:

   $$\dfrac{\sin\alpha}{a}=\dfrac{\sin\beta}{b}=\dfrac{\sin\gamma}{c}$$

   The angles of a triangle are strictly between $0°$ and $180°$, so their sines are not zero. We take the reciprocals: **$\dfrac{a}{\sin\alpha}=\dfrac{b}{\sin\beta}=\dfrac{c}{\sin\gamma}$**.

2. We calculate ~BC~, then ~BD~, then ~AD~. In triangle ~ABC~, the angle at ~C~ is $180°-58°-71°=51°$. In triangle ~BCD~, the angle at ~D~ is $180°-64°-67°=49°$. The sine rule in these two triangles gives:

   $$\begin{align*} BC &= \dfrac{10\sin58°}{\sin51°}\approx10.91 \\ BD &= \dfrac{BC\sin67°}{\sin49°}\approx13.31 \end{align*}$$

   ~A~ and ~D~ are on opposite sides of the line $(BC)$, so the angle at ~B~ in triangle ~ABD~ is $71°+64°=135°$. With the unrounded values, the cosine rule gives:

   $$\begin{align*} AD^2 &= AB^2+BD^2-2\,AB\times BD\cos135° \\ &\approx 465.37 \end{align*}$$

   **The distance ~AD~ is about ~21.57~ km.**

3. We look for ~c~ with the cosine rule: $a^2=b^2+c^2-2bc\cos30°$, so $25=64+c^2-8\sqrt{3}\,c$, that is $c^2-8\sqrt{3}\,c+39=0$. The discriminant is ~192-156=36~. The solutions are:

   $$\begin{align*} \dfrac{8\sqrt{3}-6}{2} &= 4\sqrt{3}-3\approx3.93 \\ \dfrac{8\sqrt{3}+6}{2} &= 4\sqrt{3}+3\approx9.93 \end{align*}$$

   They are both positive. For each one, the triangle constructed with $\alpha=30°$, ~AC=8~ and ~AB=c~ does satisfy ~BC=5~: **there are two triangles**. By the sine rule:

   $$\sin\beta=\dfrac{8\sin30°}{5}=0.8$$

   Since $\sin(180°-x)=\sin x$, we have $\beta\approx53.1°$ or $\beta\approx126.9°$, and so $\gamma\approx96.9°$ or $\gamma\approx23.1°$. Now $c=\dfrac{5}{\sin30°}\sin\gamma=10\sin\gamma$, which gives $c\approx9.93$ in the first case and $c\approx3.93$ in the second. Hence **$c=4\sqrt{3}+3$ with $\beta\approx53.1°$, or $c=4\sqrt{3}-3$ with $\beta\approx126.9°$**.

4. ~O~ is on the perpendicular bisector of $[BC]$, so its ~x~-coordinate is $\dfrac{a}{2}$. Let ~y~ be its ~y~-coordinate. Then $OB^2=\dfrac{a^2}{4}+y^2$ and, since $\cos^2\beta+\sin^2\beta=1$:

   $$\begin{align*} OA^2 &= \left(c\cos\beta-\dfrac{a}{2}\right)^2+(c\sin\beta-y)^2 \\ &= c^2-ac\cos\beta+\dfrac{a^2}{4} \\ &\ \ \ -2cy\sin\beta+y^2 \end{align*}$$

   The equality ~OA^2=OB^2~ gives $c^2-ac\cos\beta=2cy\sin\beta$. We divide by $2c\sin\beta$, which is not zero: $y=\dfrac{c-a\cos\beta}{2\sin\beta}$. Then:

   $$\begin{align*} R^2 &= \dfrac{a^2}{4}+\dfrac{(c-a\cos\beta)^2}{4\sin^2\beta} \\ &= \dfrac{a^2+c^2-2ac\cos\beta}{4\sin^2\beta} \\ &= \dfrac{b^2}{4\sin^2\beta} \end{align*}$$

   We used $a^2\sin^2\beta+a^2\cos^2\beta=a^2$ in the second line, then the cosine rule in the third. The numbers ~R~, ~b~ and $\sin\beta$ are positive, so $R=\dfrac{b}{2\sin\beta}$, that is **$\dfrac{b}{\sin\beta}=2R$**: the three ratios of the sine rule are equal to the diameter of the circumscribed circle.
