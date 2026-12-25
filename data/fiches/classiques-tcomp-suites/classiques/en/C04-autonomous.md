In the far north of Canada, lynx feed mainly on snowshoe hares. The fur records of the Hudson's Bay Company show that the two populations rise and fall in a cycle of about ten years. Can a simple model produce such a cycle?

In this model, whose coefficients are made up, ~u_n~ is the number of hares, in thousands, and ~v_n~ the number of lynx, in hundreds, after ~n~ months. We are given ~u_0=40~, ~v_0=10~ and, for every natural number ~n~:

$$\begin{align*} u_{n+1} &= u_n+0.05u_n-0.005u_n\times v_n \\ v_{n+1} &= v_n-0.05v_n+0.001u_n\times v_n \end{align*}$$

1. Explain the role of each term in these relations. What would become of each species without the other? State after how many months the hares alone would have doubled, and after how many months half of the lynx alone would have disappeared.
2. Suppose that ~u_n~ and ~v_n~ are strictly positive. Study the sign of $u_{n+1}-u_n$ and that of $v_{n+1}-v_n$. Deduce the non-zero starting populations that would stay constant: this is the **equilibrium**. Also explain why the populations can follow a cycle, and why the lynx maximum comes after the hare maximum.
3. A **peak** is a term greater than both the previous one and the next one. Write a Python program that calculates the terms of ranks ~0~ to ~360~ and prints the hare peaks. Here are the results for both species.

   | Peak | $1$ | $2$ | $3$ |
   | --- | --- | --- | --- |
   | Month (hares) | $67$ | $193$ | $320$ |
   | Hares $u_n$ | $62.5$ | $64.9$ | $67.7$ |
   | Month (lynx) | $95$ | $221$ | $348$ |
   | Lynx $v_n$ | $12.6$ | $13.1$ | $13.7$ |

   Describe the cycle: its length, the delay of the lynx, and how the peaks change in relation to the equilibrium.
4. The hares' food is now limited. The relation for the lynx and the starting populations do not change, but:

   $$u_{n+1}=u_n+0.05u_n\left(1-\dfrac{u_n}{100}\right)-0.005u_n\times v_n$$

   Here are the first three hare peaks.

   | Peak | $1$ | $2$ | $3$ |
   | --- | --- | --- | --- |
   | Month (hares) | $122$ | $310$ | $498$ |
   | Hares $u_n$ | $57.7$ | $50.8$ | $50.1$ |

   Find the new equilibrium, then make a conjecture. What happens to the equilibrium if the food supply is doubled, by replacing ~100~ with ~200~? Which species benefits?
