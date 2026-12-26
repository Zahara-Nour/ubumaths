A single idea is used throughout: we build a function whose derivative is zero. It is therefore constant, and we find its value at ~x=0~.

1. Let $h(x)=\exp(x)\exp(-x)$. It is a product of differentiable functions and, for every real number ~x~:

   $$\begin{align*} h'(x) &= \exp(x)\exp(-x)+\exp(x)\times(-\exp(-x)) \\ &= 0 \end{align*}$$

   So ~h~ is constant, and $h(0)=\exp(0)\exp(0)=1$. For every real number ~x~, $\exp(x)\exp(-x)=1$. A product equal to ~1~ has no zero factor: **$\exp$ is never zero** and **$\exp(-x)=\dfrac{1}{\exp(x)}$**.

2. Let ~f~ be a function, differentiable on $\mathbb{R}$, such that ~f(0)=1~ and ~f'(x)=f(x)~ for every real number ~x~. Since $\exp$ is never zero, we can let $q(x)=\dfrac{f(x)}{\exp(x)}$ on $\mathbb{R}$. With the derivative of a quotient:

   $$\begin{align*} q'(x) &= \dfrac{f'(x)\exp(x)-f(x)\exp(x)}{(\exp(x))^2} \\ &= \dfrac{f(x)\exp(x)-f(x)\exp(x)}{(\exp(x))^2} \\ &= 0 \end{align*}$$

   So ~q~ is constant, and $q(0)=\dfrac{f(0)}{\exp(0)}=1$. Hence $f(x)=\exp(x)$ for every real number ~x~: **$\exp$ is the only function that works**.

   If we remove the condition ~f(0)=1~, there are other solutions. For example, the function $x\mapsto3\exp(x)$ is equal to its own derivative, but its value at ~0~ is ~3~.

3. The number $\exp(a)$ is not zero. Let $g(x)=\dfrac{\exp(x+a)}{\exp(a)}$. Then $g(0)=\dfrac{\exp(a)}{\exp(a)}=1$. The number $\dfrac{1}{\exp(a)}$ is a constant and the derivative of $x\mapsto\exp(x+a)$ is itself, so:

   $$g'(x)=\dfrac{\exp(x+a)}{\exp(a)}=g(x)$$

   From question 2), ~g~ is the exponential function: $\dfrac{\exp(x+a)}{\exp(a)}=\exp(x)$, that is, **$\exp(x+a)=\exp(x)\exp(a)$**. This equality is true for all real numbers ~x~ and ~a~, because ~a~ was chosen freely.

4. For a real number ~x~, question 3) with ~a=x~ gives $\exp(2x)=\exp(x)\exp(x)$. We differentiate this product:

   $$\begin{align*} \exp(x)\exp(x)+\exp(x)\exp(x) &= 2\exp(x)\exp(x) \\ &= 2\exp(2x) \end{align*}$$

   So the derivative of $x\mapsto\exp(2x)$ is $x\mapsto2\exp(2x)$.

   Let ~u~ be a solution. Let $w(x)=u(x)\exp(2x)$. With ~u'(x)=-2u(x)~:

   $$\begin{align*} w'(x) &= u'(x)\exp(2x)+u(x)\times2\exp(2x) \\ &= -2u(x)\exp(2x)+2u(x)\exp(2x) \\ &= 0 \end{align*}$$

   So ~w~ is constant, and $w(0)=u(0)\exp(0)=5$. We have $u(x)\exp(2x)=5$, and question 1) gives:

   $$u(x)=\dfrac{5}{\exp(2x)}=5\exp(-2x)$$

   Conversely, the value of this function at ~0~ is ~5~ and, with the derivative of a reciprocal:

   $$\begin{align*} u'(x) &= 5\times\dfrac{-2\exp(2x)}{(\exp(2x))^2} \\ &= -2\times\dfrac{5}{\exp(2x)} \\ &= -2u(x) \end{align*}$$

   **So there is only one solution: the function $x\mapsto5\exp(-2x)$**, which is also written $x\mapsto5e^{-2x}$.
