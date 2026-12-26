In a table of powers, multiplying two terms comes down to adding their positions. The natural logarithm appears when the table becomes finer and finer.

1. We have $t_{n+1}=1.001\,t_n=t_n+0.001\,t_n$, so **$t_{n+1}=t_n+\dfrac{t_n}{1\,000}$**. Dividing by $1\,000$ means moving the decimal point three places: **each term is obtained by moving the decimal point and doing one addition**.

   The sequence $(t_n)$ is geometric, with common ratio ~1.001~ and first term ~1~: **$t_n=1.001^n$**.

   For ~2~, we compare the two neighbouring terms: $2-1.99901=0.00099$ and $2.00101-2=0.00101$. For ~3~: $3-2.99952=0.00048$ and $3.00252-3=0.00252$. **The positions we are looking for are ~693~ and $1\,099$.**

   For all natural numbers ~n~ and ~p~, we have $1.001^n\times1.001^p=1.001^{n+p}$: **the position of a product is the sum of the positions**. Here, $693+1\,099=1\,792$, and we read $t_{1792}\approx5.99607$.

   **We recover approximately $2\times3=6$.** The gap is about ~0.004~, and $\dfrac{0.004}{6}\approx0.0007$: the error is less than ~0.1~%. It comes from the fact that ~2~ and ~3~ are not exactly in the table.

2. For ~a>0~ and ~b>0~, we have $\ln(ab)=\ln(a)+\ln(b)$. We multiply by $\dfrac{h}{\ln(1+h)}$: **$L_h(ab)=L_h(a)+L_h(b)$**.

   We have $L_h(2)=\dfrac{h\ln(2)}{\ln(1+h)}$. The calculator gives:

   | $h$ | $L_h(2)$ |
   | --- | --- |
   | $0.1$ | $0.7273$ |
   | $0.01$ | $0.6966$ |
   | $0.001$ | $0.6935$ |

   For the limit, we write $L_h(x)$ differently:

   $$L_h(x)=\dfrac{h\ln(x)}{\ln(1+h)}=\dfrac{\ln(x)}{\frac{\ln(1+h)}{h}}$$

   Now $\ln(1)=0$, so:

   $$\dfrac{\ln(1+h)}{h}=\dfrac{\ln(1+h)-\ln(1)}{h}$$

   This is the rate of change of $\ln$ between ~1~ and ~1+h~. As ~h~ tends to ~0~, it tends to the derivative of $\ln$ at ~1~, that is $\dfrac{1}{1}=1$. So **$L_h(x)$ tends to $\ln(x)$ as ~h~ tends to ~0~**.

   For ~x=2~, the limit is $\ln(2)\approx0.6931$, as the table suggested. **So the natural logarithm of ~x~ is the “position” of ~x~, multiplied by ~h~, in an infinitely fine table.**

3.
   a. We write $N(x)=10^7\left(\ln(10^7)-\ln(x)\right)$. Thus:

      $$N'(x)=-\dfrac{10^7}{x}$$

      This number is strictly negative: **~N~ is strictly decreasing on $]0\,;10^7]$**. As ~x~ tends to ~0~, $\ln(x)$ tends to $-\infty$, so **$N(x)$ tends to $+\infty$**. Finally, $N(10^7)=10^7\ln(1)$, so **$N(10^7)=0$**.

   b. We calculate the difference:

      $$\begin{align*} N(a)-N(b) &= 10^7\left(\ln(b)-\ln(a)\right) \\ &= -10^7\ln\left(\dfrac{a}{b}\right) \end{align*}$$

      Similarly, $N(c)-N(d)=-10^7\ln\left(\dfrac{c}{d}\right)$. So the two differences are equal if and only if $\ln\left(\dfrac{a}{b}\right)=\ln\left(\dfrac{c}{d}\right)$. Since $\ln$ is strictly increasing, this is equivalent to $\dfrac{a}{b}=\dfrac{c}{d}$. **The equivalence is proved**: a proportion between numbers becomes an equality between differences.

   c. The second derivative of $\ln$ is $x\mapsto-\dfrac{1}{x^2}$, which is strictly negative: $\ln$ is concave on $]0\,;+\infty[$. So its curve is below its tangents. At the point with ~x~-coordinate ~1~, the tangent has gradient ~1~ and passes through $(1\,;0)$: its equation is ~y=x-1~. So **$\ln(X)\leqslant X-1$ for every ~X>0~**.

      Take $X=\dfrac{9\,999\,999}{10^7}$. Then $\ln(X)=-\dfrac{N(9\,999\,999)}{10^7}$ and $X-1=-\dfrac{1}{10^7}$. The inequality becomes:

      $$-\dfrac{N(9\,999\,999)}{10^7}\leqslant-\dfrac{1}{10^7}$$

      We multiply by $-10^7$, which is negative: **$N(9\,999\,999)\geqslant1$**.

      Take $X=\dfrac{10^7}{9\,999\,999}$. Then $\ln(X)=\dfrac{N(9\,999\,999)}{10^7}$ and $X-1=\dfrac{1}{9\,999\,999}$. We multiply by $10^7$: **$N(9\,999\,999)\leqslant\dfrac{10^7}{9\,999\,999}$**.

      This upper bound is about $1.0000001$: the two bounds are very close. **It is with these bounds that Napier began his table.**

4. We have $\left(\sqrt{2}\right)^2=2$, so $2\ln(\sqrt{2})=\ln(2)$. Thus $\ln(\sqrt{2})=\dfrac{\ln(2)}{2}\approx0.346575$.

   This number is between ~0.34359~ and ~0.35066~, so $\ln(1.41)<\ln(\sqrt{2})<\ln(1.42)$. Since $\ln$ is strictly increasing, **$1.41<\sqrt{2}<1.42$**.

   The chord joins the points $(1.41\,;0.34359)$ and $(1.42\,;0.35066)$. When the first coordinate increases by ~0.01~, the second increases by $0.35066-0.34359=0.00707$. To reach the second coordinate ~0.346575~, it must increase by $0.346575-0.34359=0.002985$. By proportionality, the first coordinate is:

   $$1.41+0.01\times\dfrac{0.002985}{0.00707}\approx1.4142$$

   **We obtain $\sqrt{2}\approx1.4142$.** With a table, a square root becomes a division by ~2~.

5. Let ~f~ be a suitable function. With ~x=1~ and ~y=1~, we obtain ~f(1)=f(1)+f(1)~, so ~f(1)=0~.

   Let ~y>0~ be fixed. The derivative of $x\mapsto f(xy)$ is $x\mapsto y\,f'(xy)$: the variable ~x~ is multiplied by the constant ~y~. But ~f(xy)=f(x)+f(y)~, where ~f(y)~ is a constant: the derivative is also $x\mapsto f'(x)$. So $y\,f'(xy)=f'(x)$ for every ~x>0~.

   Let ~k=f'(1)~. For ~x=1~, we obtain $y\,f'(y)=k$, so $f'(y)=\dfrac{k}{y}$. This is true for every ~y>0~.

   We compare ~f~ with $k\ln$: let $g(x)=f(x)-k\ln(x)$ for ~x>0~. Then:

   $$g'(x)=f'(x)-\dfrac{k}{x}=\dfrac{k}{x}-\dfrac{k}{x}=0$$

   The derivative of ~g~ is zero on the interval $]0\,;+\infty[$: ~g~ is constant. Now $g(1)=f(1)-k\ln(1)=0$. So ~g(x)=0~ for every ~x>0~, that is $f(x)=k\ln(x)$.

   Conversely, let ~k~ be a real number. The function $x\mapsto k\ln(x)$ is differentiable on $]0\,;+\infty[$ and $k\ln(xy)=k\ln(x)+k\ln(y)$: it is suitable.

   **The functions we are looking for are the functions $x\mapsto k\ln(x)$, with ~k~ real. So, up to a factor, there is only one logarithm.**
