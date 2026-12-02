The function ~f~ is increasing and maps $[0\,;2]$ into itself: an induction shows that the sequence is increasing and bounded above by ~2~, so it converges. Since ~f~ is continuous, its limit $\ell$ satisfies $\ell=f(\ell)$.

1.
   a. $f=\sqrt{v}$ with $v(x)=2+x$, which is strictly positive on $[0\,;2]$. So ~f~ is differentiable on $[0\,;2]$ and:

      ~~f'(x)=1/(2sqrt(2+x))~~

      ~f'(x)>0~ on $[0\,;2]$: ~f~ is increasing on $[0\,;2]$.

   b. ~f(0)=sqrt(2)~ and ~f(2)=sqrt(4)=2~. If ~0<=x<=2~, since ~f~ is increasing on $[0\,;2]$:

      ~~f(0)<=f(x)<=f(2)~~

      so ~sqrt(2)<=f(x)<=2~, and therefore ~0<=f(x)<=2~: ~f(x)~ belongs to $[0\,;2]$.

2. Start from ~u_0=0~ on the x-axis. Go up vertically to ~C_f~: the y-coordinate of the point reached is ~f(u_0)=u_1~. Move horizontally to the line ~d~: the point reached has x-coordinate ~u_1~, which we bring down to the x-axis. Repeat from ~u_1~, then from ~u_2~.

   ```courbe
   x: -0.25 ; 2.5
   y: -0.25 ; 2.5
   grille: 0.5 ; 0.5
   taille: grande
   u(0) = 0 ; u(n+1) = sqrt(2+u(n)) pour n de 0 à 3   rouge   escalier   termes   nom=C_f
   description: Cobweb diagram of the sequence: from u0 = 0, go up to the curve, across to the line y = x, and so on; the terms u1 ≈ 1.41, u2 ≈ 1.85 and u3 ≈ 1.96 get closer and closer to 2.
   ```

   We get $u_1\approx1.41$, $u_2\approx1.85$ and $u_3\approx1.96$. Conjecture: the sequence ~(u_n)~ is increasing and converges to ~2~, the x-coordinate of the point where ~C_f~ and ~d~ meet.

3. For every natural number ~n~, let ~P(n)~ be the statement "~0<=u_n<=u_{n+1}<=2~".

   **Base case**: ~u_0=0~ and ~u_1=sqrt(2)~, with $\sqrt{2}\approx1.41$. So ~0<=0<=sqrt(2)<=2~: ~P(0)~ is true.

   **Inductive step**: let ~n~ be a natural number such that ~P(n)~ is true, that is ~0<=u_n<=u_{n+1}<=2~. The numbers ~0~, ~u_n~, ~u_{n+1}~ and ~2~ lie in $[0\,;2]$, where ~f~ is increasing, so:

   ~~f(0)<=f(u_n)<=f(u_{n+1})<=f(2)~~

   that is ~sqrt(2)<=u_{n+1}<=u_{n+2}<=2~. Since ~0<=sqrt(2)~, we get ~0<=u_{n+1}<=u_{n+2}<=2~: ~P(n+1)~ is true.

   **Conclusion**: ~P(0)~ is true and the statement is hereditary; so, for every natural number ~n~, ~0<=u_n<=u_{n+1}<=2~.

4.
   a. By question 3), the sequence ~(u_n)~ is increasing (~u_n<=u_{n+1}~) and bounded above by ~2~. An increasing sequence that is bounded above converges: ~(u_n)~ converges to a limit $\ell$. Since ~0<=u_n<=2~ for every ~n~, taking limits in the inequalities gives $0\leqslant\ell\leqslant2$.

   b. ~u_n~ tends to $\ell$ and ~f~ is continuous at $\ell$, so ~f(u_n)~ tends to $f(\ell)$. But ~f(u_n)=u_{n+1}~ also tends to $\ell$. Since a limit is unique, $\ell=f(\ell)$.

   c. $\ell=\sqrt{2+\ell}$ with $\ell\geqslant0$. Squaring (both sides are positive):

      $$\begin{align*} \ell^2 &= 2+\ell \\ \ell^2-\ell-2 &= 0 \\ (\ell-2)(\ell+1) &= 0 \end{align*}$$

      So $\ell=2$ or $\ell=-1$. Since $\ell\geqslant0$, we reject $-1$: **the sequence ~(u_n)~ converges to ~2~**, which confirms the conjecture.
