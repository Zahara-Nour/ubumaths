We replace a region with a curved edge by rectangles. When widths are stretched and heights are shrunk by the same factor, areas do not change: everything comes from this.

1. The width of each rectangle is $\dfrac{1}{n}$. The $x$-coordinates are $1+\dfrac{i}{n}=\dfrac{n+i}{n}$, for $i$ from $0$ to $n$. At each of them, $f$ is equal to $\dfrac{n}{n+i}$: a rectangle of this height has area $\dfrac{1}{n+i}$.

   The function $f$ is decreasing. The rectangles under the curve therefore have as their height the value of $f$ at the right-hand edge, and the others have the value at the left-hand edge. Let $s_n$ be the lower sum and $S_n$ the upper sum:

   $$\begin{align*} s_n &= \dfrac{1}{n+1}+\dfrac{1}{n+2}+\ldots+\dfrac{1}{2n} \\ S_n &= \dfrac{1}{n}+\dfrac{1}{n+1}+\ldots+\dfrac{1}{2n-1} \end{align*}$$

   The terms are the same, except the first one of $S_n$ and the last one of $s_n$. **The gap is therefore $\dfrac{1}{n}-\dfrac{1}{2n}=\dfrac{1}{2n}$.**

   For $n=4$, $s_4=\dfrac{533}{840}\approx0.6345$ and $S_4=\dfrac{319}{420}\approx0.7595$. **So $0.634\leqslant A(1\,;2)\leqslant0.760$.**

   We want $\dfrac{1}{2n}\leqslant0.001$. **It is enough to take $n=500$.**

2. We multiply by $k$ the $x$-coordinates that cut $[a\,;b]$: we obtain those that cut $[ka\,;kb]$. A rectangle with base $[p\,;q]$ and height $\dfrac{1}{p}$ corresponds to a rectangle with base $[kp\,;kq]$ and height $\dfrac{1}{kp}$, whose area is:

   $$(kq-kp)\times\dfrac{1}{kp}=\dfrac{q-p}{p}$$

   This is also the area of the first rectangle. The calculation is the same with the heights $\dfrac{1}{q}$ and $\dfrac{1}{kq}$. **The rectangles of the two figures therefore have the same areas, pair by pair.**

   So $A(a\,;b)$ and $A(ka\,;kb)$ lie between the same lower sum and the same upper sum. As in question 1), the gap between these sums is the difference between the tallest rectangle and the shortest one:

   $$\dfrac{b-a}{n}\left(\dfrac{1}{a}-\dfrac{1}{b}\right)$$

   It tends to $0$ as $n$ tends to $+\infty$. The difference between $A(a\,;b)$ and $A(ka\,;kb)$ does not depend on $n$ and its absolute value stays less than or equal to this gap: it is zero. **So $A(ka\,;kb)=A(a\,;b)$.**

3. Splitting the interval at $x$, we get $A(1\,;xy)=A(1\,;x)+A(x\,;xy)$. Question 2), with $k=x$, gives $A(x\,;xy)=A(1\,;y)$. **So $L(xy)=L(x)+L(y)$.** This is still true if $x=1$ or $y=1$, because $L(1)=0$. When the $x$-coordinates are multiplied, the areas are added.

   In particular, $L(2^{n+1})=L(2^n)+L(2)$. Step by step, $L(2^n)=n\,L(2)$. But, on $[1\,;2]$, the curve is above the line with equation $y=\dfrac{1}{2}$: $L(2)$ is greater than or equal to the area of a rectangle of width $1$ and height $\dfrac{1}{2}$. **So $L(2^n)\geqslant\dfrac{n}{2}$.**

   We want $L(x)>1\,000$. It is enough to take $x=2^n$ with $\dfrac{n}{2}>1\,000$, for example $x=2^{2001}$. **Yes, the area becomes greater than $1\,000$, and even greater than any fixed number**, although the curve gets closer to the $x$-axis.

4.
   a. The function $f$ is continuous and positive on $[a\,;b]$, and $\ln$ is an antiderivative of $f$ on $]0\,;+\infty[$. So:

      $$\begin{align*} A(a\,;b) &= \displaystyle\int_a^b\dfrac{1}{x}\,\mathrm{d}x=\left[\ln(x)\right]_a^b \\ &= \ln(b)-\ln(a)=\ln\left(\dfrac{b}{a}\right) \end{align*}$$

      **So $A(a\,;b)=\ln\left(\dfrac{b}{a}\right)$ and $L(x)=\ln(x)$.** We find the property again: $\ln\left(\dfrac{kb}{ka}\right)=\ln\left(\dfrac{b}{a}\right)$.

      The equality $A(1\,;b)=1$ can be written $\ln(b)=1$. **The only solution is $b=\mathrm{e}$.**

   b. We have $16=2^4$. By question 2), $A(1\,;2)=A(2\,;4)=A(4\,;8)=A(8\,;16)$. **We must cut at the $x$-coordinates $2$, $4$ and $8$.** Each part has area $\ln(2)$.

   c. We look for $c$ between $a$ and $b$ such that $A(a\,;c)=A(c\,;b)$:

      $$\begin{align*} \ln\left(\dfrac{c}{a}\right)=\ln\left(\dfrac{b}{c}\right) &\iff \dfrac{c}{a}=\dfrac{b}{c} \\ &\iff c^2=ab \end{align*}$$

      As $c>0$, **we must cut at the $x$-coordinate $\sqrt{ab}$**. Between $1$ and $100$, we cut at the $x$-coordinate **$10$**. The midpoint of the interval is $50.5$: we cut much further to the left, where the curve is high.
