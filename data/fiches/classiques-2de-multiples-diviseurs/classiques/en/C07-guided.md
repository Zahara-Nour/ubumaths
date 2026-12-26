In North America, some cicadas spend almost all their lives underground. In a given population, they all come out in the same year; then it takes ~13~ years, or ~17~ years depending on the species, for the next generation to come out.

1. Coming out together. In 2024, a population with a ~13~-year cycle and a population with a ~17~-year cycle came out in the same year. We want to know how many years it will take for this to happen again.
   a. The population with a ~17~-year cycle comes out again after ~17k~ years, where ~k~ is an integer with ~k>=1~. By writing ~17k=13k+4k~, show that ~17k~ is a multiple of ~13~ if and only if ~4k~ is a multiple of ~13~.
   b. Check that ~4k~ is not a multiple of ~13~ for ~k~ from ~1~ to ~12~.
   c. Deduce the number of years to wait, then the year in which they will next come out together.
2. A hypothesis about predators. Biologists have suggested an explanation, which is still debated: these cycles may help the cicadas to avoid predators that are numerous every ~p~ years. Suppose that cicadas with an ~n~-year cycle come out in a year when the predators are numerous. The number of years until the next meeting is the **smallest non-zero common multiple** of ~n~ and ~p~. For example, for ~n=12~ and ~p=5~, it is ~60~.
   a. Copy and complete the table of these numbers of years.

      | | $p=2$ | $p=3$ | $p=4$ | $p=5$ | $p=6$ |
      | --- | --- | --- | --- | --- | --- |
      | $n=12$ | $12$ | $12$ | $12$ | $60$ | $12$ |
      | $n=13$ | … | … | … | … | … |
      | $n=14$ | $14$ | $42$ | $28$ | $70$ | $42$ |
      | $n=15$ | … | … | … | … | … |
      | $n=16$ | $16$ | $48$ | $16$ | $80$ | $48$ |
      | $n=17$ | … | … | … | … | … |
      | $n=18$ | $18$ | $18$ | $36$ | $90$ | $18$ |

   b. What happens when the number in the table is equal to ~n~? Which values of ~n~ avoid this situation for all the predators in the table?
3. The general case. Let ~n~ be a prime number and ~p~ an integer such that ~1<p<n~. Let ~M~ be the smallest non-zero common multiple of ~n~ and ~p~. We are going to prove that ~M=n*p~.
   a. We write the Euclidean division of ~n*p~ by ~M~: ~n*p=q*M+r~, with ~0<=r<M~. Show that ~r~ is a multiple of ~n~ and of ~p~.
   b. Deduce that ~r=0~.
   c. Since ~M~ is a multiple of ~n~ and of ~p~, there are two integers ~s~ and ~t~ such that ~M=n*s~ and ~M=p*t~. Show that ~p=q*s~ and ~n=q*t~.
   d. Deduce that ~q=1~, then conclude. Use this to find the result of question 1) c) again.
4. In Python, `m % p` gives the remainder when `m` is divided by `p`, and `!=` means "different from". The function `rencontre(n, p)` must return the smallest non-zero common multiple of `n` and `p`.

   ```python
   def rencontre(n, p):
       m = n
       while ...... :
           m = ......
       return m
   ```

   a. Fill in the dots.
   b. Give the successive values of `m` when `rencontre(17, 5)` is run.
   c. Why can we be sure that the loop stops?
5. Another population with a ~17~-year cycle came out in 2021. We compare it with the population with a ~13~-year cycle that came out in 2024.
   a. Write the years in which each population comes out, up to 2090. When will they first come out together?
   b. When will they come out together the next time?
6. After how many years would two populations with ~12~-year and ~18~-year cycles, which came out in the same year, come out together again? Compare with question 1).
