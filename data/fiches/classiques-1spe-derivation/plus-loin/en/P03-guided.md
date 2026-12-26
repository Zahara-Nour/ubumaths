A car travels ~75~ km in ~30~ minutes. Must it have been moving, at one moment at least, at a speed of exactly ~150~ km/h? Two theorems, studied after secondary school, provide the answer.

**What we assume.** Let ~a~ and ~b~ be two numbers such that ~a<b~, and let ~f~ be a differentiable function on $[a\,;b]$. Its curve can be drawn without lifting the pencil, and it has a highest point and a lowest point: the function ~f~ has a maximum and a minimum on $[a\,;b]$.

**Reminder.** If a differentiable function has a maximum or a minimum at a number ~c~ lying **strictly between** ~a~ and ~b~, then ~f'(c)=0~.

**Rolle's theorem.** If ~f~ is differentiable on $[a\,;b]$ and if ~f(a)=f(b)~, then there is at least one number ~c~ strictly between ~a~ and ~b~ such that ~f'(c)=0~.

1. Proof of Rolle's theorem. Let ~f~ be a differentiable function on $[a\,;b]$ such that ~f(a)=f(b)~.
   a. Suppose that the maximum or the minimum of ~f~ is reached at a number ~c~ strictly between ~a~ and ~b~. What is the value of ~f'(c)~?
   b. Suppose instead that the maximum and the minimum of ~f~ are reached only at ~a~ or at ~b~. Prove that they are equal. What can be said about the function ~f~? Conclude.
2. An example and a trap.
   a. Let ~f(x)=x(x-4)^2~ on $[0\,;4]$. Check that ~f(0)=f(4)~. Expand ~f(x)~, work out ~f'(x)~, then find the number ~c~ of Rolle's theorem.
   b. Let $g(x)=|x|$ on $[-1\,;1]$. Check that ~g(-1)=g(1)~. Work out ~g'(x)~ for ~x<0~, then for ~x>0~. Is there a number ~c~ such that ~g'(c)=0~? Why does this not contradict Rolle's theorem?
3. The **mean value theorem**. We no longer assume that ~f(a)=f(b)~. Let ~f~ be a differentiable function on $[a\,;b]$, let $A$ and $B$ be the points of its curve with ~x~-coordinates ~a~ and ~b~, and let ~p~ be the gradient of the secant $(AB)$:

   $$p=\dfrac{f(b)-f(a)}{b-a}$$

   ```courbe
   x: 0 ; 6
   y: 0 ; 5
   grille: 1 ; 1
   f(x) = 4-(x-1)/2-0.08*(x-1)*(5-x)*(7-x) sur [1 ; 5]   bleu
   s(x) = 4-(x-1)/2   orange
   t(x) = 1.863-(x-2.5695)/2   vert pointillé
   points: A(1 ; 4), B(5 ; 2), C(2.5695 ; 1.863)
   taille: moyenne
   description: The curve of a function between the points A and B, the secant (AB) and, dashed, the tangent to the curve at a point C between A and B.
   ```

   For every ~x~ in $[a\,;b]$, let ~g(x)=f(x)-f(a)-p(x-a)~: this is the gap between the curve and the secant.
   a. Work out ~g(a)~ and ~g(b)~.
   b. Express ~g'(x)~ in terms of ~f'(x)~ and ~p~. By applying Rolle's theorem to ~g~, prove that there is at least one number ~c~ strictly between ~a~ and ~b~ such that ~f'(c)=p~.
   c. What can be said about the tangent to the curve at the point with ~x~-coordinate ~c~ and the secant $(AB)$?
4. Two examples. Find the number ~c~ of the mean value theorem:
   a. for the function ~f(x)=x^2~ on any interval $[a\,;b]$;
   b. for the function $f(x)=\dfrac{1}{x}$ on $[1\,;4]$.
5. Three applications.
   a. In class, it is assumed that if ~f'(x)>0~ for every ~x~ in an interval $I$, then ~f~ is strictly increasing on $I$. Prove it: take two numbers ~a<b~ in $I$ and study the sign of ~f(b)-f(a)~.
   b. **Average speed cameras** measure the time taken by a car to go from one point to another on a motorway, where the speed limit is ~130~ km/h. A car travels ~75~ km in ~30~ minutes. Let $d(t)$ be the distance travelled, in km, after ~t~ hours, and suppose that the function ~d~ is differentiable. What does $d'(t)$ represent? Prove that the car was moving at ~150~ km/h at one moment at least.
   c. Let ~x~ be a strictly positive number. By applying the mean value theorem to the square root function on $[x\,;x+1]$, prove that:

      $$\dfrac{1}{2\sqrt{x+1}}<\sqrt{x+1}-\sqrt{x}<\dfrac{1}{2\sqrt{x}}$$

   d. By taking ~x=10000~, prove that $0.00499<\sqrt{10001}-100<0.005$. You may check that $\sqrt{10001}<100.2$.
