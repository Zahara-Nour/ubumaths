Each time, start from the gap between ~f(x)~ and the limit, and compare it with the distance from ~x~ to ~a~. This comparison tells us which $\delta$ to reply to a given margin $\epsilon$.

1.
   a. For every real number ~x~:

      $$\begin{align*} |u(x)-5| &= |3x-6| \\ &= |3(x-2)| \\ &= 3|x-2| \end{align*}$$

   b. **The reply $\delta=0.003$.** If ~|x-2|<0.003~, then:

      $$|u(x)-5|=3|x-2|<0.009$$

      Since ~0.009<0.01~, the requirement is met for all these values of ~x~: the reply **wins**.

      **The reply $\delta=0.005$.** The distance from ~2.004~ to ~2~ is ~0.004~, which is less than ~0.005~. And yet:

      $$|u(2.004)-5|=3\times0.004=0.012$$

      This gap exceeds the margin ~0.01~: the reply **loses**. A single value of ~x~ that fails is enough to reject it.

   c. The gap is three times the distance from ~x~ to ~2~: reply with one third of the margin.

      Let $\epsilon>0$. Set $\delta=\dfrac{\epsilon}{3}$, which is strictly positive. If $|x-2|<\delta$, then:

      $$|u(x)-5|=3|x-2|<3\delta=\epsilon$$

      This argument holds for every $\epsilon>0$: **~u~ has limit ~5~ at ~2~**.

2.
   a. Factorise the difference of two squares, then use $|rt|=|r|\times|t|$:

      $$\begin{align*} |x^2-9| &= |(x-3)(x+3)| \\ &= |x-3|\times|x+3| \end{align*}$$

   b. If ~|x-3|<1~, then ~2<x<4~. Add ~3~: ~5<x+3<7~. So ~x+3~ is positive and **~|x+3|<7~**.

   c. Let ~x~ be such that $|x-3|<\delta$.

      Since $\delta\leqslant1$, we have ~|x-3|<1~, so ~|x+3|<7~ by question b). Multiply this inequality by ~|x-3|~, which is positive or zero:

      $$|x^2-9|\leqslant7|x-3|$$

      Since $|x-3|<\delta$ and $\delta\leqslant\dfrac{\epsilon}{7}$:

      $$|x^2-9|\leqslant7|x-3|<7\delta\leqslant\epsilon$$

      So we can reply to every margin $\epsilon>0$ with a $\delta>0$: **~x^2~ has limit ~9~ as ~x~ tends to ~3~**.

   d. An area of ~9~ dm² corresponds to a side length of ~3~ dm. The margin on the area is $\epsilon=0.07$. We have:

      $$\dfrac{\epsilon}{7}=\dfrac{0.07}{7}=0.01$$

      The smaller of the numbers ~1~ and ~0.01~ is $\delta=0.01$. A side length less than ~0.01~ dm away from ~3~ dm guarantees the required area. Now ~1~ dm is ~100~ mm: the precision needed is ~1~ mm.

3.
   a. The square function is strictly increasing on $[0\,;+\infty[$. So, for $x\geqslant0$, $\sqrt{x}<0.1$ is equivalent to ~x<0.1^2~, that is, ~x<0.01~. A winning reply is **$\delta=0.01$**.

   b. Let $\epsilon>0$. Set $\delta=\epsilon^2$, which is strictly positive. Let ~x~ be a number in the domain, other than ~0~, such that $|x-0|<\delta$. Then $0<x<\epsilon^2$. The square root function is strictly increasing on $[0\,;+\infty[$, so:

      $$\sqrt{x}<\sqrt{\epsilon^2}=\epsilon$$

      Since $\sqrt{x}$ is positive, $|\sqrt{x}-0|<\epsilon$. So **$\sqrt{x}$ has limit ~0~ as ~x~ tends to ~0~**.

      When the margin is divided by ~10~, the reply $\delta=\epsilon^2$ is divided by ~100~: here, $\delta$ is not proportional to $\epsilon$.

4.
   a. First check that the definition applies. The numbers $-\dfrac{\delta}{2}$ and $\dfrac{\delta}{2}$ are different from ~0~ and their distance to ~0~ is $\dfrac{\delta}{2}$, strictly less than $\delta$. So the definition applies to each of them, with $\epsilon=\dfrac{1}{2}$.

      - The first is negative, so its image under ~s~ is ~0~: $|0-\ell|<\dfrac{1}{2}$, that is, **$|\ell|<\dfrac{1}{2}$**.
      - The second is positive, so its image under ~s~ is ~1~: **$|1-\ell|<\dfrac{1}{2}$**.

   b. By the triangle inequality:

      $$1=|\ell+(1-\ell)|\leqslant|\ell|+|1-\ell|$$

      Now, by question a):

      $$|\ell|+|1-\ell|<\dfrac{1}{2}+\dfrac{1}{2}=1$$

      We get ~1<1~, which is impossible. So the initial assumption is false: **the function ~s~ has no limit at ~0~**. However close to ~0~ we are, some images are equal to ~0~ and others are equal to ~1~.

5.
   a. First check that the margin is allowed. Since $\ell<\ell'$, the number $\epsilon=\dfrac{\ell'-\ell}{2}$ is indeed strictly positive. Let $\delta$ be the smaller of the two numbers $\delta_1$ and $\delta_2$; it is strictly positive.

      The domain contains numbers other than ~a~ that are as close to ~a~ as we like. So it contains a number $x\neq a$ such that $|x-a|<\delta$. For this number, $|x-a|<\delta_1$ and $|x-a|<\delta_2$. The two definitions give:

      $$|f(x)-\ell|<\epsilon$$

      $$|f(x)-\ell'|<\epsilon$$

   b. Write $\ell'-\ell=(\ell'-f(x))+(f(x)-\ell)$. By the triangle inequality:

      $$\begin{align*} \ell'-\ell &\leqslant |\ell'-f(x)|+|f(x)-\ell| \\ &< \epsilon+\epsilon \\ &= 2\epsilon \end{align*}$$

      But $2\epsilon=\ell'-\ell$. We get $\ell'-\ell<\ell'-\ell$, which is impossible. So a function **cannot have two different limits** at ~a~: the limit, when it exists, is unique.

6.
   a. Group the terms, then apply the triangle inequality with $r=f(x)-\ell$ and $t=g(x)-m$:

      $$\begin{align*} &|(f(x)+g(x))-(\ell+m)| \\ &= |(f(x)-\ell)+(g(x)-m)| \\ &\leqslant |f(x)-\ell|+|g(x)-m| \end{align*}$$

   b. Let $\epsilon>0$. The number $\dfrac{\epsilon}{2}$ is strictly positive: it is an allowed margin for each function. So there are $\delta_1>0$ and $\delta_2>0$ such that, for every ~x~ in the domain other than ~a~:

      $$\text{if }|x-a|<\delta_1\text{, then }|f(x)-\ell|<\dfrac{\epsilon}{2}$$

      $$\text{if }|x-a|<\delta_2\text{, then }|g(x)-m|<\dfrac{\epsilon}{2}$$

      Let $\delta$ be the smaller of the two numbers $\delta_1$ and $\delta_2$. It is strictly positive. For every ~x~ in the domain, other than ~a~, such that $|x-a|<\delta$, both inequalities hold. By question a):

      $$\begin{align*} |(f(x)+g(x))-(\ell+m)| &< \dfrac{\epsilon}{2}+\dfrac{\epsilon}{2} \\ &= \epsilon \end{align*}$$

      So **~f+g~ has limit $\ell+m$ at ~a~**. This is the rule for the limit of a sum, now proved.

7.
   a. For every ~x>-3~:

      $$\begin{align*} v(x)-2 &= \dfrac{2x+1-2(x+3)}{x+3} \\ &= \dfrac{2x+1-2x-6}{x+3} \\ &= -\dfrac{5}{x+3} \end{align*}$$

   b. If ~x>0~, then ~x+3>x>0~. Dividing ~5~ by a greater number gives a smaller result:

      $$|v(x)-2|=\dfrac{5}{x+3}<\dfrac{5}{x}$$

   c. Let $\epsilon>0$. Set $A=\dfrac{5}{\epsilon}$, which is strictly positive. If ~x>A~, then ~x>0~ and $x>\dfrac{5}{\epsilon}$. Multiply by $\epsilon$, then divide by ~x~, both strictly positive: $\dfrac{5}{x}<\epsilon$. With question b):

      $$|v(x)-2|<\dfrac{5}{x}<\epsilon$$

      So **~v~ has limit ~2~ at $+\infty$**: the line with equation ~y=2~ is a horizontal asymptote to its curve.

      For $\epsilon=0.001$, we get:

      $$A=\dfrac{5}{0.001}=5000$$

      As soon as ~x~ exceeds ~5000~, ~v(x)~ is less than ~0.001~ away from ~2~.
