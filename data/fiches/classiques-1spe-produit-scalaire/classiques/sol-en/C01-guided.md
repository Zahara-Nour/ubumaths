The cosine rule gives an angle from the three sides; we deduce its sine, and so the area. We then factorise the result.

1.
   a. By the cosine rule, $c^2=a^2+b^2-2ab\cos\gamma$. So:

      $$\begin{align*} \cos\gamma &= \dfrac{13^2+14^2-15^2}{2\times13\times14} \\ &= \dfrac{140}{364} \\ &= \dfrac{5}{13} \end{align*}$$

   b. We have $\cos^2\gamma+\sin^2\gamma=1$, so $\sin^2\gamma=1-\dfrac{25}{169}=\dfrac{144}{169}$. The angle $\gamma$ is between $0°$ and $180°$, so its sine is positive: $\sin\gamma=\dfrac{12}{13}$. Then:

      $$S=\dfrac{1}{2}\times13\times14\times\dfrac{12}{13}=84$$

      The area of the triangle is **~84~**.

2.
   a. From $c^2=a^2+b^2-2ab\cos\gamma$, we get **$\cos\gamma=\dfrac{a^2+b^2-c^2}{2ab}$**.
   b. $2S=ab\sin\gamma$. We square both sides, then use $\sin^2\gamma=1-\cos^2\gamma$:

      $$\begin{align*} 4S^2 &= a^2b^2\sin^2\gamma \\ &= a^2b^2-a^2b^2\cos^2\gamma \end{align*}$$

   c. By question 2) a), $ab\cos\gamma=\dfrac{a^2+b^2-c^2}{2}$. So:

      $$4S^2=a^2b^2-\dfrac{(a^2+b^2-c^2)^2}{4}$$

      Multiplying by ~4~, we get **$16S^2=4a^2b^2-(a^2+b^2-c^2)^2$**.

   d. Since ~4a^2b^2=(2ab)^2~, we factorise with $x^2-y^2=(x-y)(x+y)$. The two factors are:

      $$\begin{align*} 2ab-(a^2+b^2-c^2) &= c^2-(a^2-2ab+b^2) \\ &= c^2-(a-b)^2 \\ 2ab+(a^2+b^2-c^2) &= (a^2+2ab+b^2)-c^2 \\ &= (a+b)^2-c^2 \end{align*}$$

      So **$16S^2=\left((a+b)^2-c^2\right)\left(c^2-(a-b)^2\right)$**.

   e. Each factor is again a difference of two squares:

      $$\begin{align*} (a+b)^2-c^2 &= (a+b+c)(a+b-c) \\ c^2-(a-b)^2 &= (c+a-b)(c-a+b) \end{align*}$$

      So ~16S^2~ is indeed equal to **$(a+b+c)(a+b-c)(c+a-b)(c-a+b)$**.

3.
   a. We have ~a+b+c=2p~, so ~a+b-c=2p-2c=2(p-c)~. In the same way, **~c+a-b=2(p-b)~** and **~c-a+b=2(p-a)~**.
   b. We substitute into the result of question 2) e):

      $$\begin{align*} 16S^2 &= 2p\times2(p-c)\times2(p-b)\times2(p-a) \\ &= 16p(p-a)(p-b)(p-c) \end{align*}$$

      So $S^2=p(p-a)(p-b)(p-c)$ and, since ~S~ is positive, **$S=\sqrt{p(p-a)(p-b)(p-c)}$**.

   c. For ~13~, ~14~ and ~15~: ~p=21~ and we find again the area from question 1):

      $$S=\sqrt{21\times8\times7\times6}=\sqrt{7056}=84$$

      For ~7~, ~8~ and ~9~: ~p=12~ and

      $$S=\sqrt{12\times5\times4\times3}=\sqrt{720}=12\sqrt{5}$$

      The area is **$12\sqrt{5}$, about ~26.83~**.

4. We calculate the semi-perimeter, then apply the formula.

   ```python
   from math import sqrt

   def aire(a, b, c):
       p = (a + b + c) / 2
       return sqrt(p*(p-a)*(p-b)*(p-c))
   ```

5.
   a. Triangle ~ABC~ has sides ~130~, ~140~ and ~150~, so its semi-perimeter is ~210~. Triangle ~ACD~ has sides ~150~, ~40~ and ~130~, so its semi-perimeter is ~160~.

      $$\begin{align*} \sqrt{210\times80\times70\times60} &= 8400 \\ \sqrt{160\times10\times120\times30} &= 2400 \end{align*}$$

      The area of ~ABC~ is **~8400~ m²** and the area of ~ACD~ is **~2400~ m²**.

   b. ~8400+2400=10800~: the area of the field is **~10800~ m², that is ~1.08~ ha**.

6.
   a. The perimeter is ~16~ and ~a=6~, so **~b+c=16-6=10~**. Also ~p=8~, so:

      $$\begin{align*} S^2 &= 8(8-6)(8-b)(8-c) \\ &= 16\left(64-8(b+c)+bc\right) \\ &= 16(bc-16) \end{align*}$$

   b. ~c=10-b~, so **~bc=b(10-b)=-b^2+10b~**. This is a quadratic function of the variable ~b~, with a negative coefficient of ~b^2~. It is greatest for $b=-\dfrac{10}{2\times(-1)}=5$: the product is greatest for **~b=5~**, and it is then equal to ~25~.
   c. The area is greatest when ~S^2~ is greatest, so when ~bc~ is greatest: ~b=5~ and ~c=5~. This triangle with sides ~6~, ~5~ and ~5~ exists, because ~6<5+5~. Then ~S^2=16(25-16)=144~. **The triangle with the greatest area is the isosceles triangle with sides ~6~, ~5~ and ~5~; its area is ~12~.**
