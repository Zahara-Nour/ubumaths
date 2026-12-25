A ribbon is marked from ~0~ to ~1~ and laid flat. An identical ribbon is crumpled without being torn, then placed on top of the first one, without sticking out. Is there a point of the crumpled ribbon exactly above its own mark?

For every ~x~ in $[0\,;1]$, let ~f(x)~ be the mark of the flat ribbon that lies under the point ~x~ of the crumpled ribbon. The ribbon is not torn and does not stick out: so we assume that ~f~ is **continuous on $[0\,;1]$** and **takes its values in $[0\,;1]$**. A **fixed point** of ~f~ is a real number ~c~ such that ~f(c)=c~.

1. Prove that ~f~ has at least one fixed point. Interpret this result using the curve of ~f~ and the line with equation ~y=x~.
2. Show with examples that the result can be false if ~f~ is not continuous, then if $[0\,;1]$ is replaced everywhere with $]0\,;1[$, then if $[0\,;1]$ is replaced everywhere with $\mathbb{R}$.
3. The cosine. Recall that the cosine function is continuous on $\mathbb{R}$ (accepted without proof).
   a. Prove that the equation $\cos(x)=x$ has a unique solution ~c~ in $[0\,;1]$, and find two decimal numbers ~0.01~ apart between which it lies.
   b. We set a calculator to radians, start from ~0~ and press the cos key several times. We obtain the sequence ~(u_n)~ defined by $u_0=0$ and, for every natural number ~n~, $u_{n+1}=\cos(u_n)$. Prove that, if this sequence converges, its limit is ~c~.
   c. We are given $c\approx0.7390851332$. Write a Python program that displays the first integer ~n~ such that $|u_n-c|\leqslant10^{-6}$. Have we proved that the sequence converges?
4. Let ~f~ be a function that is continuous on $[0\,;1]$, with values in $\mathbb{R}$. We no longer assume that its values stay in $[0\,;1]$, but we assume that it takes the value ~0~ and the value ~1~. Prove that ~f~ still has at least one fixed point.
