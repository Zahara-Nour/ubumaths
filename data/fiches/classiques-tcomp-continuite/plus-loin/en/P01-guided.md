In 1225, the Italian mathematician Fibonacci gave the solution of a cubic equation with nine correct decimal places, without saying how he had found it. Bisection takes many steps, because it only looks at the **sign** of the function at the midpoint of the interval. The secant method also uses its **values**, and it is much faster.

1. **Fibonacci's equation.** This is the equation ~x^3+2x^2+10x=20~. For every real number ~x~, let:

   $$f(x)=x^3+2x^2+10x-20$$

   a. Work out ~f'(x)~, then prove that ~f~ is strictly increasing on $\mathbb{R}$.
   b. Work out ~f(1)~ and ~f(2)~. Prove that the equation ~f(x)=0~ has a unique solution $\alpha$ in $\mathbb{R}$, and that $1<\alpha<2$.
   c. We start from the interval $[1\,;2]$. How many bisection steps are needed to obtain an interval of length less than $10^{-9}$?
2. **A tool: the secant.** Let ~a~ and ~b~ be two different real numbers such that $f(a)\neq f(b)$. We replace the graph of ~f~ by a straight line, the **secant** $(AB)$, which passes through the points $A(a\,;f(a))$ and $B(b\,;f(b))$ of the graph. This line crosses the x-axis at a point $C$, whose x-coordinate is written ~c~. If the graph is almost straight, ~c~ is close to the solution we are looking for. The figure shows the idea on an arbitrary function.

   ```courbe
   x: 0 ; 6
   y: -4 ; 8
   grille: 1 ; 2
   f(x) = 2*x-4-0.3*(x-1)*(5-x)   bleu
   s(x) = 2*x-4   orange
   points: A(1 ; -2), B(5 ; 6), C(2 ; 0)
   taille: moyenne
   description: The graph of an arbitrary function, the secant through the points A and B of this graph, and the point C where the secant crosses the x-axis. The graph crosses this axis a little further to the right.
   ```

   a. Express the gradient of the line $(AB)$, then prove that:

      $$c=b-\dfrac{f(b)\times(b-a)}{f(b)-f(a)}$$

   b. We take the function ~f~ of question 1), with ~a=1~ and ~b=2~. Work out ~c~ as a fraction, then ~f(c)~ to within $10^{-3}$. Is the number ~c~ smaller or greater than $\alpha$?
3. **We start again.** We keep the last two numbers obtained, and we draw the next secant. So let ~x_0=1~, ~x_1=2~ and, for every integer ~n>=1~, as long as the last two terms are different:

   $$x_{n+1}=x_n-\dfrac{f(x_n)\times(x_n-x_{n-1})}{f(x_n)-f(x_{n-1})}$$

   a. Complete the program so that `secante(n)` prints the ~n~ terms ~x_2~, ~x_3~, …, $x_{n+1}$.

      ```python
      def f(x):
          return x**3+2*x**2+10*x-20

      def secante(n):
          a = 1
          b = 2
          for k in range(n):
              d = f(b) - f(a)
              c = .........
              a = .........
              b = .........
              print(c)
      ```

   b. Run `secante(5)`. Give the values of ~x_2~ to ~x_6~, rounded to $10^{-10}$.
   c. Let ~v~ be the rounded value of ~x_6~. Work out $f(v-10^{-9})$ and $f(v+10^{-9})$ with Python. Deduce that ~v~ is an approximate value of $\alpha$ to within $10^{-9}$. Compare with question 1) c).
4. **Why is it so fast?** There is a simple proof for another equation: ~x^2=5~. Let ~g(x)=x^2-5~ and $r=\sqrt{5}$. Here, the secant passes through the points of the graph of ~g~ with x-coordinates ~a~ and ~b~, and ~c~ is given by the formula of question 2) a), where ~g~ replaces ~f~.
   a. Let ~a~ and ~b~ be two different, strictly positive real numbers. Prove that:

      $$c=\dfrac{ab+5}{a+b}$$

      $$c-r=\dfrac{(a-r)(b-r)}{a+b}$$

   b. Suppose also that ~a>=2~ and ~b>=2~. Prove the following two results:

      $$c-2=\dfrac{(a-2)(b-2)+1}{a+b}$$

      $$|c-r|\leqslant\dfrac{|a-r|\times|b-r|}{4}$$

      Deduce that ~c>2~.
   c. We start from ~u_0=2~ and ~u_1=3~, and we work out each new term with the secant of the previous two. We accept that two consecutive terms are never equal. Work out ~u_2~, ~u_3~, ~u_4~ and ~u_5~ as fractions, then their distances from $\sqrt{5}$. Why are all the terms greater than or equal to ~2~?
   d. Let ~p~ and ~m~ be two natural numbers. Suppose that the distances of two consecutive terms from $\sqrt{5}$ are less than $10^{-p}$ and $10^{-m}$. Prove that the distance of the next term is less than $10^{-(p+m)}$. Put this result into a sentence about the number of decimal places.
   e. We return to Fibonacci's equation. Taking ~x_6~ as the value of $\alpha$, work out the distances between $\alpha$ and the terms ~x_3~, ~x_4~ and ~x_5~. Do we find the same rule? Is this a proof?
5. **A precaution.**
   a. Let ~h(x)=x^3-4x+1~. We want to solve ~h(x)=0~ starting from ~a=0~ and ~b=2~. Work out ~h(0)~ and ~h(2)~. What happens? Work out ~h(1)~ and prove that the equation nevertheless has at least two solutions in $[0\,;2]$.
   b. **The remedy: false position.** We return to the function ~f~. We start from two numbers ~a<b~ such that ~f(a)<0<f(b)~, and we work out ~c~ with the secant. Out of $[a\,;c]$ and $[c\,;b]$, we keep the interval where ~f~ changes sign, and we start again with its endpoints. Prove that:

      $$c=a+(b-a)\times\dfrac{-f(a)}{f(b)-f(a)}$$

      Deduce that ~a<c<b~. Why is division by zero now impossible?
   c. Here is the program for this method, to be written below the function `f`. Run `fausse_position(12)`. Which endpoint never changes?

      ```python
      def fausse_position(n):
          a = 1
          b = 2
          for k in range(n):
              d = f(b) - f(a)
              c = b - f(b)*(b-a)/d
              if f(c) < 0:
                  a = c
              else:
                  b = c
              print(k+1, a, b)
      ```

   d. For $\alpha$, take the last value printed by `secante(6)`. How many calculations of ~c~ does false position need for the distance between ~c~ and $\alpha$ to be less than $10^{-9}$? Compare the three methods.
