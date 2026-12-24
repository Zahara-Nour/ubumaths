Everything rests on one idea: between two points at the same height, an unbroken curve goes through a peak or a trough, where its tangent is horizontal. We then reduce the general case to this one by subtracting the secant.

1.
   a. The number ~c~ is strictly between ~a~ and ~b~, and ~f~ has a maximum or a minimum at ~c~. By the reminder, **~f'(c)=0~**.

   b. The maximum of ~f~ equals ~f(a)~ or ~f(b)~, and so does the minimum. But ~f(a)=f(b)~: the maximum and the minimum are **equal**. All the values of ~f~ lie between them, so ~f~ is **constant** on $[a\,;b]$. Its derivative is zero everywhere, and any number ~c~ strictly between ~a~ and ~b~ will do.

      One of the two cases always occurs. In each of them, there is a number ~c~ strictly between ~a~ and ~b~ such that ~f'(c)=0~: **Rolle's theorem is proved**.

2.
   a. ~f(0)=0*(-4)^2=0~ and ~f(4)=4*0^2=0~, so ~f(0)=f(4)~. We expand, then differentiate:

      $$\begin{align*} f(x) &= x(x^2-8x+16) \\ &= x^3-8x^2+16x \\ f'(x) &= 3x^2-16x+16 \end{align*}$$

      The discriminant is $\Delta=(-16)^2-4\times3\times16=64$. The solutions of ~f'(x)=0~ are:

      $$\dfrac{16-8}{6}=\dfrac{4}{3} \text{ and } \dfrac{16+8}{6}=4$$

      The number ~4~ is an endpoint of the interval. The only number strictly between ~0~ and ~4~ is **$c=\dfrac{4}{3}$**.

   b. $g(-1)=|-1|=1$ and $g(1)=|1|=1$, so ~g(-1)=g(1)~. For ~x<0~, ~g(x)=-x~ and ~g'(x)=-1~. For ~x>0~, ~g(x)=x~ and ~g'(x)=1~. The derivative is never zero: **no number ~c~ will do**.

      This does not contradict the theorem, because the absolute value function is **not differentiable at ~0~**: its curve has a sharp corner there. Rolle's theorem does not apply on $[-1\,;1]$.

3.
   a. ~g(a)=f(a)-f(a)-p*0=0~. By definition of ~p~, we have ~p(b-a)=f(b)-f(a)~, so:

      $$g(b)=f(b)-f(a)-(f(b)-f(a))=0$$

   b. ~f(a)~ is a constant and ~p(x-a)~ is a linear expression with gradient ~p~, so ~g'(x)=f'(x)-p~.

      The function ~g~ is differentiable on $[a\,;b]$ and ~g(a)=g(b)~. By Rolle's theorem, there is a number ~c~ strictly between ~a~ and ~b~ such that ~g'(c)=0~, that is:

      $$f'(c)=p=\dfrac{f(b)-f(a)}{b-a}$$

   c. The tangent at the point with ~x~-coordinate ~c~ has gradient ~f'(c)=p~, like the secant $(AB)$: **these two lines are parallel**.

4.
   a. The gradient of the secant is:

      $$p=\dfrac{b^2-a^2}{b-a}=\dfrac{(b-a)(b+a)}{b-a}=a+b$$

      Since ~f'(x)=2x~, the equality ~f'(c)=p~ becomes ~2c=a+b~, so **$c=\dfrac{a+b}{2}$**: this is the midpoint of the interval.

   b. The gradient of the secant is:

      $$p=\dfrac{\dfrac{1}{4}-1}{4-1}=-\dfrac{3}{4}\times\dfrac{1}{3}=-\dfrac{1}{4}$$

      Since $f'(x)=-\dfrac{1}{x^2}$, the equality ~f'(c)=p~ becomes ~c^2=4~. The number ~c~ is between ~1~ and ~4~, so **~c=2~**.

5.
   a. Let ~a~ and ~b~ be two numbers in $I$ such that ~a<b~. By the mean value theorem, there is a number ~c~ between ~a~ and ~b~ such that:

      $$f(b)-f(a)=f'(c)(b-a)$$

      The number ~c~ belongs to $I$, so ~f'(c)>0~. Moreover ~b-a>0~. So ~f(b)-f(a)>0~, that is, ~f(a)<f(b)~. This is true for all numbers ~a<b~ in $I$: **~f~ is strictly increasing on $I$**.

   b. $d'(t)$ is the **instantaneous speed** of the car at time ~t~, in km/h. The journey takes ~0.5~ h, with $d(0)=0$ and $d(0.5)=75$. By the mean value theorem, there is a time ~c~ between ~0~ and ~0.5~ such that:

      $$d'(c)=\dfrac{d(0.5)-d(0)}{0.5-0}=\dfrac{75}{0.5}=150$$

      The car was moving at **~150~ km/h at one moment at least**: it broke the ~130~ km/h limit, even though nobody measured its speed at that moment.

   c. The function $f(x)=\sqrt{x}$ is differentiable on $]0\,;+\infty[$, so it is on $[x\,;x+1]$ since ~x>0~. The interval has length ~1~ and $f'(c)=\dfrac{1}{2\sqrt{c}}$. So there is a number ~c~ such that ~x<c<x+1~ and:

      $$\sqrt{x+1}-\sqrt{x}=\dfrac{1}{2\sqrt{c}}$$

      The square root function is strictly increasing, so $0<2\sqrt{x}<2\sqrt{c}<2\sqrt{x+1}$. Taking reciprocals reverses the order:

      $$\dfrac{1}{2\sqrt{x+1}}<\dfrac{1}{2\sqrt{c}}<\dfrac{1}{2\sqrt{x}}$$

      The number in the middle is $\sqrt{x+1}-\sqrt{x}$: the double inequality is proved.

   d. For ~x=10000~, $\sqrt{x}=100$. The right-hand bound is $\dfrac{1}{200}=0.005$.

      For the left-hand bound, ~100.2^2=10040.04~, which is greater than ~10001~, so $\sqrt{10001}<100.2$. Hence:

      $$\dfrac{1}{2\sqrt{10001}}>\dfrac{1}{200.4}>0.00499$$

      because ~200.4*0.00499=0.999996~, which is less than ~1~. So:

      $$0.00499<\sqrt{10001}-100<0.005$$

      Without a calculator, we know that $\sqrt{10001}$ lies between ~100.00499~ and ~100.005~.
