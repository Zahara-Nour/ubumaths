The auxiliary function ~q~ turns the rules of the pursuit into an equality between two derivatives of logarithms. This gives ~q~, then the gradient ~p~, then the path.

1.
   a. The points $D\left(x(t)\,;y(t)\right)$ and $M(0\,;vt)$ have different ~x~-coordinates, because $x(t)>0$. The gradient of ~(DM)~ is:

      $$p(t)=\dfrac{y(t)-vt}{x(t)-0}=\dfrac{y(t)-vt}{x(t)}$$

      At time ~0~, the dog is at $A(1\,;0)$: **$p(0)=\dfrac{0-0}{1}=0$**.

   b. Replace $y'(t)$ with $p(t)\,x'(t)$ in the second rule:

      $$\left(x'(t)\right)^2\left(1+\left(p(t)\right)^2\right)=w^2$$

      Since $x'(t)<0$ and ~w>0~, take the negative square root:

      $$\mathbf{x'(t)=-\dfrac{w}{\sqrt{1+\left(p(t)\right)^2}}}$$

   c. As a quotient of differentiable functions, ~p~ is differentiable. Differentiate both sides of the equality, the first one as a product:

      $$p'(t)\,x(t)+p(t)\,x'(t)=y'(t)-v$$

      Now $y'(t)=p(t)\,x'(t)$: this term cancels on both sides. This leaves **$p'(t)\,x(t)=-v$**.

2.
   a. We have $1+\left(p(t)\right)^2>\left(p(t)\right)^2$. The square root function is strictly increasing, so:

      $$\sqrt{1+\left(p(t)\right)^2}>|p(t)|\geqslant-p(t)$$

      So **$q(t)>0$**. Moreover, $p(0)=0$, so **$q(0)=0+\sqrt{1}=1$**.

   b. The derivative of $\sqrt{u}$ is $\dfrac{u'}{2\sqrt{u}}$. With $u=1+p^2$, we have $u'=2pp'$, so:

      $$\begin{align*} q' &= p'+\dfrac{2pp'}{2\sqrt{1+p^2}} \\ &= p'\times\dfrac{\sqrt{1+p^2}+p}{\sqrt{1+p^2}} \\ &= \dfrac{p'\,q}{\sqrt{1+p^2}} \end{align*}$$

      Divide by ~q~, which is not zero: **$\dfrac{q'}{q}=\dfrac{p'}{\sqrt{1+p^2}}$**.

   c. By question 1) c), $p'=-\dfrac{v}{x}$. By question 1) b), $\dfrac{1}{\sqrt{1+p^2}}=-\dfrac{x'}{w}$. So:

      $$\begin{align*} \dfrac{q'}{q} &= \left(-\dfrac{v}{x}\right)\times\left(-\dfrac{x'}{w}\right) \\ &= \dfrac{v}{w}\times\dfrac{x'}{x} \\ &= k\,\dfrac{x'}{x} \end{align*}$$

   d. The functions ~q~ and ~x~ are strictly positive. So the function $t\mapsto\ln(q(t))-k\ln(x(t))$ is differentiable, and its derivative is $\dfrac{q'}{q}-k\,\dfrac{x'}{x}=0$. It is constant on the time interval of the pursuit. At time ~0~, it is equal to $\ln(1)-k\ln(1)=0$. So **$\ln(q(t))=k\ln(x(t))$**.

3.
   a. Multiply ~q~ by $\sqrt{1+p^2}-p$ and recognise a difference of two squares:

      $$\begin{align*} &\left(\sqrt{1+p^2}+p\right)\left(\sqrt{1+p^2}-p\right) \\ &= (1+p^2)-p^2 \\ &= 1 \end{align*}$$

      So **$\dfrac{1}{q}=\sqrt{1+p^2}-p$**. Since $q=\sqrt{1+p^2}+p$, subtracting and adding give:

      $$q-\dfrac{1}{q}=2p$$

      $$q+\dfrac{1}{q}=2\sqrt{1+p^2}$$

      Dividing by ~2~ gives the **two required equalities**.

   b. We have $y-vt=px$. The distance between $D(x\,;y)$ and $M(0\,;vt)$ is:

      $$\begin{align*} DM &= \sqrt{x^2+(y-vt)^2} \\ &= \sqrt{x^2+p^2x^2} \\ &= \sqrt{x^2}\times\sqrt{1+p^2} \end{align*}$$

      Since ~x>0~, $\sqrt{x^2}=x$ and **$DM=x\sqrt{1+p^2}$**.

   c. At time ~0~, the dog is at $A(1\,;0)$, so **~f(1)=0~**. Differentiate $y(t)=f(x(t))$, where the right-hand side is a composite function:

      $$y'(t)=f'(x(t))\times x'(t)$$

      Now $y'(t)=p(t)\,x'(t)$ and $x'(t)\neq0$. Divide by $x'(t)$: **$f'(x(t))=p(t)$**.

4.
   a. By question 2) d), $\ln(q)=\dfrac{1}{2}\ln(x)=\ln(\sqrt{x})$, so **$q=\sqrt{x}$**. By question 3) a), $p=\dfrac{1}{2}\left(\sqrt{x}-\dfrac{1}{\sqrt{x}}\right)$ and, by question 3) c), $f'(x)=p$. Since the ~x~-coordinate of the dog takes all the values in $]0\,;1]$, the equality is true for every ~x~ in this interval:

      $$\mathbf{f'(x)=\dfrac{1}{2}\left(\sqrt{x}-\dfrac{1}{\sqrt{x}}\right)}$$

   b. Let $g(x)=\dfrac{x\sqrt{x}}{3}-\sqrt{x}+\dfrac{2}{3}$. The derivative of $x\sqrt{x}$ is:

      $$1\times\sqrt{x}+x\times\dfrac{1}{2\sqrt{x}}=\sqrt{x}+\dfrac{\sqrt{x}}{2}=\dfrac{3}{2}\sqrt{x}$$

      So:

      $$g'(x)=\dfrac{1}{2}\sqrt{x}-\dfrac{1}{2\sqrt{x}}=f'(x)$$

      The functions ~f~ and ~g~ are two antiderivatives of the same function on the interval $]0\,;1]$: they differ by a constant. Now $g(1)=\dfrac{1}{3}-1+\dfrac{2}{3}=0=f(1)$: this constant is zero, and **$f(x)=\dfrac{x\sqrt{x}}{3}-\sqrt{x}+\dfrac{2}{3}$**.

   c. By questions 3) a) and 3) b), with $q=\sqrt{x}$:

      $$\begin{align*} DM &= \dfrac{x}{2}\left(\sqrt{x}+\dfrac{1}{\sqrt{x}}\right) \\ &= \dfrac{x\sqrt{x}+\sqrt{x}}{2} \end{align*}$$

      As ~x~ tends to ~0~, $\sqrt{x}$ and $x\sqrt{x}$ tend to ~0~. So **~DM~ tends to ~0~** and **~f(x)~ tends to $\dfrac{2}{3}$**. The dog catches up with its owner at the point **$\left(0\,;\dfrac{2}{3}\right)$**.

      The owner has walked $\dfrac{2}{3}$ of a unit, that is, **about ~67~ m**. The dog runs twice as fast for the same time: it has run $\dfrac{4}{3}$ of a unit, that is, **about ~133~ m**.

   d. The clever dog runs in a straight line from $A(1\,;0)$ to $(0\,;d)$, a distance of $\sqrt{1+d^2}$. During this time, the owner walks ~d~. The dog goes twice as fast, so:

      $$\sqrt{1+d^2}=2d$$

      Both sides are positive: the equality is equivalent to $1+d^2=4d^2$, that is, $d^2=\dfrac{1}{3}$. So **$d=\dfrac{1}{\sqrt{3}}\approx0.577$**.

      The owner has walked only about ~58~ m, instead of ~67~ m: **running to the place where the owner will be is quicker than running to the place where the owner is**.

5.
   a. By question 2) d), $\ln(q)=\ln(x)$, so ~q=x~. Then $f'(x)=p$ becomes:

      $$\mathbf{f'(x)=\dfrac{1}{2}\left(x-\dfrac{1}{x}\right)}$$

      An antiderivative of ~x~ is $\dfrac{x^2}{2}$ and an antiderivative of $\dfrac{1}{x}$ on $]0\,;1]$ is $\ln(x)$. So there is a real number ~c~ such that $f(x)=\dfrac{x^2}{4}-\dfrac{\ln(x)}{2}+c$. The condition ~f(1)=0~ gives $\dfrac{1}{4}+c=0$, so $c=-\dfrac{1}{4}$:

      $$\mathbf{f(x)=\dfrac{x^2}{4}-\dfrac{\ln(x)}{2}-\dfrac{1}{4}}$$

   b. As ~x~ tends to ~0~, $\ln(x)$ tends to $-\infty$, so $-\dfrac{\ln(x)}{2}$ tends to $+\infty$, and $\dfrac{x^2}{4}$ tends to ~0~. So **~f(x)~ tends to $+\infty$**: the ~y~-axis is a **vertical asymptote** to the path of the dog.

   c. With ~q=x~, questions 3) a) and 3) b) give:

      $$DM=\dfrac{x}{2}\left(x+\dfrac{1}{x}\right)=\dfrac{x^2+1}{2}$$

      Since ~x>0~, we always have $DM>\dfrac{1}{2}$: **the dog never catches up with its owner**. As ~x~ tends to ~0~, ~DM~ tends to $\dfrac{1}{2}$. So the dog ends up running **almost ~50~ m behind its owner**.

      ```courbe
      x: -0.2 ; 1.2
      y: -0.2 ; 2
      grille: 0.2 ; 0.2
      f(x) = x*sqrt(x)/3-sqrt(x)+2/3 sur [0 ; 1]   bleu
      g(x) = x^2/4-ln(x)/2-1/4 sur ]0 ; 1]   orange
      h(x) = (1-x)/sqrt(3) sur [0 ; 1]   vert pointillé
      taille: grande
      description: Three paths start from the point (1 ; 0). The blue curve, for the dog that is twice as fast, reaches the y-axis at a height of about 0.67. The dotted green segment, for the clever dog, reaches it a little lower, at about 0.58. The orange curve, for the dog that is as fast as its owner, goes up along the y-axis without ever reaching it.
      ```

      In blue, the path of the dog that is twice as fast; in dotted green, that of the clever dog; in orange, that of the dog that is as fast as its owner.
