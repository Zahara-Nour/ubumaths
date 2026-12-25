A ribbon is marked from ~0~ to ~1~ and laid flat. An identical ribbon is crumpled without being torn, then placed on top of the first one, without sticking out. Is there a point of the crumpled ribbon exactly above its own mark?

For every ~x~ in $[0\,;1]$, let ~f(x)~ be the mark of the flat ribbon that lies under the point ~x~ of the crumpled ribbon. The ribbon is not torn and does not stick out: so we assume that ~f~ is **continuous on $[0\,;1]$** and **takes its values in $[0\,;1]$**. A **fixed point** of ~f~ is a real number ~c~ such that ~f(c)=c~.

1. There is always a fixed point. For every ~x~ in $[0\,;1]$, let ~g(x)=f(x)-x~.
   a. What does the equality ~f(c)=c~ mean for the crumpled ribbon? What is ~g(c)~ then equal to?
   b. Find the sign of ~g(0)~ and the sign of ~g(1)~.
   c. Prove that ~f~ has at least one fixed point.
   d. Interpret this result using the curve of ~f~ and the line with equation ~y=x~.
2. The role of the assumptions. For each of the following functions, show that there is no fixed point and say which assumption is missing.
   a. ~f~ is defined on $[0\,;1]$ by $f(x)=x+\dfrac{1}{2}$ if $0\leqslant x<\dfrac{1}{2}$, and by $f(x)=x-\dfrac{1}{2}$ if $\dfrac{1}{2}\leqslant x\leqslant1$. First check that its values are in $[0\,;1]$.
   b. ~f~ is defined on $]0\,;1[$ by ~f(x)=x^2~.
   c. ~f~ is defined on $\mathbb{R}$ by ~f(x)=x+1~.
3. A case where the fixed point is unique. Let ~f~ be a function that is continuous on $[0\,;1]$, with values in $[0\,;1]$, and decreasing. Show that the function ~g~ of question 1) is strictly decreasing, then that ~f~ has a unique fixed point.
4. The cosine. Recall that the cosine function is continuous on $\mathbb{R}$ (accepted without proof).
   a. Using the unit circle, explain why, on $[0\,;1]$, the cosine function is decreasing and takes its values in $[0\,;1]$. Recall that $1<\dfrac{\pi}{2}$.
   b. Deduce that the equation $\cos(x)=x$ has a unique solution ~c~ in $[0\,;1]$. Find two decimal numbers ~0.01~ apart between which ~c~ lies.
5. The cos key. We set a calculator to radians, start from ~0~ and press the cos key several times. We obtain the sequence ~(u_n)~ defined by $u_0=0$ and, for every natural number ~n~, $u_{n+1}=\cos(u_n)$.
   a. Give approximate values of ~u_1~, ~u_2~, ~u_3~, ~u_4~ and ~u_5~ to the nearest $10^{-4}$.
   b. Prove by induction that, for every natural number ~n~, $0\leqslant u_n\leqslant1$.
   c. We assume that the sequence ~(u_n)~ converges. Prove that its limit is the real number ~c~ of question 4) b).
   d. We are given $c\approx0.7390851332$. Write a Python program that displays the first integer ~n~ such that $|u_n-c|\leqslant10^{-6}$. Have we proved that the sequence converges?
6. Another assumption. Let ~f~ be a function that is continuous on $[0\,;1]$, with values in $\mathbb{R}$. We no longer assume that its values stay in $[0\,;1]$, but we assume that it takes the value ~0~ and the value ~1~. Prove that ~f~ still has at least one fixed point.
