In 1225, the Italian mathematician Fibonacci gave the solution of a cubic equation with nine correct decimal places, without saying how he had found it. Bisection takes many steps, because it only looks at the **sign** of the function at the midpoint of the interval. The secant method also uses its **values**, and it is much faster.

**The tool: the secant.** We are looking for a solution of the equation ~f(x)=0~. Let ~a~ and ~b~ be two different real numbers such that $f(a)\neq f(b)$. We replace the graph of ~f~ by a straight line, the **secant** $(AB)$, which passes through the points $A(a\,;f(a))$ and $B(b\,;f(b))$ of the graph. This line crosses the x-axis at a point $C$, whose x-coordinate is written ~c~. If the graph is almost straight, ~c~ is close to the solution we are looking for.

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

**The method.** We start from two numbers. We work out ~c~ with the secant, then we start again with the **last two** numbers obtained: ~b~ and ~c~, and so on, as long as they are different.

1. **Fibonacci's equation.** This is the equation ~x^3+2x^2+10x=20~. Let ~f(x)=x^3+2x^2+10x-20~ for every real number ~x~.
   a. Prove that the equation ~f(x)=0~ has a unique solution $\alpha$ in $\mathbb{R}$, and that $1<\alpha<2$. How many bisection steps are needed, starting from $[1\,;2]$, to obtain an interval of length less than $10^{-9}$?
   b. Prove that the x-coordinate ~c~ defined above is given by:

      $$c=b-\dfrac{f(b)\times(b-a)}{f(b)-f(a)}$$

   c. We start from ~x_0=1~ and ~x_1=2~, and write ~x_2~, ~x_3~, … for the numbers obtained by the secant method. Write a Python program that prints them. Give ~x_2~ to ~x_6~, rounded to $10^{-10}$.
   d. Prove that the rounded value of ~x_6~ is an approximate value of $\alpha$ to within $10^{-9}$. Compare with bisection.
2. **Why is it so fast?** There is a simple proof for another equation: ~x^2=5~. We apply the method to ~g(x)=x^2-5~, starting from ~u_0=2~ and ~u_1=3~. Let $r=\sqrt{5}$. We accept that two consecutive terms are never equal.
   a. Let ~a~ and ~b~ be two different, strictly positive real numbers. Prove that the secant gives $c=\dfrac{ab+5}{a+b}$, then factorise ~c-r~.
   b. Prove that if ~a>=2~ and ~b>=2~, then ~c>2~. You may write the numerator of ~c-2~ in terms of ~(a-2)(b-2)~.
   c. Let ~p~ and ~m~ be two natural numbers. Suppose that the distances of two consecutive terms from $\sqrt{5}$ are less than $10^{-p}$ and $10^{-m}$. Prove that the distance of the next term is less than $10^{-(p+m)}$. What can be said about the number of decimal places?
   d. Check this rule on ~u_2~, ~u_3~, ~u_4~ and ~u_5~. Does it also seem to be true for Fibonacci's equation? Has this been proved?
3. **A precaution.** Let ~h(x)=x^3-4x+1~. Prove that the equation ~h(x)=0~ has at least two solutions in $[0\,;2]$. However, what happens if we apply the secant method starting from ~0~ and ~2~?
4. **The remedy: false position.** We return to the function ~f~. We start from two numbers ~a<b~ such that ~f(a)<0<f(b)~, and we work out ~c~ with the secant. Out of $[a\,;c]$ and $[c\,;b]$, we keep the interval where ~f~ changes sign, and we start again with its endpoints.
   a. Prove that ~a<c<b~. Why is division by zero now impossible?
   b. Write a program that applies this method to Fibonacci's equation, starting from $[1\,;2]$. Which endpoint never changes?
   c. Take ~x_7~ as the value of $\alpha$. How many calculations of ~c~ are needed for the distance between ~c~ and $\alpha$ to be less than $10^{-9}$? Compare the three methods: bisection, secant, false position.
