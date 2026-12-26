We replace a region with a curved edge by rectangles. When widths are stretched and heights are shrunk by the same factor, areas do not change: everything comes from this.

1.
   a. The function $f$ is decreasing on $[1\,;2]$. On each interval, the rectangle under the curve therefore has as its height the value of $f$ at the right-hand edge, and the rectangle that goes above it has the value of $f$ at the left-hand edge. The width is $\dfrac{1}{4}$ and the $x$-coordinates are $1$, $\dfrac{5}{4}$, $\dfrac{6}{4}$, $\dfrac{7}{4}$ and $\dfrac{8}{4}$. The lower sum is:

      $$\begin{align*} \dfrac{1}{4}\left(\dfrac{4}{5}+\dfrac{4}{6}+\dfrac{4}{7}+\dfrac{4}{8}\right) &= \dfrac{1}{5}+\dfrac{1}{6}+\dfrac{1}{7}+\dfrac{1}{8} \\ &= \dfrac{533}{840}\approx0.6345 \end{align*}$$

      The upper sum is:

      $$\begin{align*} \dfrac{1}{4}\left(1+\dfrac{4}{5}+\dfrac{4}{6}+\dfrac{4}{7}\right) &= \dfrac{1}{4}+\dfrac{1}{5}+\dfrac{1}{6}+\dfrac{1}{7} \\ &= \dfrac{319}{420}\approx0.7595 \end{align*}$$

      We round the lower bound down and the upper bound up: **$0.634\leqslant A(1\,;2)\leqslant0.760$**.

   b. The width is $\dfrac{1}{n}$. The $x$-coordinates are $1+\dfrac{i}{n}=\dfrac{n+i}{n}$, for $i$ from $0$ to $n$. At each of them, $f$ is equal to $\dfrac{n}{n+i}$. A rectangle of this height has area $\dfrac{1}{n}\times\dfrac{n}{n+i}=\dfrac{1}{n+i}$.

      For the lower sum, we take the right-hand edges: $i$ goes from $1$ to $n$. For the upper sum, we take the left-hand edges: $i$ goes from $0$ to $n-1$. **We obtain the two formulas.**

   c. The two sums have the same terms, except the first one of $S_n$ and the last one of $s_n$:

      $$S_n-s_n=\dfrac{1}{n}-\dfrac{1}{2n}=\dfrac{1}{2n}$$

      We want $\dfrac{1}{2n}\leqslant0.001$, that is, $2n\geqslant1\,000$. **It is enough to take $n=500$.**

2.
   a. The first rectangle has area $\dfrac{q-p}{p}$. The second one has area:

      $$(kq-kp)\times\dfrac{1}{kp}=\dfrac{k(q-p)}{kp}=\dfrac{q-p}{p}$$

      **The two areas are equal**: the width is multiplied by $k$ and the height is divided by $k$. In the same way, with the heights $\dfrac{1}{q}$ and $\dfrac{1}{kq}$, both areas are equal to $\dfrac{q-p}{q}$.

   b. When we multiply by $k$ the $x$-coordinates that cut $[a\,;b]$, we obtain those that cut $[ka\,;kb]$. Each rectangle of the first figure therefore corresponds to a rectangle of the second one, with the same area by question a). **Adding them up, we find the same lower sum and the same upper sum.**

   c. As in question 1), the two sums have the same terms, except two: the tallest rectangle, with height $\dfrac{1}{a}$, and the shortest one, with height $\dfrac{1}{b}$. The width is $\dfrac{b-a}{n}$, so **the gap is $\dfrac{b-a}{n}\left(\dfrac{1}{a}-\dfrac{1}{b}\right)$**.

      The numbers $A(a\,;b)$ and $A(ka\,;kb)$ both lie between the lower sum and the upper sum. The absolute value of their difference is therefore less than or equal to this gap, and this holds for every $n$. But the gap tends to $0$ as $n$ tends to $+\infty$. The difference does not depend on $n$: it is zero. **So $A(ka\,;kb)=A(a\,;b)$.**

   d. We have $3=3\times1$ and $6=3\times2$. In the same way, $10=10\times1$ and $20=10\times2$. **The three areas are equal.** The third region is ten times wider than the first one, but ten times less high.

3.
   a. Splitting the interval at $x$, we get $A(1\,;xy)=A(1\,;x)+A(x\,;xy)$. We apply question 2) with $k=x$: $A(x\,;xy)=A(1\,;y)$. **So $L(xy)=L(x)+L(y)$.** If $x=1$ or $y=1$, the equality is still true, because $L(1)=0$.

      **When the $x$-coordinates are multiplied, the areas are added.**

   b. On $[1\,;2]$, the curve is above the line with equation $y=\dfrac{1}{2}$. The area $L(2)$ is therefore greater than or equal to that of a rectangle of width $1$ and height $\dfrac{1}{2}$: **$L(2)\geqslant\dfrac{1}{2}$**.

      By question a), $L(2^{n+1})=L(2^n\times2)=L(2^n)+L(2)$: we add $L(2)$ each time the exponent increases by $1$. Starting from $L(2^1)=L(2)$, we obtain step by step **$L(2^n)=n\,L(2)$**.

   c. We have $1\,024=2^{10}$, so $L(1\,024)=10L(2)\geqslant10\times\dfrac{1}{2}$. **So $L(1\,024)\geqslant5$.**

      More generally, $L(2^n)\geqslant\dfrac{n}{2}$, and $\dfrac{n}{2}$ tends to $+\infty$. **The area therefore becomes greater than any fixed number**, although the curve gets closer to the axis. But it grows very slowly: to be sure of passing $5$, we went as far as the $x$-coordinate $1\,024$.

4.
   a. The function $f$ is continuous and positive on $[a\,;b]$, and $\ln$ is an antiderivative of $f$ on $]0\,;+\infty[$. So:

      $$\begin{align*} A(a\,;b) &= \displaystyle\int_a^b\dfrac{1}{x}\,\mathrm{d}x=\left[\ln(x)\right]_a^b \\ &= \ln(b)-\ln(a)=\ln\left(\dfrac{b}{a}\right) \end{align*}$$

      **So $A(a\,;b)=\ln\left(\dfrac{b}{a}\right)$.** In particular, $L(x)=\ln(x)-\ln(1)$, so **$L(x)=\ln(x)$**. The equality of question 3) a) is the property of the logarithm: $\ln(xy)=\ln(x)+\ln(y)$.

   b. **$A(ka\,;kb)=\ln\left(\dfrac{kb}{ka}\right)=\ln\left(\dfrac{b}{a}\right)=A(a\,;b)$.**

   c. We solve $\ln(b)=1$. The only solution is **$b=\mathrm{e}\approx2.718$**. The number $\mathrm{e}$ is the $x$-coordinate at which the area, counted from $1$, reaches exactly $1$.

5.
   a. We have $16=2^4$. By question 2), the areas $A(1\,;2)$, $A(2\,;4)$, $A(4\,;8)$ and $A(8\,;16)$ are equal, because both $x$-coordinates are multiplied by $2$ each time. **We must cut at the $x$-coordinates $2$, $4$ and $8$.** Each part has area $\ln(2)$.

   b. We compare the two parts:

      $$\begin{align*} A(a\,;\sqrt{ab}) &= \ln(\sqrt{ab})-\ln(a) \\ &= \dfrac{\ln(a)+\ln(b)}{2}-\ln(a) \\ &= \dfrac{\ln(b)-\ln(a)}{2} \end{align*}$$

      This is half of $A(a\,;b)$. The other part is therefore also equal to one half. **The line with equation $x=\sqrt{ab}$ does cut the region into two parts of equal area.**

      Between $1$ and $100$, we cut at the $x$-coordinate $\sqrt{100}$, that is, **at the $x$-coordinate $10$**, very far from the midpoint of the interval, which is $50.5$. The region is much higher on the left.

6.
   a. Each time, we multiply the width by the height of the rectangle.

      - Rectangle 1: $1\times\dfrac{1}{2}=\dfrac{1}{2}=\dfrac{1}{1\times2}$.
      - Rectangle 2: $\dfrac{1}{2}\times\left(\dfrac{2}{3}-\dfrac{1}{2}\right)=\dfrac{1}{2}\times\dfrac{1}{6}=\dfrac{1}{12}=\dfrac{1}{3\times4}$.
      - Rectangle 3: $\dfrac{1}{4}\times\left(\dfrac{4}{5}-\dfrac{2}{3}\right)=\dfrac{1}{4}\times\dfrac{2}{15}=\dfrac{1}{30}=\dfrac{1}{5\times6}$.
      - Rectangle 4: $\dfrac{1}{4}\times\left(\dfrac{4}{7}-\dfrac{1}{2}\right)=\dfrac{1}{4}\times\dfrac{1}{14}=\dfrac{1}{56}=\dfrac{1}{7\times8}$.

      The sum is:

      $$\dfrac{420+70+28+15}{840}=\dfrac{533}{840}$$

      By question 1) a), $s_4=\dfrac{533}{840}$. **The sum of the four areas is indeed equal to $s_4$.**

   b. By question 4), $A(1\,;2)=\ln(2)$. By question 1), $s_n\leqslant\ln(2)\leqslant S_n$ and $S_n=s_n+\dfrac{1}{2n}$. We subtract $s_n$: **$0\leqslant\ln(2)-s_n\leqslant\dfrac{1}{2n}$**.

      As $n$ tends to $+\infty$, $\dfrac{1}{2n}$ tends to $0$. By the squeeze theorem, $\ln(2)-s_n$ tends to $0$. **So $s_n$ tends to $\ln(2)$**: Brouncker's rectangles end up filling the whole region.

   c. Term number $i$ is $\dfrac{1}{(2i-1)\times2i}$:

      ```python
      def brouncker(n):
          s = 0
          for i in range(1, n + 1):
              s = s + 1 / ((2*i - 1) * 2*i)
          return s
      ```

      For $n=1\,000$, we obtain about **$0.692897$**. By question b), the error is positive and less than or equal to $\dfrac{1}{2\,000}=0.0005$. **We are therefore sure that $0.6928<\ln(2)<0.6934$.** A calculator gives $\ln(2)\approx0.693147$.
