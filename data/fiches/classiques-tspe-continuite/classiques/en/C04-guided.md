A quadratic polynomial does not always have a real root. What about polynomials of degree ~3~, ~5~, ~7~…? There is no simple formula for calculating their roots, but we can prove that there are some, and then locate them. All the coefficients are real numbers, and here a root is a real number ~x~ such that ~P(x)=0~.

1. Degree ~3~. Let ~a~, ~b~, ~c~ be three real numbers and ~P~ the polynomial defined by ~P(x)=x^3+ax^2+bx+c~.
   a. For $x\neq0$, factorise ~P(x)~ by ~x^3~. Deduce the limits of ~P~ at $+\infty$ and at $-\infty$.
   b. Saying that ~P(x)~ tends to $+\infty$ when ~x~ tends to $+\infty$ means that ~P(x)~ exceeds any given real number as soon as ~x~ is large enough. Explain why there are two real numbers ~u~ and ~v~ such that ~u<v~ and $P(u)<0<P(v)$.
   c. Prove that ~P~ has at least one root.
2. The general case. Let ~n~ be an odd natural number and ~P~ a polynomial of degree ~n~.
   a. Explain why we may assume that the coefficient of ~x^n~ is ~1~. We then write:

      $$P(x)=x^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0$$

   b. Prove that ~P~ has at least one root.
   c. Where do we use the fact that ~n~ is odd?
3. Even degree.
   a. Give a polynomial of degree ~2~ that has no real root.
   b. Let ~n>=2~ be an even integer and ~P~ a polynomial of degree ~n~ in which the coefficient of ~x^n~ is ~1~. We assume that ~P(0)<0~. Prove that ~P~ has at least two roots, one strictly negative and one strictly positive.
4. An example. Consider the polynomial ~P~ defined by ~P(x)=x^5-3x^2+1~.
   a. Calculate ~P(-1)~, ~P(0)~, ~P(1)~ and ~P(2)~. Deduce that ~P~ has at least three roots.
   b. Show that, for every real number ~x~, $P'(x)=x(5x^3-6)$. Prove that the equation $5x^3=6$ has a unique real solution, denoted by $\beta$, and that $1<\beta<2$.
   c. Draw up the table of variations of ~P~. Explain why $P(\beta)<0$, then prove that ~P~ has exactly three roots.
5. Where should we look for the roots? We go back to ~P(x)=x^3+ax^2+bx+c~ and let ~M=1+|a|+|b|+|c|~. Recall that the absolute value of a sum is less than or equal to the sum of the absolute values.
   a. Let ~x~ be a real number such that ~|x|=M~. Using $M\geqslant1$, show that $|ax^2+bx+c|\leqslant(M-1)M^2$.
   b. Deduce that ~P(M)>0~ and that ~P(-M)<0~. In which interval are we sure to find a root?
   c. We accept that this method works for any odd degree: ~M~ is equal to ~1~ plus the sum of the absolute values of the other coefficients. Calculate ~M~ for the polynomial of question 4), then ~P(-M)~ and ~P(M)~.
6. A program. Here is a Python program, written for the polynomial of question 4).

   ```python
   def p(x):
       return x**5 - 3*x**2 + 1

   def dichotomie(u, v, e):
       while v - u > e:
           m = (u+v) / 2
           if p(u) * p(m) <= 0:
               v = m
           else:
               u = m
       return u, v
   ```
   a. Explain the test `p(u) * p(m) <= 0`. What does the function `dichotomie` (bisection) return when ~P(u)~ and ~P(v)~ have opposite signs?
   b. We run `dichotomie(-5, 5, 0.001)`. How many times is the interval cut in half?
   c. Run this program. Which of the three roots do we obtain, and why do we not see the other two?
   d. Which calls of the function give the other two roots? Give an approximate value of each of the three roots to within ~0.001~.
