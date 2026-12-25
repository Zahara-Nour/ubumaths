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

1. Multiplying like a scribe.
   a. Work out ~23*37~ with this method.
   b. Which property of multiplication justifies the method? Explain it on the example of ~13*24~.
2. Writing a whole number with powers of ~2~. The method requires the first factor to be written as a sum of powers of ~2~ that are all different.
   a. Write ~100~ in this way. At each step, take away the largest possible power of ~2~.
   b. Let ~n~ be an integer with ~n>=1~. Let ~2^k~ be the largest power of ~2~ less than or equal to ~n~. So ~2^k<=n<2*2^k~. Show that ~n-2^k<2^k~.
   c. We start again with what is left, ~n-2^k~. Explain why the next power of ~2~ is different from ~2^k~, and why we eventually reach ~0~. What has just been proved?
   d. To write a number in **base two**, go through the powers of ~2~, from the largest one used down to ~1~. Write ~1~ if it is used and ~0~ if it is not. For example, ~5=4+1~ is written 101: ~4~ is used, ~2~ is not, ~1~ is used. Write ~13~ and ~100~ in base two.
3. Dividing like a scribe. We want to divide ~437~ by ~19~.
   a. Double ~19~ several times, without going past ~437~. Then write ~437~ as a sum of results from the table.
   b. Deduce the quotient of ~437~ by ~19~.
   c. With the same table, find the quotient and the remainder when ~450~ is divided by ~19~.
4. The "peasant" version. Write the two factors side by side. On each line, replace the number on the left by its quotient when divided by ~2~, and double the number on the right. Stop when the number on the left is ~1~. Finally, add the numbers on the right on the lines where the number on the left is **odd**.
   a. Copy and complete the table for ~13*24~, then do the addition.

      | Left | Right |
      | --- | --- |
      | $13$ | $24$ |
      | $6$ | $48$ |
      | … | … |
      | … | … |

   b. Work out ~23*37~ with this method.
   c. How many lines are there if the first factor is ~1000~?
5. In Python, `a // 2` gives the quotient when `a` is divided by `2`, and `a % 2` gives the remainder. The function `produit(a, b)` applies the peasant method to two natural numbers.

   ```python
   def produit(a, b):
       s = 0
       while a > 0:
           if a % 2 == 1:
               s = ......
           a = a // 2
           b = ......
       return s
   ```

   a. Fill in the dots.
   b. We run `produit(13, 24)`. Copy and complete the table of the values of the variables.

      | Loops completed | `a` | `b` | `s` |
      | --- | --- | --- | --- |
      | $0$ | $13$ | $24$ | $0$ |
      | $1$ | … | … | … |
      | $2$ | … | … | … |
      | $3$ | … | … | … |
      | $4$ | … | … | … |

   c. At the start of a loop, the values of the variables are ~a~, ~b~ and ~s~. Show that the number ~ab+s~ is the same at the end of the loop. Study two cases: ~a~ even (~a=2m~), then ~a~ odd (~a=2m+1~).
   d. Deduce that the function does return the product of the two starting numbers.
6. The same idea works for powers. We want to calculate ~x^13~, where ~x~ is a number.
   a. How many multiplications are needed if we calculate ~x*x~, then keep multiplying by ~x~ until we reach ~x^13~?
   b. We calculate ~x^2~, then ~x^4=x^2*x^2~, then ~x^8=x^4*x^4~. Finish the calculation of ~x^13~. How many multiplications have been done in all?
