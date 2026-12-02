Consider the function ~f~ defined on $[0\,;1]$ by ~f(x)=x^3+x-1~. We assume that ~f~ is continuous and differentiable on $[0\,;1]$.

The bisection method consists in cutting the interval $[a\,;b]$ that contains the solution at its midpoint ~m~, keeping the half in which ~f~ changes sign, and starting again.

1. Show that the equation ~f(x)=0~ has a unique solution ~\alpha~ in $[0\,;1]$.
2. Starting from $[0\,;1]$, apply the bisection method by hand until you obtain bounds for ~\alpha~ of width less than ~0.1~. Set out the steps in a table.
3. Complete the following Python function so that it returns bounds for ~\alpha~ of width less than or equal to `e`, then give what `dichotomie(0, 1, 0.1)` returns.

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

4. How many steps are needed, starting from $[0\,;1]$, to get bounds for ~\alpha~ of width less than or equal to ~10^{-3}~?
