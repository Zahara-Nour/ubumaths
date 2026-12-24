We translate the model into a relation between three consecutive terms, we work out the terms with a Python list, then we find the sum by making terms cancel out.

1.
   a. Each month, the pairs already there are those of the previous month. The pairs that give birth are those that were present two months earlier.

      | Month | $3$ | $4$ | $5$ | $6$ |
      | ----- | --- | --- | --- | --- |
      | Pairs already there | $1$ | $2$ | $3$ | $5$ |
      | Pairs born this month | $1$ | $1$ | $2$ | $3$ |
      | Total $f_n$ | $2$ | $3$ | $5$ | $8$ |

   b. In month ~n+2~, no rabbit has died: the ~f_{n+1}~ pairs of the previous month are still there. Moreover, the pairs that produce a new pair are those born in month ~n~ or earlier: there are ~f_n~ of them, so ~f_n~ births. In all, **~f_{n+2}=f_{n+1}+f_n~**.
   c. By adding the last two terms each time, we obtain:

      $$1,\ 1,\ 2,\ 3,\ 5,\ 8,\ 13,\ 21,\ 34,\ 55,\ 89,\ 144$$

      After one year, there are **~f_{12}=144~ pairs**.

2. ~f_2-f_1=0~ and ~f_3-f_2=1~: the difference is not constant, so the sequence **is not arithmetic**. $\dfrac{f_2}{f_1}=1$ and $\dfrac{f_3}{f_2}=2$: the quotient is not constant, so the sequence **is not geometric**.

3.
   a. We append to the list the sum of its last two elements. In Python, `L[-1]` is the last element and `L[-2]` the one before it.

      ```python
      def fibonacci(n):
          L = [1, 1]
          for k in range(n - 2):
              L.append(L[-1] + L[-2])
          return L
      ```

      You can also write `L[k] + L[k + 1]`.

   b. `fibonacci(17)` returns a list that ends with `987, 1597`. The terms increase from position ~2~ onwards, so the first term strictly greater than ~1000~ is **~f_{17}=1597~**, in position ~17~.

4. We work out $\dfrac{8}{5}$, $\dfrac{34}{21}$, $\dfrac{89}{55}$ and $\dfrac{144}{89}$:

   | $n$ | $5$ | $8$ | $10$ | $11$ |
   | --- | --- | --- | ---- | ---- |
   | Quotient | $1.600$ | $1.619$ | $1.618$ | $1.618$ |

   The quotients **seem to get closer and closer to a number near ~1.618~**. This number is called the golden ratio.

5.
   a. For every integer ~k>=1~, ~f_{k+2}=f_{k+1}+f_k~. Subtracting ~f_{k+1}~ from both sides, we obtain ~f_k=f_{k+2}-f_{k+1}~.
   b. We write this equality for ~k~ from ~1~ to ~n~:

      $$\begin{align*} f_1 &= f_3-f_2 \\ f_2 &= f_4-f_3 \\ f_3 &= f_5-f_4 \\ &\ \,\vdots \\ f_n &= f_{n+2}-f_{n+1} \end{align*}$$

      We add the left-hand sides and the right-hand sides. On the right, ~f_3~ appears once with the sign $+$ and once with the sign $-$: these two terms cancel out. Step by step, the same happens to ~f_4~, ~f_5~, up to ~f_{n+1}~. Only ~f_{n+2}-f_2~ is left. Since ~f_2=1~:

      $$S_n=f_{n+2}-1$$

      For example, ~S_5=1+1+2+3+5=12~ and ~f_7-1=13-1=12~.

6. For instance, the model assumes that no rabbit dies. You could also mention: each litter has exactly one male and one female, there is always enough space and food, every pair breeds every month.
