A single idea is used throughout: we build a function whose derivative is zero. It is therefore constant, and we find its value at ~x=0~.

1.
   a. $h(0)=\exp(0)\exp(0)=1\times1=1$. The function ~h~ is a product of differentiable functions. For every real number ~x~:

      $$\begin{align*} h'(x) &= \exp(x)\exp(-x)+\exp(x)\times(-\exp(-x)) \\ &= 0 \end{align*}$$

   b. The derivative of ~h~ is zero on $\mathbb{R}$, so ~h~ is constant. Since ~h(0)=1~, we have **~h(x)=1~ for every real number ~x~**.

   c. For every real number ~x~, $\exp(x)\exp(-x)=1$. A product equal to ~1~ has no zero factor, so **$\exp(x)$ is never zero**. We can then divide by $\exp(x)$: **$\exp(-x)=\dfrac{1}{\exp(x)}$**.

2.
   a. From question 1) c), the denominator $\exp(x)$ is never zero: ~q~ is defined and differentiable on $\mathbb{R}$. With the derivative of a quotient, then ~f'(x)=f(x)~:

      $$\begin{align*} q'(x) &= \dfrac{f'(x)\exp(x)-f(x)\exp(x)}{(\exp(x))^2} \\ &= \dfrac{f(x)\exp(x)-f(x)\exp(x)}{(\exp(x))^2} \\ &= 0 \end{align*}$$

   b. So the function ~q~ is constant, and $q(0)=\dfrac{f(0)}{\exp(0)}=\dfrac{1}{1}=1$. For every real number ~x~, $\dfrac{f(x)}{\exp(x)}=1$, that is, $f(x)=\exp(x)$. **The exponential function is the only function differentiable on $\mathbb{R}$ that is equal to its own derivative and takes the value ~1~ at ~0~.**

3.
   a. The number $\exp(a)$ is not zero, so ~g~ is well defined, and $g(0)=\dfrac{\exp(a)}{\exp(a)}=1$. The number $\dfrac{1}{\exp(a)}$ is a constant and the derivative of $x\mapsto\exp(x+a)$ is itself, so:

      $$g'(x)=\dfrac{\exp(x+a)}{\exp(a)}=g(x)$$

   b. The function ~g~ satisfies the two conditions of question 2): it is the exponential function. So, for every real number ~x~, $\dfrac{\exp(x+a)}{\exp(a)}=\exp(x)$, that is, **$\exp(x+a)=\exp(x)\exp(a)$**. This equality is true for all real numbers ~x~ and ~a~, because ~a~ was chosen freely.

4.
   a. For a real number ~x~, we apply question 3) with ~a=x~: $\exp(2x)=\exp(x+x)=\exp(x)\exp(x)$. We differentiate this product:

      $$\begin{align*} \exp(x)\exp(x)+\exp(x)\exp(x) &= 2\exp(x)\exp(x) \\ &= 2\exp(2x) \end{align*}$$

      So the derivative of $x\mapsto\exp(2x)$ is $x\mapsto2\exp(2x)$.

   b. The function ~w~ is a product of differentiable functions. With ~u'(x)=-2u(x)~:

      $$\begin{align*} w'(x) &= u'(x)\exp(2x)+u(x)\times2\exp(2x) \\ &= -2u(x)\exp(2x)+2u(x)\exp(2x) \\ &= 0 \end{align*}$$

      So ~w~ is constant, and $w(0)=u(0)\exp(0)=5$: **~w(x)=5~ for every real number ~x~**.

   c. We have $u(x)\exp(2x)=5$ and $\exp(2x)$ is not zero. With question 1) c):

      $$u(x)=\dfrac{5}{\exp(2x)}=5\exp(-2x)$$

      Conversely, let us check that this function works. First, $u(0)=5\exp(0)=5$. Next, we differentiate $u(x)=5\times\dfrac{1}{\exp(2x)}$ with the derivative of a reciprocal:

      $$\begin{align*} u'(x) &= 5\times\dfrac{-2\exp(2x)}{(\exp(2x))^2} \\ &= -2\times\dfrac{5}{\exp(2x)} \\ &= -2u(x) \end{align*}$$

      **So there is only one solution: the function $x\mapsto5\exp(-2x)$**, which is also written $x\mapsto5e^{-2x}$.

5. $v'(x)=3\exp'(x)=3\exp(x)=v(x)$: the function ~v~ is also equal to its own derivative, but ~v(0)=3~. **So without the condition ~f(0)=1~, the exponential function is no longer the only solution**: this condition fixes the value of the constant ~q~.
