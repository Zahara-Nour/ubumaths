In 1614, the Scotsman John Napier published a table of logarithms. It replaced the long multiplications of astronomers and navigators with additions. How is this possible?

1. The idea. The table gives the first powers of ~2~. We say that ~n~ is the **position** of ~2^n~ in the table.

   | Position $n$ | $2^n$ |
   | --- | --- |
   | $0$ | $1$ |
   | $1$ | $2$ |
   | $2$ | $4$ |
   | $3$ | $8$ |
   | $4$ | $16$ |
   | $5$ | $32$ |
   | $6$ | $64$ |
   | $7$ | $128$ |
   | $8$ | $256$ |
   | $9$ | $512$ |
   | $10$ | $1\,024$ |

   a. Read the positions of ~16~ and ~64~ in the table, then add them. Which term has this sum as its position? Check that it is $16\times64$.
   b. Which property of powers explains this result?
   c. In the same way, calculate $512\div32$ without doing a division.
   d. Can $3\times5$ be calculated with this table? What is its weakness?
2. A finer table. Let $t_0=1$ and, for every natural number ~n~, $t_{n+1}=1.001\,t_n$. The position of $t_n$ in the table is ~n~.
   a. Show that $t_{n+1}=t_n+\dfrac{t_n}{1\,000}$. Why are these terms easy to calculate by hand? Express $t_n$ in terms of ~n~.
   b. Using the natural logarithm, show that ~694~ is the smallest integer ~n~ such that $t_n\geqslant2$.
   c. Here is an extract from the table, rounded to the nearest $10^{-5}$.

      | Position $n$ | $t_n$ |
      | --- | --- |
      | $693$ | $1.99901$ |
      | $694$ | $2.00101$ |
      | $1\,099$ | $2.99952$ |
      | $1\,100$ | $3.00252$ |
      | $1\,791$ | $5.99008$ |
      | $1\,792$ | $5.99607$ |
      | $1\,793$ | $6.00207$ |

      What is the position of the term closest to ~2~? And of the term closest to ~3~? Add these two positions and read the term obtained. What do we recover, and with what error?
3. Where does $\ln$ come from? Let ~h>0~. We replace the common ratio ~1.001~ with ~1+h~: the term in position ~n~ is $(1+h)^n$. For ~x>0~, we still call the real number $R_h(x)=\dfrac{\ln(x)}{\ln(1+h)}$ the position of ~x~ in the table.
   a. Check that the position of $(1+h)^n$ is indeed ~n~. Show that $R_h(ab)=R_h(a)+R_h(b)$ for ~a>0~ and ~b>0~.
   b. The finer the table, the larger the positions. To keep convenient values, we multiply them by ~h~: let $L_h(x)=h\,R_h(x)$. Calculate $L_h(2)$, to the nearest $10^{-4}$, for ~h=0.1~, ~h=0.01~ and ~h=0.001~.
   c. Recognise $\dfrac{\ln(1+h)}{h}$ as a rate of change of the function $\ln$. Deduce the limit of this quotient as ~h~ tends to ~0~, then those of $L_h(2)$ and of $L_h(x)$, for ~x>0~. Interpret.
4. Napier's logarithm. The one that Napier published is not $\ln$. In today's notation, it is the function ~N~ defined on $]0\,;10^7]$ by $N(x)=10^7\ln\left(\dfrac{10^7}{x}\right)$.
   a. Calculate $N(10^7)$. Study the variations of ~N~ and its limit at ~0~.
   b. Calculate $N(1)$. Is it always true that $N(ab)=N(a)+N(b)$? Show that, for ~a~ and ~b~ in $]0\,;10^7]$, $N\left(\dfrac{ab}{10^7}\right)=N(a)+N(b)$.
   c. Let ~a~, ~b~, ~c~ and ~d~ be in $]0\,;10^7]$. Show that $\dfrac{a}{b}=\dfrac{c}{d}$ if and only if $N(a)-N(b)=N(c)-N(d)$.
   d. Using the tangent to the curve of $\ln$ at the point with ~x~-coordinate ~1~, show that $\ln(X)\leqslant X-1$ for every ~X>0~. By choosing $X=\dfrac{9\,999\,999}{10^7}$, then $X=\dfrac{10^7}{9\,999\,999}$, show that $1\leqslant N(9\,999\,999)\leqslant\dfrac{10^7}{9\,999\,999}$.
5. Using a table. We are given $\ln(2)\approx0.69315$, $\ln(3)\approx1.09861$ and $\ln(7)\approx1.94591$.
   a. Calculate an approximate value of $\ln(84)$ using only these data. To know the logarithms of all the integers, why is it enough to calculate those of the prime numbers?
   b. Express $\ln(\sqrt{2})$ in terms of $\ln(2)$ and give an approximate value of it. A table shows $\ln(1.41)\approx0.34359$ and $\ln(1.42)\approx0.35066$. Deduce two bounds for $\sqrt{2}$.
   c. Between these two lines of the table, we replace the curve of $\ln$ with the chord joining the two points. What approximate value of $\sqrt{2}$ do we obtain, to the nearest $10^{-4}$? With what operation does the table replace a square root?
6. Are there other functions that turn products into sums? Let ~f~ be a function that is differentiable on $]0\,;+\infty[$ and such that ~f(xy)=f(x)+f(y)~ for all ~x>0~ and ~y>0~.
   a. Show that ~f(1)=0~.
   b. Let ~y>0~ be fixed. By differentiating the function $x\mapsto f(xy)$ in two ways, show that $y\,f'(xy)=f'(x)$. Let ~k=f'(1)~. Deduce that $f'(y)=\dfrac{k}{y}$.
   c. Let $g(x)=f(x)-k\ln(x)$ for ~x>0~. Show that ~g~ is constant. Deduce ~f~, then conclude.
