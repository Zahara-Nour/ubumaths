To solve an equation when there is no formula, we can replace a graph by its tangent lines: this is **Newton's method**. In a few steps, it gives dozens of correct decimals. Why is it so fast?

**Reminder of the method.** We look for a solution $\alpha$ of an equation ~f(x)=0~, where ~f~ is a differentiable function. We start from a number ~x_0~ close to $\alpha$. We draw the tangent line to the graph of ~f~ at the point with ~x~-coordinate ~x_0~: it crosses the ~x~-axis at a point, whose ~x~-coordinate is called ~x_1~. We start again from ~x_1~ to obtain ~x_2~, and so on.

```figure
fenetre: -0.4 ; 3.6 ; -1.7 ; 4.2
axes: oui
graduations: non
taille: moyenne
description: Graph of an increasing convex function, which crosses the x-axis at α. The tangent line at the point with x-coordinate x₀ crosses the x-axis at x₁, between α and x₀.
---
pour i de 0 a 32:
    P[i] = point(i/10, (i/10)^2/2 - 1, visible=faux)
pour i de 0 a 31:
    segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
A = point(3, 3.5, etiquette="aucune", couleur="orange")
B = point(3, 0, etiquette="aucune", couleur="noir")
C = point(1.8333, 0, etiquette="aucune", couleur="orange")
D = point(1.4142, 0, etiquette="aucune", couleur="bleu")
droite(A, C, couleur="orange", epaisseur=2)
segment(A, B, couleur="noir", trait="tirets")
texte(3, -0.35, "x₀", couleur="noir")
texte(2.02, -0.35, "x₁", couleur="noir")
texte(1.25, 0.32, "α", couleur="noir")
```

For every natural number ~n~, let $d_n=x_n-\alpha$ be the **gap** between ~x_n~ and the solution we are looking for.

1. **The formula.** Let ~n~ be a natural number. Suppose that $f'(x_n)\neq0$. Write an equation of the tangent line to the graph of ~f~ at the point with ~x~-coordinate ~x_n~, then prove that:

   $$x_{n+1}=x_n-\dfrac{f(x_n)}{f'(x_n)}$$

2. **Observing.** We apply the method to the equation ~x^2-2=0~, whose positive solution is $\alpha=\sqrt{2}$, starting from ~x_0=2~.
   a. Prove that $x_{n+1}=\dfrac{1}{2}\left(x_n+\dfrac{2}{x_n}\right)$.
   b. An ordinary Python number has only about ~16~ correct digits. The `decimal` module lets us ask for more, here ~60~. `Decimal(2)` is the number ~2~ written with this precision and `Decimal(2).sqrt()` is its square root. The function `ecarts(n)` (*écarts* means gaps) displays the gaps from ~d_0~ to ~d_n~; `:.1e` asks for scientific notation with a single digit after the point.

      ```python
      from decimal import Decimal, getcontext
      getcontext().prec = 60

      def ecarts(n):
          r = Decimal(2).sqrt()
          x = Decimal(2)
          for k in range(n + 1):
              print(k, f"{x - r:.1e}")
              x = (x + 2 / x) / 2
      ```

      The call `ecarts(6)` gives these results:

      | $n$ | $d_n$ (rounded value) |
      | :-: | :-: |
      | $0$ | $5.9\times10^{-1}$ |
      | $1$ | $8.6\times10^{-2}$ |
      | $2$ | $2.5\times10^{-3}$ |
      | $3$ | $2.1\times10^{-6}$ |
      | $4$ | $1.6\times10^{-12}$ |
      | $5$ | $9.0\times10^{-25}$ |
      | $6$ | $2.9\times10^{-49}$ |

      A gap of the order of $10^{-p}$ corresponds to about ~p~ correct decimals. How does the number of correct decimals change from one step to the next, from ~n=2~ onwards?
3. **The theorem.** Consider a function ~f~ that is twice differentiable on an interval $[\alpha\,;b]$, with $f(\alpha)=0$. Suppose that there are two strictly positive numbers ~r~ and ~M~ such that, for every ~x~ in $[\alpha\,;b]$:

   - $f'(x)\geqslant r$: the graph goes up, with a gradient always at least equal to ~r~;
   - $0\leqslant f''(x)\leqslant M$: ~f~ is convex, and its gradient does not increase too fast.

   We choose a number ~a~ in $[\alpha\,;b]$. The number ~f'(a)~ is the gradient of the tangent line at the point with ~x~-coordinate ~a~. Let ~c~ be the ~x~-coordinate of the point where this tangent line crosses the ~x~-axis: ~c~ is the number that Newton's method gives when starting from ~a~.
   a. Prove that ~f(a)=f'(a)(a-c)~.
   b. Using the position of the graph relative to this tangent line, prove that $\alpha\leqslant c$. Then prove that $c\leqslant a$.
   c. For every ~x~ in $[\alpha\,;b]$, let:

      $$g(x)=f(x)-f(a)-f'(a)(x-a)-\dfrac{M}{2}(x-a)^2$$

      Work out ~g(a)~, ~g'(x)~, ~g'(a)~ and ~g''(x)~. Prove that ~g~ is concave, then that $g(x)\leqslant0$ for every ~x~ in $[\alpha\,;b]$.
   d. By taking $x=\alpha$, prove that:

      $$f'(a)(c-\alpha)\leqslant\dfrac{M}{2}(a-\alpha)^2$$

   e. Let $K=\dfrac{M}{2r}$. Deduce that:

      $$0\leqslant c-\alpha\leqslant K(a-\alpha)^2$$

   f. Suppose that $K\leqslant1$ and that the gap $a-\alpha$ is less than or equal to $10^{-p}$, where ~p~ is a natural number. What can we say about the new gap $c-\alpha$? Explain the title of the exercise.
4. **An equation without a formula.** Let ~h~ be the function defined on $\mathbb{R}$ by ~h(x)=e^x+x-3~.
   a. Prove that the equation ~h(x)=0~ has a unique solution $\alpha$ in the interval $[0\,;1]$. Using ~h(0.7)~, prove that $0.7<\alpha<1$.
   b. Prove that, for every ~x~ in $[\alpha\,;1]$, $h'(x)\geqslant2$ and $0\leqslant h''(x)\leqslant e$. Which value of ~K~ can we take in question 3) e)? Check that ~K<1~.
   c. We apply Newton's method to ~h~ starting from ~x_0=1~. Prove by induction that $\alpha\leqslant x_n\leqslant1$ for every natural number ~n~. Deduce that $0\leqslant d_{n+1}\leqslant d_n^2$.
   d. Prove by induction that, for every natural number ~n~:

      $$d_n\leqslant0.3^{2^n}$$

      The exponent is ~2^n~: the first upper bounds are ~0.3~, ~0.3^2~, ~0.3^4~ and ~0.3^8~.
   e. With a calculator, deduce an upper bound for ~d_4~, then an upper bound for ~d_5~.
   f. Complete the function `newton(n)`, which returns an approximate value of ~x_n~ (*pente* means gradient). With the `decimal` module, `x.exp()` is the exponential of `x`. Run `newton(5)` and deduce an approximate value of $\alpha$.

      ```python
      from decimal import Decimal, getcontext
      getcontext().prec = 30

      def newton(n):
          x = Decimal(1)
          for k in range(n):
              h = x.exp() + x - 3
              pente = ............
              x = x - h / pente
          return x
      ```

   g. The bisection method starts from the interval $[0\,;1]$, which contains $\alpha$, and cuts it in half at each step, keeping the half that contains $\alpha$. What is the length of the interval after ~n~ steps? With a calculator, find how many steps are needed for this length to be less than $1.9\times10^{-17}$. Compare with Newton's method.
5. **When a condition is missing.** We apply the method to the equation ~x^2=0~, whose solution is $\alpha=0$, starting from ~x_0=1~.
   a. Prove that $x_{n+1}=\dfrac{x_n}{2}$, then express ~x_n~ in terms of ~n~.
   b. By how much is the gap ~d_n~ divided at each step? Does the number of correct decimals double?
   c. Which condition of question 3) is not satisfied by the square function on $[0\,;1]$?
