A quadratic polynomial does not always have a real root. What about polynomials of degree ~3~, ~5~, ~7~…? There is no simple formula for calculating their roots, but we can prove that there are some, and then locate them. All the coefficients are real numbers, and here a root is a real number ~x~ such that ~P(x)=0~.

1. Prove that every polynomial of odd degree has at least one real root. Begin by explaining why we may assume that the coefficient of the term of highest degree is ~1~, and say where the word “odd” is used.
2. Can a polynomial of even degree have no real root? Prove that, if ~P~ is a polynomial of even degree in which the coefficient of the term of highest degree is ~1~ and if ~P(0)<0~, then ~P~ has at least two roots, one strictly negative and one strictly positive.
3. An example. Consider the polynomial ~P~ defined by ~P(x)=x^5-3x^2+1~. Prove that ~P~ has exactly three real roots.
4. Where should we look for the roots? Let ~n~ be an odd integer and ~P~ a polynomial of the form:

   $$P(x)=x^n+a_{n-1}x^{n-1}+\cdots+a_1x+a_0$$

   Let:

   $$M=1+|a_{n-1}|+\cdots+|a_1|+|a_0|$$

   Recall that the absolute value of a sum is less than or equal to the sum of the absolute values.
   a. Prove that ~P(-M)<0~ and that ~P(M)>0~.
   b. Write a Python program that uses bisection to trap a root of the polynomial of question 3) in an interval of width at most ~0.001~, starting from the interval $[-M\,;M]$. Which of the three roots do we obtain, and why? Also find an approximate value of the other two to within ~0.001~.
