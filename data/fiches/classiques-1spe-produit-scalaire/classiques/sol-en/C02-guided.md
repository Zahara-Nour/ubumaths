We write the area of the same triangle in three ways: the three expressions are equal, and they give the sine rule.

1.
   a. Starting from the angles $\alpha$ and $\beta$, we get **$S=\dfrac{1}{2}bc\sin\alpha$** and **$S=\dfrac{1}{2}ca\sin\beta$**.
   b. So $bc\sin\alpha=ca\sin\beta=ab\sin\gamma$. We divide these three numbers by ~abc~, which is not zero:

      $$\dfrac{\sin\alpha}{a}=\dfrac{\sin\beta}{b}=\dfrac{\sin\gamma}{c}$$

      The angles of a triangle are strictly between $0°$ and $180°$, so their sines are not zero. We can take the reciprocals: **$\dfrac{a}{\sin\alpha}=\dfrac{b}{\sin\beta}=\dfrac{c}{\sin\gamma}$**.

2.
   a. The angles of triangle ~ABC~ add up to $180°$, so the angle at ~C~ is $180°-58°-71°=51°$. By the sine rule:

      $$\dfrac{BC}{\sin58°}=\dfrac{AC}{\sin71°}=\dfrac{10}{\sin51°}$$

      We deduce the two lengths:

      $$\begin{align*} BC &= \dfrac{10\sin58°}{\sin51°}\approx10.91 \\ AC &= \dfrac{10\sin71°}{\sin51°}\approx12.17 \end{align*}$$

      **~BC~ is about ~10.91~ km and ~AC~ is about ~12.17~ km.**

   b. In triangle ~BCD~, the angle at ~D~ is $180°-64°-67°=49°$. The side $[BD]$ is opposite the $67°$ angle and the side $[BC]$ is opposite the $49°$ angle, so:

      $$BD=\dfrac{BC\sin67°}{\sin49°}\approx13.31$$

      **~BD~ is about ~13.31~ km.**

   c. ~A~ and ~D~ are on opposite sides of the line $(BC)$, so the angle at ~B~ in triangle ~ABD~ is $71°+64°=135°$. The cosine rule in this triangle gives:

      $$\begin{align*} AD^2 &= AB^2+BD^2-2\,AB\times BD\cos135° \\ &\approx 465.37 \end{align*}$$

      **The distance ~AD~ is about ~21.57~ km.** Only one length was measured on the ground.

3.
   a. By the sine rule, $\dfrac{8}{\sin\beta}=\dfrac{5}{\sin30°}$. So:

      $$\sin\beta=\dfrac{8\sin30°}{5}=\dfrac{4}{5}=0.8$$

      The calculator gives an angle of about $53.1°$. Since $\sin(180°-x)=\sin x$, the angle $\beta$ can also be obtuse: **$\beta\approx53.1°$ or $\beta\approx126.9°$**.

   b. $a^2=b^2+c^2-2bc\cos\alpha$, with $\cos30°=\dfrac{\sqrt{3}}{2}$. So $25=64+c^2-8\sqrt{3}\,c$, that is **$c^2-8\sqrt{3}\,c+39=0$**. Its discriminant is $(8\sqrt{3})^2-4\times39=192-156=36$. The solutions are:

      $$\begin{align*} \dfrac{8\sqrt{3}-6}{2} &= 4\sqrt{3}-3\approx3.93 \\ \dfrac{8\sqrt{3}+6}{2} &= 4\sqrt{3}+3\approx9.93 \end{align*}$$

   c. Both solutions are positive. For each one, we can construct a triangle with $\alpha=30°$, ~AC=8~ and ~AB=c~; the previous calculation shows that then ~BC^2=25~, so ~BC=5~. **There are two triangles**, one for each value of $\beta$. For $\beta\approx53.1°$, we have $\gamma\approx96.9°$ and $c=10\sin\gamma\approx9.93$; for $\beta\approx126.9°$, we have $\gamma\approx23.1°$ and $c\approx3.93$. So knowing one angle and two sides is not always enough to know the triangle.

4.
   a. ~O~ is at the same distance from ~B~ and ~C~: it is on the perpendicular bisector of $[BC]$. Since ~B~ is the origin and $C(a\,;0)$, this perpendicular bisector is the set of points with ~x~-coordinate $\dfrac{a}{2}$. So **$O\left(\dfrac{a}{2}\,;y\right)$**.
   b. We expand ~OA^2~, using $\cos^2\beta+\sin^2\beta=1$:

      $$\begin{align*} OA^2 &= \left(c\cos\beta-\dfrac{a}{2}\right)^2+(c\sin\beta-y)^2 \\ &= c^2-ac\cos\beta+\dfrac{a^2}{4} \\ &\ \ \ -2cy\sin\beta+y^2 \end{align*}$$

      Now $OB^2=\dfrac{a^2}{4}+y^2$. So the equality ~OA^2=OB^2~ gives $c^2-ac\cos\beta-2cy\sin\beta=0$. We divide by ~c~, which is not zero: $c-a\cos\beta=2y\sin\beta$. Since $\sin\beta$ is not zero, **$y=\dfrac{c-a\cos\beta}{2\sin\beta}$**.

   c. ~R^2=OB^2~, so:

      $$\begin{align*} R^2 &= \dfrac{a^2}{4}+\dfrac{(c-a\cos\beta)^2}{4\sin^2\beta} \\ &= \dfrac{a^2\sin^2\beta+(c-a\cos\beta)^2}{4\sin^2\beta} \end{align*}$$

      The numerator is equal to $a^2\sin^2\beta+c^2-2ac\cos\beta+a^2\cos^2\beta$, that is $a^2+c^2-2ac\cos\beta$. So **$R^2=\dfrac{a^2+c^2-2ac\cos\beta}{4\sin^2\beta}$**.

   d. By the cosine rule, the numerator is equal to ~b^2~. So $R^2=\dfrac{b^2}{4\sin^2\beta}$. The numbers ~R~, ~b~ and $\sin\beta$ are positive, so $R=\dfrac{b}{2\sin\beta}$ and **$\dfrac{b}{\sin\beta}=2R$**. The three ratios of the sine rule are equal to the **diameter of the circumscribed circle**.
