In the far north of Canada, lynx feed mainly on snowshoe hares. The fur records of the Hudson's Bay Company show that the two populations rise and fall in a cycle of about ten years. Can a simple model produce such a cycle?

In this model, whose coefficients are made up, ~u_n~ is the number of hares, in thousands, and ~v_n~ the number of lynx, in hundreds, after ~n~ months. We are given ~u_0=40~, ~v_0=10~ and, for every natural number ~n~:

$$\begin{align*} u_{n+1} &= u_n+0.05u_n-0.005u_n\times v_n \\ v_{n+1} &= v_n-0.05v_n+0.001u_n\times v_n \end{align*}$$

1. Understanding the model.
   a. Suppose that there are no lynx: ~v_n=0~ for every ~n~. What type of sequence is ~(u_n)~? After how many months has the number of hares doubled?
   b. Suppose that there are no hares: ~u_n=0~ for every ~n~. What type of sequence is ~(v_n)~? What is its limit? After how many months has half of the lynx population disappeared?
   c. Explain why the product $u_n\times v_n$ appears in both relations, with a $-$ sign in one and a $+$ sign in the other.
2. Increases and decreases. We go back to the two populations together.
   a. Calculate ~u_1~, ~v_1~, ~u_2~ and ~v_2~.
   b. Show that $u_{n+1}-u_n=0.005u_n(10-v_n)$ and that $v_{n+1}-v_n=0.001v_n(u_n-50)$.
   c. Suppose that ~u_n~ and ~v_n~ are strictly positive. Under what condition does the number of hares increase between months ~n~ and ~n+1~? What about the number of lynx?
   d. For which starting populations, both non-zero, are the sequences ~(u_n)~ and ~(v_n)~ constant? This is the **equilibrium**.
3. Telling the story of the cycle. We start from a month when there are many hares (~u_n~ is greater than ~50~) and few lynx (~v_n~ is less than ~10~). Using question 2) c), describe what happens next. Why does the number of lynx reach its maximum **after** the number of hares does?
4. Calculating the terms. A **peak** is a term greater than both the previous one and the next one.
   a. Write a Python program that builds the lists `U` and `V` of the terms of ranks ~0~ to ~360~, then prints the ranks and the values of the peaks of `U`. Be careful: $v_{n+1}$ is calculated with ~u_n~, not with $u_{n+1}$.
   b. A program of this kind gives the following peaks.

      | Peak | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- |
      | Month (hares) | $67$ | $193$ | $320$ |
      | Hares $u_n$ | $62.5$ | $64.9$ | $67.7$ |
      | Month (lynx) | $95$ | $221$ | $348$ |
      | Lynx $v_n$ | $12.6$ | $13.1$ | $13.7$ |

      How many years does a cycle last? How many months separate a hare peak from the lynx peak that follows it?
   c. Over these ~360~ months, do the populations seem to approach the equilibrium?
5. A second model. The hares' food is now limited. The relation for the lynx and the starting populations do not change, but:

   $$u_{n+1}=u_n+0.05u_n\left(1-\dfrac{u_n}{100}\right)-0.005u_n\times v_n$$

   a. Show that $u_{n+1}-u_n=0.005u_n(10-0.1u_n-v_n)$. Deduce the new equilibrium, where both populations are non-zero.
   b. Here are the first three hare peaks. What conjecture can be made? Has it been proved?

      | Peak | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- |
      | Month (hares) | $122$ | $310$ | $498$ |
      | Hares $u_n$ | $57.7$ | $50.8$ | $50.1$ |

   c. The food supply is doubled: ~100~ is replaced with ~200~ in the relation. Find the equilibrium. Which species benefits?
