In a table of powers, multiplying two terms comes down to adding their positions. The natural logarithm appears when the table becomes finer and finer.

1.
   a. The position of ~16~ is ~4~, that of ~64~ is ~6~. The sum is ~4+6=10~, and ~10~ is the position of $1\,024$. We check: **$16\times64=1\,024$**.
   b. For all natural numbers ~n~ and ~p~, **$2^n\times2^p=2^{n+p}$**: the position of a product is the sum of the positions.
   c. For a quotient, we subtract the positions. The position of ~512~ is ~9~, that of ~32~ is ~5~. Now ~9-5=4~, and ~4~ is the position of ~16~. So **$512\div32=16$**.
   d. **No: ~3~ and ~5~ are not in the table.** The powers of ~2~ are too far apart: most numbers are missing.

2.
   a. We have $t_{n+1}=1.001\,t_n=t_n+0.001\,t_n$, so **$t_{n+1}=t_n+\dfrac{t_n}{1\,000}$**. Dividing by $1\,000$ means moving the decimal point three places. **So each term is obtained by moving the decimal point and doing one addition.**

      The sequence $(t_n)$ is geometric, with common ratio ~1.001~ and first term ~1~: **$t_n=1.001^n$**.

   b. The function $\ln$ is strictly increasing and the numbers are strictly positive. So:

      $$\begin{align*} t_n\geqslant2 &\iff \ln(1.001^n)\geqslant\ln(2) \\ &\iff n\ln(1.001)\geqslant\ln(2) \\ &\iff n\geqslant\dfrac{\ln(2)}{\ln(1.001)} \end{align*}$$

      We divided by $\ln(1.001)$, which is strictly positive because ~1.001>1~: the direction of the inequality does not change. The calculator gives $\dfrac{\ln(2)}{\ln(1.001)}\approx693.49$. **The smallest suitable integer is ~694~.**

   c. For ~2~, we compare the two neighbouring terms: $2-1.99901=0.00099$ and $2.00101-2=0.00101$. The closest one is in position **~693~**. For ~3~: $3-2.99952=0.00048$ and $3.00252-3=0.00252$. The closest one is in position **$1\,099$**.

      The sum of the positions is $693+1\,099=1\,792$. We read $t_{1792}\approx5.99607$: **we recover approximately $2\times3=6$**. The gap is about ~0.004~, and $\dfrac{0.004}{6}\approx0.0007$: **the error is less than ~0.1~%**.

3.
   a. We calculate:

      $$R_h\left((1+h)^n\right)=\dfrac{n\ln(1+h)}{\ln(1+h)}=n$$

      **The position of $(1+h)^n$ is indeed ~n~.** For ~a>0~ and ~b>0~, we have $\ln(ab)=\ln(a)+\ln(b)$. We divide by $\ln(1+h)$: **$R_h(ab)=R_h(a)+R_h(b)$**.

   b. We have $L_h(2)=\dfrac{h\ln(2)}{\ln(1+h)}$. The calculator gives:

      | $h$ | $L_h(2)$ |
      | --- | --- |
      | $0.1$ | $0.7273$ |
      | $0.01$ | $0.6966$ |
      | $0.001$ | $0.6935$ |

   c. Since $\ln(1)=0$, we can write:

      $$\dfrac{\ln(1+h)}{h}=\dfrac{\ln(1+h)-\ln(1)}{h}$$

      This is the rate of change of $\ln$ between ~1~ and ~1+h~. As ~h~ tends to ~0~, it tends to the derivative of $\ln$ at ~1~, that is $\dfrac{1}{1}=1$. **The limit of $\dfrac{\ln(1+h)}{h}$ is ~1~.**

      For ~x>0~, we divide $\ln(x)$ by this quotient:

      $$L_h(x)=\dfrac{h\ln(x)}{\ln(1+h)}=\dfrac{\ln(x)}{\frac{\ln(1+h)}{h}}$$

      So **$L_h(x)$ tends to $\ln(x)$ as ~h~ tends to ~0~**. In particular, **$L_h(2)$ tends to $\ln(2)\approx0.6931$**, as the table suggested.

      **So the natural logarithm of ~x~ is the “position” of ~x~, multiplied by ~h~, in an infinitely fine table.**

4.
   a. We have $N(10^7)=10^7\ln(1)$, so **$N(10^7)=0$**. To study ~N~, we write $N(x)=10^7\left(\ln(10^7)-\ln(x)\right)$. Thus:

      $$N'(x)=-\dfrac{10^7}{x}$$

      This number is strictly negative: **~N~ is strictly decreasing on $]0\,;10^7]$**.

      As ~x~ tends to ~0~, $\ln(x)$ tends to $-\infty$. So **$N(x)$ tends to $+\infty$**. Unlike $\ln$, this logarithm decreases when the number increases.

   b. We have **$N(1)=10^7\ln(10^7)$**, which is not zero. Take ~a=b=1~: then $N(ab)=N(1)$, but $N(a)+N(b)=2N(1)$. **So the equality $N(ab)=N(a)+N(b)$ is not always true.**

      Let ~a~ and ~b~ be in $]0\,;10^7]$. Then $\dfrac{ab}{10^7}$ is also in $]0\,;10^7]$. We add:

      $$\begin{align*} N(a)+N(b) &= 10^7\left(\ln\left(\dfrac{10^7}{a}\right)+\ln\left(\dfrac{10^7}{b}\right)\right) \\ &= 10^7\ln\left(\dfrac{10^7\times10^7}{ab}\right) \end{align*}$$

      Now $\dfrac{10^7\times10^7}{ab}$ is the quotient of $10^7$ by $\dfrac{ab}{10^7}$. So **$N(a)+N(b)=N\left(\dfrac{ab}{10^7}\right)$**. To multiply, we therefore need one addition, then a shift of the decimal point.

   c. We calculate the difference:

      $$\begin{align*} N(a)-N(b) &= 10^7\left(\ln(b)-\ln(a)\right) \\ &= -10^7\ln\left(\dfrac{a}{b}\right) \end{align*}$$

      Similarly, $N(c)-N(d)=-10^7\ln\left(\dfrac{c}{d}\right)$. So the two differences are equal if and only if $\ln\left(\dfrac{a}{b}\right)=\ln\left(\dfrac{c}{d}\right)$. Since $\ln$ is strictly increasing, this is equivalent to $\dfrac{a}{b}=\dfrac{c}{d}$. **The equivalence is proved**: a proportion between numbers becomes an equality between differences.

   d. The second derivative of $\ln$ is $x\mapsto-\dfrac{1}{x^2}$, which is strictly negative: $\ln$ is concave on $]0\,;+\infty[$. So its curve is below its tangents. At the point with ~x~-coordinate ~1~, the tangent has gradient ~1~ and passes through $(1\,;0)$: its equation is ~y=x-1~. So **$\ln(X)\leqslant X-1$ for every ~X>0~**.

      Take $X=\dfrac{9\,999\,999}{10^7}$. Then $\ln(X)=-\dfrac{N(9\,999\,999)}{10^7}$ and $X-1=-\dfrac{1}{10^7}$. The inequality becomes:

      $$-\dfrac{N(9\,999\,999)}{10^7}\leqslant-\dfrac{1}{10^7}$$

      We multiply by $-10^7$, which is negative: **$N(9\,999\,999)\geqslant1$**.

      Take $X=\dfrac{10^7}{9\,999\,999}$. Then $\ln(X)=\dfrac{N(9\,999\,999)}{10^7}$ and $X-1=\dfrac{1}{9\,999\,999}$. We multiply by $10^7$: **$N(9\,999\,999)\leqslant\dfrac{10^7}{9\,999\,999}$**.

      This upper bound is about $1.0000001$: the two bounds are very close. **It is with these bounds that Napier began his table.**

5.
   a. We factorise: $84=2^2\times3\times7$. So:

      $$\begin{align*} \ln(84) &= 2\ln(2)+\ln(3)+\ln(7) \\ &\approx 1.38630+1.09861+1.94591 \end{align*}$$

      We obtain **$\ln(84)\approx4.43082$**.

      Every integer greater than or equal to ~2~ is prime or a product of prime numbers. **So its logarithm is a sum of logarithms of prime numbers**: it is enough to know these. For ~1~, we know that $\ln(1)=0$.

   b. We have $\left(\sqrt{2}\right)^2=2$, so $2\ln(\sqrt{2})=\ln(2)$. Thus **$\ln(\sqrt{2})=\dfrac{\ln(2)}{2}\approx0.346575$**.

      This number is between ~0.34359~ and ~0.35066~, so $\ln(1.41)<\ln(\sqrt{2})<\ln(1.42)$. Since $\ln$ is strictly increasing, **$1.41<\sqrt{2}<1.42$**.

   c. The chord joins the points $(1.41\,;0.34359)$ and $(1.42\,;0.35066)$. When the first coordinate increases by ~0.01~, the second increases by $0.35066-0.34359=0.00707$. To reach the second coordinate ~0.346575~, it must increase by $0.346575-0.34359=0.002985$. By proportionality, the first coordinate is:

      $$1.41+0.01\times\dfrac{0.002985}{0.00707}\approx1.4142$$

      **We obtain $\sqrt{2}\approx1.4142$.** To find a square root, we divided a logarithm by ~2~: **the table replaces a square root with a division by ~2~**.

6.
   a. We choose ~x=1~ and ~y=1~: ~f(1)=f(1)+f(1)~. So **~f(1)=0~**.
   b. The number ~y~ is fixed. The derivative of $x\mapsto f(xy)$ is $x\mapsto y\,f'(xy)$: the variable ~x~ is multiplied by the constant ~y~. But ~f(xy)=f(x)+f(y)~, where ~f(y)~ is a constant: the derivative is also $x\mapsto f'(x)$. So **$y\,f'(xy)=f'(x)$ for every ~x>0~**.

      For ~x=1~, we obtain $y\,f'(y)=f'(1)=k$. Since ~y>0~, we can divide: **$f'(y)=\dfrac{k}{y}$**. This is true for every ~y>0~.

   c. For ~x>0~:

      $$g'(x)=f'(x)-\dfrac{k}{x}=\dfrac{k}{x}-\dfrac{k}{x}=0$$

      The derivative of ~g~ is zero on the interval $]0\,;+\infty[$: **~g~ is constant**. Now $g(1)=f(1)-k\ln(1)=0$. So ~g(x)=0~ for every ~x>0~, that is **$f(x)=k\ln(x)$**.

      Conversely, let ~k~ be a real number. The function $x\mapsto k\ln(x)$ is differentiable on $]0\,;+\infty[$ and $k\ln(xy)=k\ln(x)+k\ln(y)$: it is suitable.

      **The functions we are looking for are the functions $x\mapsto k\ln(x)$, with ~k~ real. So, up to a factor, there is only one logarithm.**
