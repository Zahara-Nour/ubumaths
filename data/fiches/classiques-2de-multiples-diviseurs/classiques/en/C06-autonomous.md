In ancient Egypt, scribes multiplied two whole numbers without any multiplication tables: they only needed to know how to double and to add.

Here is their method for ~13*24~. Start from ~24~ and double on each line.

| Number of times | Result |
| --- | --- |
| $1$ | $24$ |
| $2$ | $48$ |
| $4$ | $96$ |
| $8$ | $192$ |

Since ~13=8+4+1~, add the results of lines ~8~, ~4~ and ~1~: ~192+96+24=312~. So ~13*24=312~.

The numbers ~1~, ~2~, ~4~, ~8~, ~16~… are the **powers of ~2~**: $1=2^0$, $2=2^1$, $4=2^2$, and so on.

1. Work out ~23*37~ with this method, then explain why the method gives the right result.
2. The method requires the first factor to be written as a sum of powers of ~2~ that are all different.
   a. Write ~100~ in this way.
   b. Prove that this is possible for every integer ~n>=1~. You may take away from ~n~ the largest possible power of ~2~, then start again with what is left.
3. The Python function `produit(a, b)` calculates a product with a similar method. Reminder: `a // 2` gives the quotient when `a` is divided by `2`, and `a % 2` gives the remainder.

   ```python
   def produit(a, b):
       s = 0
       while a > 0:
           if a % 2 == 1:
               s = s + b
           a = a // 2
           b = 2 * b
       return s
   ```

   a. Give the values of `a`, `b` and `s` at the beginning, then at the end of each loop, when `produit(13, 24)` is run.
   b. At the start of a loop, the values of the variables are ~a~, ~b~ and ~s~. Show that the number ~ab+s~ is the same at the end of the loop. Study two cases.
   c. Deduce that the function always returns the product of the two starting natural numbers.
   d. How many times does `produit(1000, 24)` go round the loop?
