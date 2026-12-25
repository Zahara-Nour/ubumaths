The cosine rule gives an angle from the three sides; we deduce its sine, and so the area. We then factorise the result.

1. By the cosine rule, $c^2=a^2+b^2-2ab\cos\gamma$. So:

   $$\begin{align*} \cos\gamma &= \dfrac{13^2+14^2-15^2}{2\times13\times14} \\ &= \dfrac{140}{364} \\ &= \dfrac{5}{13} \end{align*}$$

   Then $\sin^2\gamma=1-\dfrac{25}{169}=\dfrac{144}{169}$. The angle $\gamma$ is between $0°$ and $180°$, so its sine is positive: $\sin\gamma=\dfrac{12}{13}$. We get:

   $$S=\dfrac{1}{2}\times13\times14\times\dfrac{12}{13}=84$$

   The area of the triangle is **~84~**.

2. In any triangle, the cosine rule gives $2ab\cos\gamma=a^2+b^2-c^2$. Also $4S=2ab\sin\gamma$ and $\sin^2\gamma=1-\cos^2\gamma$. So:

   $$\begin{align*} 16S^2 &= 4a^2b^2-4a^2b^2\cos^2\gamma \\ &= (2ab)^2-(a^2+b^2-c^2)^2 \end{align*}$$

   This is a difference of two squares. Its two factors are:

   $$\begin{align*} 2ab+(a^2+b^2-c^2) &= (a+b)^2-c^2 \\ 2ab-(a^2+b^2-c^2) &= c^2-(a-b)^2 \end{align*}$$

   Each of them is again a difference of two squares:

   $$\begin{align*} (a+b)^2-c^2 &= (a+b+c)(a+b-c) \\ c^2-(a-b)^2 &= (c+a-b)(c-a+b) \end{align*}$$

   Now ~a+b+c=2p~, so ~a+b-c=2(p-c)~, ~c+a-b=2(p-b)~ and ~c-a+b=2(p-a)~. Hence:

   $$\begin{align*} 16S^2 &= 2p\times2(p-c)\times2(p-b)\times2(p-a) \\ &= 16p(p-a)(p-b)(p-c) \end{align*}$$

   Since ~S~ is positive, **$S=\sqrt{p(p-a)(p-b)(p-c)}$**.

3. We apply the formula to the two triangles formed by the diagonal. The sides of ~ABC~ are ~130~, ~140~ and ~150~: its semi-perimeter is ~210~. The sides of ~ACD~ are ~150~, ~40~ and ~130~: its semi-perimeter is ~160~.

   $$\begin{align*} \sqrt{210\times80\times70\times60} &= 8400 \\ \sqrt{160\times10\times120\times30} &= 2400 \end{align*}$$

   ~8400+2400=10800~: the area of the field is ~10800~ m², that is **~1.08~ ha**.

4. We take ~a=6~. Then ~p=8~ and ~b+c=10~. Heron's formula gives:

   $$\begin{align*} S^2 &= 8(8-6)(8-b)(8-c) \\ &= 16\left(64-8(b+c)+bc\right) \\ &= 16(bc-16) \end{align*}$$

   So the area is greatest when ~bc~ is greatest. Now ~bc=b(10-b)=-b^2+10b~: this quadratic function of the variable ~b~ is greatest for $b=-\dfrac{10}{2\times(-1)}=5$. Then ~c=5~; the triangle with sides ~6~, ~5~ and ~5~ exists, because ~6<5+5~, and ~S^2=16(25-16)=144~.

   **The triangle with the greatest area is the isosceles triangle with sides ~6~, ~5~ and ~5~; its area is ~12~.**
