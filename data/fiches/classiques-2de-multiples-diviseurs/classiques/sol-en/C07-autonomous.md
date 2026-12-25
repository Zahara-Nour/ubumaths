Two populations come out together when the number of years that have passed is a common multiple of their two cycles. So we look for the smallest non-zero common multiple.

1.
   a. The population with a ~17~-year cycle comes out after ~17k~ years, where ~k~ is an integer with ~k>=1~. The other one comes out in the same year if ~17k~ is a multiple of ~13~.

      Now ~17k=13k+4k~, and ~13k~ is a multiple of ~13~. If ~17k~ is a multiple of ~13~, then ~4k=17k-13k~ is the difference of two multiples of ~13~: it is a multiple of ~13~.

      For ~k~ from ~1~ to ~12~, ~4k~ is ~4~, ~8~, ~12~, ~16~, ~20~, ~24~, ~28~, ~32~, ~36~, ~40~, ~44~ and ~48~. None of these numbers is a multiple of ~13~: they do not come out together.

      For ~k=13~, ~17k=17*13~ is a multiple of ~13~. So **we must wait ~17*13=221~ years**. Since ~2024+221=2245~, they will next come out together **in 2245**.

   b. ~18~ is not a multiple of ~12~, but ~36=18*2=12*3~ is a multiple of both. These populations would come out together **every ~36~ years**: this is much more frequent.

2.
   a. We write the Euclidean division: ~n*p=q*M+r~, with ~0<=r<M~. Then ~r=n*p-q*M~.

      The numbers ~n*p~ and ~q*M~ are multiples of ~n~, so their difference ~r~ is too. In the same way, ~r~ is a multiple of ~p~. So ~r~ is a common multiple of ~n~ and ~p~, strictly less than ~M~. But ~M~ is the smallest non-zero common multiple. So ~r=0~, and **~n*p=q*M~ is a multiple of ~M~**.

   b. Since ~M~ is a multiple of ~n~ and of ~p~, there are two integers ~s~ and ~t~ such that ~M=n*s~ and ~M=p*t~.

      We replace ~M~ by ~n*s~: ~n*p=q*n*s~. We divide by ~n~: ~p=q*s~, so ~q~ divides ~p~.

      We replace ~M~ by ~p*t~: ~n*p=q*p*t~. We divide by ~p~: ~n=q*t~, so ~q~ divides ~n~.

      Since ~n~ is prime, ~q=1~ or ~q=n~. But ~q~ divides ~p~, so ~q<=p<n~: the case ~q=n~ is impossible. So ~q=1~, and **~M=n*p~**.

      For example, for ~n=17~ and ~p=13~, we find ~221~ again.

3. We write the years in which each population comes out.

   ~17~-year cycle: 2021, 2038, 2055, 2072, 2089.

   ~13~-year cycle: 2024, 2037, 2050, 2063, 2076, 2089.

   They will first come out together in 2089. Then we must wait ~221~ years, by question 1). Since ~2089+221=2310~, **the first two times will be in 2089 and in 2310**.
