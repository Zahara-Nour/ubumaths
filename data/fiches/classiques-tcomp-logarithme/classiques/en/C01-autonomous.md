In 1614, the Scotsman John Napier published a table of logarithms. It replaced the long multiplications of astronomers and navigators with additions. How is this possible?

We build a table of numbers: $t_0=1$ and, for every natural number ~n~, $t_{n+1}=1.001\,t_n$. We say that ~n~ is the **position** of $t_n$ in the table. Here is an extract, rounded to the nearest $10^{-5}$.

| Position $n$ | $t_n$ |
| --- | --- |
| $693$ | $1.99901$ |
| $694$ | $2.00101$ |
| $1\,099$ | $2.99952$ |
| $1\,100$ | $3.00252$ |
| $1\,791$ | $5.99008$ |
| $1\,792$ | $5.99607$ |
| $1\,793$ | $6.00207$ |

1. Show that $t_{n+1}=t_n+\dfrac{t_n}{1\,000}$ and say why these terms are easy to calculate by hand. Express $t_n$ in terms of ~n~. What are the positions of the terms closest to ~2~ and to ~3~? Recover, approximately, the product $2\times3$ by adding two positions. Explain why the method works and give the error made.
2. Let ~h>0~. We replace the common ratio ~1.001~ with ~1+h~: the term in position ~n~ is $(1+h)^n$. For ~x>0~, we still call the real number $R_h(x)=\dfrac{\ln(x)}{\ln(1+h)}$ the position of ~x~ in the table. To keep convenient values, we multiply it by ~h~: let $L_h(x)=h\,R_h(x)$. Show that $L_h(ab)=L_h(a)+L_h(b)$ for ~a>0~ and ~b>0~. Calculate $L_h(2)$, to the nearest $10^{-4}$, for ~h=0.1~, ~h=0.01~ and ~h=0.001~. Find the limit of $L_h(x)$ as ~h~ tends to ~0~, and interpret it.
3. The logarithm published by Napier is not $\ln$. In today's notation, it is the function ~N~ defined on $]0\,;10^7]$ by $N(x)=10^7\ln\left(\dfrac{10^7}{x}\right)$.
   a. Study the variations of ~N~, its limit at ~0~ and its value at $10^7$.
   b. Let ~a~, ~b~, ~c~ and ~d~ be in $]0\,;10^7]$. Show that $\dfrac{a}{b}=\dfrac{c}{d}$ if and only if $N(a)-N(b)=N(c)-N(d)$.
   c. Show that $\ln(X)\leqslant X-1$ for every ~X>0~. Deduce that $1\leqslant N(9\,999\,999)\leqslant\dfrac{10^7}{9\,999\,999}$.
4. We are given $\ln(2)\approx0.69315$, and a table shows $\ln(1.41)\approx0.34359$ and $\ln(1.42)\approx0.35066$. Without using a square root on the calculator, give two bounds for $\sqrt{2}$. Then, by replacing the curve of $\ln$ between these two lines with a chord, give an approximate value of $\sqrt{2}$ to the nearest $10^{-4}$.
5. Find all the functions ~f~ that are differentiable on $]0\,;+\infty[$ and such that ~f(xy)=f(x)+f(y)~ for all ~x>0~ and ~y>0~. You may fix ~y~ and differentiate the function $x\mapsto f(xy)$. Conclude.
