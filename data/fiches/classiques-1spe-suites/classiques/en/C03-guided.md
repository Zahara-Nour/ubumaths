At the start of the first month, a pair of young rabbits is placed in an enclosure. We assume that a pair born in a given month is adult the next month, then produces one new pair every month from the month after that. We also assume that no rabbit dies.

For every integer ~n>=1~, let ~f_n~ be the number of pairs present during month ~n~. So ~f_1=1~ and ~f_2=1~.

1. Setting up the model.
   a. Complete the table.

      | Month | $3$ | $4$ | $5$ | $6$ |
      | ----- | --- | --- | --- | --- |
      | Pairs already there | $1$ | … | … | … |
      | Pairs born this month | $1$ | … | … | … |
      | Total $f_n$ | $2$ | … | … | … |

   b. Explain why, for every integer ~n>=1~, ~f_{n+2}=f_{n+1}+f_n~.
   c. Work out the number of pairs after one year, that is ~f_{12}~.
2. Is the sequence ~(f_n)~ arithmetic? Is it geometric? Justify.
3. The function `fibonacci(n)` must return the list of the first `n` terms of the sequence, for `n` at least equal to ~2~.

   ```python
   def fibonacci(n):
       L = [1, 1]
       for k in range(n - 2):
           L.append(.........)
       return L
   ```

   a. Fill in the dotted gaps.
   b. Using this function, find the first term of the sequence strictly greater than ~1000~ and its position.
4. Work out, to the nearest ~0.001~, the quotients $\dfrac{f_{n+1}}{f_n}$ for ~n~ equal to ~5~, ~8~, ~10~ and ~11~. What can you conjecture?
5. A sum. Let $S_n=f_1+f_2+\ldots+f_n$.
   a. Justify that, for every integer ~k>=1~, ~f_k=f_{k+2}-f_{k+1}~.
   b. By writing this equality for ~k~ from ~1~ to ~n~ and adding, show that ~S_n=f_{n+2}-1~.
6. Give one assumption of this model that is not realistic.
