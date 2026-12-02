The function ~f~ is increasing and maps $[0\,;2]$ into itself: an induction shows that the sequence is increasing and bounded above by ~2~, so it converges. Since ~f~ is continuous, its limit $\ell$ satisfies $\ell=f(\ell)$.

1. Start from ~u_0=0~, go up to ~C_f~ (y-coordinate ~u_1=f(u_0)~), move horizontally to the line ~d~ and come down to the x-axis to read ~u_1~; then repeat.

   ```courbe
   x: -0.25 ; 2.5
   y: -0.25 ; 2.5
   grille: 0.5 ; 0.5
   taille: grande
   u(0) = 0 ; u(n+1) = sqrt(2+u(n)) pour n de 0 à 3   rouge   escalier   termes   nom=C_f
   description: Cobweb diagram of the sequence: from u0 = 0, go up to the curve, across to the line y = x, and so on; the terms u1 ≈ 1.41, u2 ≈ 1.85 and u3 ≈ 1.96 get closer and closer to 2.
   ```

   Conjecture: ~(u_n)~ is increasing and converges to ~2~, the x-coordinate of the point where ~C_f~ and ~d~ meet.

2. ~f~ is increasing on $[0\,;2]$: $f=\sqrt{v}$ with $v(x)=2+x>0$, and ~f'(x)=1/(2sqrt(2+x))>0~.

   By induction, let ~P(n)~ be "~0<=u_n<=u_{n+1}<=2~".

   **Base case**: ~u_0=0~ and ~u_1=sqrt(2)~, so ~0<=0<=sqrt(2)<=2~: ~P(0)~ is true.

   **Inductive step**: if ~0<=u_n<=u_{n+1}<=2~, since ~f~ is increasing on $[0\,;2]$, ~f(0)<=f(u_n)<=f(u_{n+1})<=f(2)~, that is ~sqrt(2)<=u_{n+1}<=u_{n+2}<=2~, so ~0<=u_{n+1}<=u_{n+2}<=2~: ~P(n+1)~ is true.

   **Conclusion**: for every natural number ~n~, ~0<=u_n<=u_{n+1}<=2~.

3. The sequence ~(u_n)~ is increasing and bounded above by ~2~: it converges to a limit $\ell$, with $0\leqslant\ell\leqslant2$ by taking limits.

   ~f~ is continuous at $\ell$: ~f(u_n)~ tends to $f(\ell)$; but ~f(u_n)=u_{n+1}~ tends to $\ell$. So $\ell=f(\ell)$, that is $\ell=\sqrt{2+\ell}$. Both sides being positive: $\ell^2=2+\ell$, that is $(\ell-2)(\ell+1)=0$. Since $\ell\geqslant0$, **the sequence ~(u_n)~ converges to ~2~**.
