"Don't put all your eggs in one basket." What really changes when we share our eggs between several baskets, or our money between several investments?

1. The eggs. We share ~12~ eggs between ~k~ baskets, with the same number of eggs in each basket. Each basket falls with probability ~0.1~, independently of the others. When a basket falls, all its eggs break. Let $C_k$ be the number of broken eggs.
   a. A single basket: give the distribution of $C_1$, then calculate its expected value, its variance and its standard deviation.
   b. We number the ~k~ baskets. Let $T_i$ be the random variable equal to ~1~ if basket number ~i~ falls, and ~0~ otherwise. Express $C_k$ in terms of the $T_i$. Deduce that $E(C_k)=1.2$ and that $V(C_k)=\dfrac{12.96}{k}$.
   c. Calculate the standard deviation of $C_2$, then that of $C_{12}$. Comment.
2. Losing everything, or losing a little. We compare ~1~, ~2~ and ~12~ baskets.
   a. Calculate, in each case, the probability of breaking all the eggs.
   b. Calculate, in each case, the probability of breaking at least one egg. What do we gain, and what do we lose, by sharing the eggs?
3. The money. Here is a very simplified model, which is not advice. When we put $1\,000$ € into it for a year, an investment earns ~150~ € with probability $\dfrac{1}{2}$, and loses ~50~ € otherwise. Let ~X~ be the gain in euros, negative in the case of a loss.
   a. Calculate $E(X)$, $V(X)$ and the standard deviation of ~X~.
   b. We share the $1\,000$ € equally between ~n~ independent investments, with the same distribution. The total gain is $G_n=\dfrac{X_1+X_2+\ldots+X_n}{n}$, where $X_1$, $X_2$, …, $X_n$ are independent and have the same distribution as ~X~. Calculate the expected value, the variance and the standard deviation of $G_n$.
4. Losing money. Let ~S~ be the number of winning investments among the ~n~.
   a. Show that $G_n=\dfrac{200S}{n}-50$. Deduce that we lose money exactly when $S<\dfrac{n}{4}$.
   b. Calculate the probability of losing money for ~n=1~, ~n=2~, ~n=4~, then, with a calculator, for ~n=20~.
   c. Using the Bienaymé-Chebyshev inequality, show that $P(G_n\leqslant 0)\leqslant\dfrac{4}{n}$. From how many investments onwards can we be sure, with this inequality, that $P(G_n\leqslant 0)\leqslant 0.05$?
5. Two unequal investments. Two other independent investments have gains ~Y~ and ~Z~, expressed as a percentage of the amount invested. They have the same expected value; the standard deviation of ~Y~ is ~3~ and that of ~Z~ is ~4~. We put a share ~t~ of our money into the first one and the rest, ~1-t~, into the second one ($0\leqslant t\leqslant 1$). Let ~v(t)~ be the variance of the gain $tY+(1-t)Z$.
   a. Show that $v(t)=25t^2-32t+16$.
   b. Find the share ~t~ that makes this variance as small as possible. What is the standard deviation of the gain then? Comment.
6. A crucial assumption. All the baskets are in the same cart, and it is the cart that tips over; or a crisis hits all the investments in the same way. In question 3), we take $X_1=X_2=\ldots=X_n$. What is $V(G_n)$ then? Conclude.
