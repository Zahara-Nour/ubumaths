We replace the graph by a straight line, whose intersection with the x-axis we can work out. By starting again with the last two numbers obtained, we get close to the solution very quickly.

1.
   a. For every real number ~x~, ~f'(x)=3x^2+4x+10~. The discriminant of this quadratic is $\Delta=4^2-4\times3\times10=-104$. It is strictly negative, so ~f'(x)~ always has the sign of ~3~: ~f'(x)>0~, and ~f~ is strictly increasing on $\mathbb{R}$.

      The function ~f~ is differentiable on $[1\,;2]$, so it is continuous there. It is strictly increasing there, and ~0~ lies between ~f(1)=-7~ and ~f(2)=16~. By the intermediate value theorem, the equation ~f(x)=0~ has a unique solution $\alpha$ in $[1\,;2]$. Since ~f(1)~ and ~f(2)~ are not zero, $1<\alpha<2$.

      If ~x<1~, then ~f(x)< -7~, and if ~x>2~, then ~f(x)>16~: there is no other solution. **The equation has a unique solution $\alpha$ in $\mathbb{R}$, and $1<\alpha<2$.**

      After ~n~ bisection steps, the length of the interval is $\dfrac{1}{2^n}$. We look for the first integer ~n~ such that ~2^n>10^9~. With a calculator:

      $$2^{29}=536\,870\,912$$

      $$2^{30}=1\,073\,741\,824$$

      **30 steps are needed.**

   b. The gradient of the line $(AB)$ is $\dfrac{f(b)-f(a)}{b-a}$. It is not zero, because $f(a)\neq f(b)$. The point $C(c\,;0)$ is on this line, which passes through $B(b\,;f(b))$. So:

      $$0-f(b)=\dfrac{f(b)-f(a)}{b-a}\times(c-b)$$

      We multiply by ~b-a~, divide by ~f(b)-f(a)~, then add ~b~:

      $$c=b-\dfrac{f(b)\times(b-a)}{f(b)-f(a)}$$

   c. The program keeps the last two terms in `a` and `b`. The call `secante(n)` prints the ~n~ terms ~x_2~, ~x_3~, …, $x_{n+1}$.

      ```python
      def f(x):
          return x**3+2*x**2+10*x-20

      def secante(n):
          a = 1
          b = 2
          for k in range(n):
              d = f(b) - f(a)
              c = b - f(b)*(b-a)/d
              a = b
              b = c
              print(c)
      ```

      The call `secante(5)` gives, rounding to $10^{-10}$:

      $$\begin{align*} x_2 &\approx 1.3043478261 \\ x_3 &\approx 1.3579123047 \\ x_4 &\approx 1.3690133260 \\ x_5 &\approx 1.3688074597 \\ x_6 &\approx 1.3688081078 \end{align*}$$

   d. With Python, we work out the images of two numbers at a distance of $10^{-9}$ on either side of ~1.3688081078~:

      $$f(1.3688081068)\approx-2.2\times10^{-8}$$

      $$f(1.3688081088)\approx2.1\times10^{-8}$$

      The first image is strictly negative, the second strictly positive, and $f(\alpha)=0$. Since ~f~ is strictly increasing:

      $$1.3688081068<\alpha<1.3688081088$$

      So **~1.3688081078~ is an approximate value of $\alpha$ to within $10^{-9}$**. It took **5 calculations** of ~c~, instead of **30 steps** of bisection.

2.
   a. We have ~g(b)-g(a)=b^2-a^2=(b-a)(b+a)~. This number is not zero, because $a\neq b$ and ~a+b>0~. The formula of question 1) b), applied to ~g~, gives:

      $$\begin{align*} c &= b-\dfrac{(b^2-5)(b-a)}{(b-a)(b+a)} \\ &= b-\dfrac{b^2-5}{a+b} \\ &= \dfrac{ab+b^2-b^2+5}{a+b} \\ &= \dfrac{ab+5}{a+b} \end{align*}$$

      Since ~r^2=5~:

      $$\begin{align*} c-r &= \dfrac{ab+r^2-r(a+b)}{a+b} \\ &= \dfrac{ab-ar-br+r^2}{a+b} \\ &= \dfrac{(a-r)(b-r)}{a+b} \end{align*}$$

   b. We write everything over the same denominator:

      $$\begin{align*} c-2 &= \dfrac{ab+5-2a-2b}{a+b} \\ &= \dfrac{(ab-2a-2b+4)+1}{a+b} \\ &= \dfrac{(a-2)(b-2)+1}{a+b} \end{align*}$$

      Since ~a>=2~ and ~b>=2~, the product ~(a-2)(b-2)~ is positive or zero. So the numerator is greater than or equal to ~1~, and ~a+b>0~. So ~c-2>0~, that is, **~c>2~**.

   c. The first two terms, ~2~ and ~3~, are greater than or equal to ~2~. By question 2) b), the next term is then greater than ~2~. We start again with the last two terms: step by step, all the terms are greater than or equal to ~2~.

      Let ~a~ and ~b~ be two consecutive terms, and ~c~ the next one. We have ~a+b>=4~ so, by question 2) a):

      $$|c-r|=\dfrac{|a-r|\times|b-r|}{a+b}\leqslant\dfrac{|a-r|\times|b-r|}{4}$$

      If $|a-r|<10^{-p}$ and $|b-r|<10^{-m}$, then:

      $$|c-r|<\dfrac{10^{-p}\times10^{-m}}{4}<10^{-(p+m)}$$

      If two consecutive terms give $\sqrt{5}$ with a precision of ~p~ and ~m~ decimal places, the next one gives it with a precision of ~p+m~ decimal places: **the numbers of decimal places add up**. Adding the previous two numbers to obtain the next one is the rule of the sequence ~1~, ~1~, ~2~, ~3~, ~5~, ~8~, … which is named after Fibonacci!

      We accepted that two consecutive terms are never equal. Here is why: ~c=b~ gives ~ab+5=ab+b^2~, that is, ~b^2=5~. But all the terms are quotients of integers, and we know that $\sqrt{5}$ is not one.

   d. The formula $c=\dfrac{ab+5}{a+b}$ gives $u_2=\dfrac{11}{5}$, $u_3=\dfrac{29}{13}$, $u_4=\dfrac{161}{72}$ and $u_5=\dfrac{9349}{4181}$. The distances from $\sqrt{5}$ are:

      $$\begin{align*} |u_2-r| &\approx 3.6\times10^{-2} \\ |u_3-r| &\approx 5.3\times10^{-3} \\ |u_4-r| &\approx 4.3\times10^{-5} \\ |u_5-r| &\approx 5.1\times10^{-8} \end{align*}$$

      The distances of ~u_2~ and ~u_3~ are less than $10^{-1}$ and $10^{-2}$, and that of ~u_4~ is indeed less than $10^{-3}$. The distances of ~u_3~ and ~u_4~ are less than $10^{-2}$ and $10^{-4}$, and that of ~u_5~ is indeed less than $10^{-6}$.

      For Fibonacci's equation, we take ~x_6~ as the value of $\alpha$:

      $$\begin{align*} |x_3-\alpha| &\approx 1.1\times10^{-2} \\ |x_4-\alpha| &\approx 2.1\times10^{-4} \\ |x_5-\alpha| &\approx 6.5\times10^{-7} \end{align*}$$

      The distances of ~x_3~ and ~x_4~ are less than $10^{-1}$ and $10^{-3}$, and that of ~x_5~ is indeed less than $10^{-4}$. The distances of ~x_4~ and ~x_5~ are less than $10^{-3}$ and $10^{-6}$, and that of ~x_6~ is indeed less than $10^{-9}$, by question 1) d).

      **The rule seems to be true here too, but this has not been proved**: we have only observed it on a few terms. The proof uses a formula that is only true for the equation ~x^2=5~.

3. We have ~h(0)=1~, ~h(1)=1-4+1=-2~ and ~h(2)=8-8+1=1~. The function ~h~ is differentiable, so it is continuous on $[0\,;2]$. The number ~0~ lies between ~h(0)~ and ~h(1)~: by the intermediate value theorem, the equation ~h(x)=0~ has at least one solution between ~0~ and ~1~. In the same way, ~0~ lies between ~h(1)~ and ~h(2)~: it has at least one solution between ~1~ and ~2~. Since $h(1)\neq0$, these solutions are different. **The equation has at least two solutions in $[0\,;2]$.**

   However, ~h(0)=h(2)~: the secant is **horizontal** and does not cross the x-axis. In the formula, we would have to **divide by zero**. The method stops at the very first step.

4.
   a. The point $C(c\,;0)$ is on the line $(AB)$, which passes through $A(a\,;f(a))$. So:

      $$0-f(a)=\dfrac{f(b)-f(a)}{b-a}\times(c-a)$$

      We multiply by ~b-a~, divide by ~f(b)-f(a)~, then add ~a~:

      $$c=a+(b-a)\times\dfrac{-f(a)}{f(b)-f(a)}$$

      Since ~f(a)<0<f(b)~, we have ~-f(a)>0~ and ~-f(a)<f(b)-f(a)~. So the quotient lies strictly between ~0~ and ~1~. Multiplying by ~b-a~, which is strictly positive, we obtain ~0<c-a<b-a~, that is, **~a<c<b~**.

      At each step, ~f~ is strictly negative at ~a~ and strictly positive at ~b~ (if ~f(c)=0~, the solution has been found and we stop). So ~f(b)-f(a)>0~: **we never divide by zero**. Moreover, the solution always stays between ~a~ and ~b~.

   b. We write this program below the function `f`:

      ```python
      def fausse_position(n):
          a = 1
          b = 2
          for k in range(n):
              d = f(b) - f(a)
              c = b - f(b)*(b-a)/d
              if f(c) < 0:
                  a = c
              else:
                  b = c
              print(k+1, a, b)
      ```

      The call `fausse_position(12)` first prints these values of ~a~, rounded to $10^{-5}$: $1.30435$, then $1.35791$, then $1.36698$, then $1.36850$.

      **The endpoint ~b=2~ never changes** during these 12 steps: it is always ~a~ that is replaced.

   c. The call `secante(6)` gives ~x_7~, approximately equal to ~1.368808107821~. We compare it with the values of ~a~:

      - after 11 calculations, the distance is about $1.1\times10^{-9}$;
      - after 12 calculations, the distance is about $1.9\times10^{-10}$.

      **12 calculations are needed** with false position. For the same precision, **5** are needed with the secant method and **30** with bisection. So, on this equation, false position is slower than the secant method, but it is safer: it never divides by zero and always keeps the solution between its two endpoints.
