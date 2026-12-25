Near ~a~, a differentiable function that is zero at ~a~ looks like its tangent. So the quotient of two such functions looks like the quotient of the gradients: that is the whole idea of the rule.

1.
   a. Since ~f(a)=0~ and ~g(a)=0~, we have ~f(x)=f(x)-f(a)~ and ~g(x)=g(x)-g(a)~. Moreover $x-a\neq0$: we can divide the numerator and the denominator by ~x-a~ without changing the quotient. This gives the required equality.

   b. As ~x~ gets close to ~a~, the first rate of change gets close to ~f'(a)~ and the second to ~g'(a)~, by definition of the derivative at a point. Since $g'(a)\neq0$, the property on the limit of a quotient applies:

      $$\lim_{x\to a}\dfrac{f(x)}{g(x)}=\dfrac{f'(a)}{g'(a)}$$

2.
   a. Let ~f(x)=x^2+x-6~ and ~g(x)=x^2-4~. We have ~f(2)=4+2-6=0~ and ~g(2)=4-4=0~: this is the form $\dfrac{0}{0}$. Moreover ~f'(x)=2x+1~ and ~g'(x)=2x~, so ~f'(2)=5~ and ~g'(2)=4~, which is not zero. By the rule:

      $$\lim_{x\to2}\dfrac{x^2+x-6}{x^2-4}=\dfrac{5}{4}$$

   b. We have ~x^2+x-6=(x-2)(x+3)~ and ~x^2-4=(x-2)(x+2)~. For $x\neq2$, we cancel ~x-2~:

      $$\dfrac{x^2+x-6}{x^2-4}=\dfrac{x+3}{x+2}$$

      As ~x~ gets close to ~2~, this quotient gets close to $\dfrac{5}{4}$: we find the same result.

   c. Let $f(x)=\sqrt{x}-1$ and ~g(x)=x^3-1~. We have ~f(1)=g(1)=0~, $f'(x)=\dfrac{1}{2\sqrt{x}}$ and ~g'(x)=3x^2~. So $f'(1)=\dfrac{1}{2}$ and ~g'(1)=3~, which is not zero:

      $$\lim_{x\to1}\dfrac{\sqrt{x}-1}{x^3-1}=\dfrac{1}{2}\times\dfrac{1}{3}=\dfrac{1}{6}$$

   d. The numerator and the denominator are zero at ~1~. Their derivatives are $nx^{n-1}$ and $mx^{m-1}$, which equal ~n~ and ~m~ at ~1~. Since $m\neq0$:

      $$\lim_{x\to1}\dfrac{x^n-1}{x^m-1}=\dfrac{n}{m}$$

3. As ~x~ gets close to ~1~, the numerator gets close to ~2~ and the denominator to ~3~, which is not zero. So the limit is **$\dfrac{2}{3}$**.

   The derivatives of ~x+1~ and ~x+2~ are both equal to ~1~: their quotient is ~1~, which is not the limit. The rule does not apply, because **this is not a $\dfrac{0}{0}$ form**: the numerator and the denominator are not zero at ~1~. Always check this condition before differentiating.

4.
   a. Since ~f(a)=g(a)=0~:

      $$\begin{align*} k(a) &= 0\times g(x)-0\times f(x)=0 \\ k(x) &= f(x)g(x)-g(x)f(x)=0 \end{align*}$$

   b. The numbers ~f(x)~ and ~g(x)~ are constants, so:

      $$k'(t)=f'(t)\times g(x)-g'(t)\times f(x)$$

      The function ~k~ is differentiable and $k(a)=k(x)$. By Rolle's theorem, there is a number ~c~ strictly between ~a~ and ~x~ such that $k'(c)=0$, that is:

      $$f'(c)\times g(x)=g'(c)\times f(x)$$

      The numbers ~x~ and ~c~ are close to ~a~ and different from ~a~, so $g(x)\neq0$ and $g'(c)\neq0$. We divide both sides by $g(x)\times g'(c)$:

      $$\dfrac{f(x)}{g(x)}=\dfrac{f'(c)}{g'(c)}$$

   c. The number ~c~ is trapped between ~a~ and ~x~. As ~x~ gets close to ~a~, **~c~ also gets close to ~a~**, without being equal to ~a~. So $\dfrac{f'(c)}{g'(c)}$ gets close to ~L~. But this quotient is equal to $\dfrac{f(x)}{g(x)}$. So:

      $$\lim_{x\to a}\dfrac{f(x)}{g(x)}=L$$

5.
   a. ~f(1)=1-3+2=0~ and ~g(1)=1-2+1=0~. Moreover ~f'(x)=3x^2-3~ and ~g'(x)=2x-2~, so ~f'(1)=0~ and ~g'(1)=0~: the simple rule does not apply. For $x\neq1$:

      $$\dfrac{f'(x)}{g'(x)}=\dfrac{3(x-1)(x+1)}{2(x-1)}=\dfrac{3(x+1)}{2}$$

      Near ~1~, ~g(x)=(x-1)^2~ and ~g'(x)=2(x-1)~ are zero only at ~1~: the general rule applies. As ~x~ gets close to ~1~, $\dfrac{3(x+1)}{2}$ gets close to ~3~, so:

      $$\lim_{x\to1}\dfrac{x^3-3x+2}{x^2-2x+1}=3$$

   b. We expand:

      $$\begin{align*} (x-1)^2(x+2) &= (x^2-2x+1)(x+2) \\ &= x^3-3x+2 \end{align*}$$

      So, for $x\neq1$, the quotient is equal to $\dfrac{(x-1)^2(x+2)}{(x-1)^2}=x+2$, which gets close to ~3~ as ~x~ gets close to ~1~: the result is confirmed.

   c. We have $f'(x)=\dfrac{1}{\sqrt{x}}-1=\dfrac{1-\sqrt{x}}{\sqrt{x}}$. Since ~g(x)=x^2-2x+1~, we have ~g'(x)=2x-2=2(x-1)~. For $x\neq1$:

      $$\begin{align*} \dfrac{f'(x)}{g'(x)} &= \dfrac{1-\sqrt{x}}{\sqrt{x}}\times\dfrac{1}{2(\sqrt{x}-1)(\sqrt{x}+1)} \\ &= -\dfrac{1}{2\sqrt{x}(1+\sqrt{x})} \end{align*}$$

      because $\dfrac{1-\sqrt{x}}{\sqrt{x}-1}=-1$.

   d. We have $f(1)=2-1-1=0$ and ~g(1)=0~, and ~g~ and ~g'~ are zero only at ~1~: the general rule applies. As ~x~ gets close to ~1~, $\sqrt{x}$ gets close to ~1~, so $2\sqrt{x}(1+\sqrt{x})$ gets close to ~4~:

      $$\lim_{x\to1}\dfrac{2\sqrt{x}-x-1}{(x-1)^2}=-\dfrac{1}{4}$$
