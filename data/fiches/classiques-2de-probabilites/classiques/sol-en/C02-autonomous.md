The idea is to see which families are still possible after each piece of information, then to count among them.

1. The four types of family are assumed to be equally likely.

   - Only one type has two girls, GG: **$P(D)=\dfrac{1}{4}$**.
   - If the elder child is a girl, GG and GB are left: **$P_A(D)=\dfrac{1}{2}$**.
   - If there is at least one girl, GG, GB and BG are left: **$P_M(D)=\dfrac{1}{3}$**.

   With ~400~ families, we get these numbers:

   | | GG | GB | BG | BB | Total |
   | --- | --- | --- | --- | --- | --- |
   | The elder child is a girl | $100$ | $100$ | $0$ | $0$ | $200$ |
   | At least one girl | $100$ | $100$ | $100$ | $0$ | $300$ |

   We find $P_A(D)=\dfrac{100}{200}=\dfrac{1}{2}$ and $P_M(D)=\dfrac{100}{300}=\dfrac{1}{3}$ again.

   **The two pieces of information do not keep the same families**: the first eliminates the BG families, the second keeps them.

2. Let $O$ be the event "a girl opens the door". We take the ~400~ families again. In a GG family, a girl always opens the door. In a GB or BG family, a girl opens the door one time in two on average.

   | | GG | GB | BG | BB | Total |
   | --- | --- | --- | --- | --- | --- |
   | A girl opens | $100$ | $50$ | $50$ | $0$ | $200$ |

   Among these ~200~ families, ~100~ have two girls: **$P_O(D)=\dfrac{100}{200}=\dfrac{1}{2}$**.

   This is not $P_M(D)$, because a GB or BG family sends a girl to open the door only one time in two. Half of these families disappear from the total, whereas all the GG families stay. **The probability depends on how we learnt the information.**

3. We represent a girl by ~1~ and a boy by ~0~. We count the families with at least one girl and, among them, those with two.

   ```python
   from random import randint

   def frequency(n):
       one = 0
       two = 0
       for k in range(n):
           elder = randint(0, 1)
           younger = randint(0, 1)
           if elder + younger >= 1:
               one = one + 1
               if elder + younger == 2:
                   two = two + 1
       return two / one
   ```

   We divide by the number of families with at least one girl, and not by ~n~. The result should be **close to $P_M(D)=\dfrac{1}{3}$**. For example, a call to `frequency(10000)` returned about ~0.338~.
