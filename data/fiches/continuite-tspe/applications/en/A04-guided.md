Consider the function ~f~ defined on $[0\,;1]$ by ~f(x)=x^3+x-1~. We assume that ~f~ is continuous and differentiable on $[0\,;1]$.

1. Existence and uniqueness of a solution.
   a. Work out ~f'(x)~ and deduce that ~f~ is strictly increasing on $[0\,;1]$.
   b. Work out ~f(0)~ and ~f(1)~, then show that the equation ~f(x)=0~ has a unique solution ~\alpha~ in $[0\,;1]$.
2. The bisection method consists in cutting the interval $[a\,;b]$ that contains ~\alpha~ at its midpoint ~m=(a+b)/2~:

   - if ~f(a)~ and ~f(m)~ have opposite signs (or if ~f(m)=0~), then ~\alpha~ belongs to $[a\,;m]$;
   - otherwise, ~\alpha~ belongs to $[m\,;b]$.

   We start again with the new interval, whose width is half as large.

   a. Starting from $[0\,;1]$, complete the table until you obtain an interval of width less than ~0.1~.

      | Step | Interval $[a\,;b]$ | $m$ | $f(m)$ |
      | ----- | --------------- | --- | ------ |
      | 1 | $[0\,;1]$ | $0.5$ | $-0.375$ |
      | 2 | … | … | … |
      | 3 | … | … | … |
      | 4 | … | … | … |

   b. Deduce bounds for ~\alpha~.
3. We program the method in Python. The function `dichotomie(a, b, e)` returns bounds for ~\alpha~ of width less than or equal to `e`.

   ```python
   def f(x):
       return x**3 + x - 1

   def dichotomie(a, b, e):
       while b - a > e:
           m = (a + b) / 2
           if ............ :
               b = ......
           else:
               a = ......
       return a, b
   ```

   a. Fill in the dotted gaps.
   b. What does the call `dichotomie(0, 1, 0.1)` return?
4. At each step, the width of the interval is divided by ~2~.
   a. Express, in terms of ~n~, the width of the interval obtained after ~n~ steps starting from $[0\,;1]$.
   b. How many steps are needed to get bounds for ~\alpha~ of width less than or equal to ~10^{-3}~?
