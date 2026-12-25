Moving forward ~7~ days does not change the day of the week, so we count the days keeping only the remainders after division by ~7~.

1. The numbers ~a-b~ and ~c-d~ are multiples of ~7~: there are integers ~k~ and ~p~ such that ~a-b=7k~ and ~c-d=7p~. Then:

   $$\begin{align*} (a+c)-(b+d) &= (a-b)+(c-d) \\ &= 7k+7p \\ &= 7(k+p) \end{align*}$$

   This is a multiple of ~7~, so $a+c\equiv b+d\ [7]$. So, in a sum, we can replace each number by its remainder.

   **The shifts.** We have $31\equiv3\ [7]$, $30\equiv2\ [7]$ and $28\equiv0\ [7]$. We start from ~0~ in January. We add ~3~ after a month of ~31~ days, ~2~ after a month of ~30~ days and ~0~ after February. We subtract ~7~ as soon as we reach ~7~ or more.

   | Month | Jan. | Feb. | Mar. | Apr. | May | June |
   | --- | --- | --- | --- | --- | --- | --- |
   | $m$ | $0$ | $3$ | $3$ | $6$ | $1$ | $4$ |

   | Month | July | Aug. | Sept. | Oct. | Nov. | Dec. |
   | --- | --- | --- | --- | --- | --- | --- |
   | $m$ | $6$ | $2$ | $5$ | $0$ | $3$ | $5$ |

2. We first find the code of 1 January of the year ~2000+n~, then the code of the day we want.

   **The 29 Februaries.** From 2000 to 2099, the leap years are the years ~2000+4k~, where ~k~ is a natural number: the only year that is a multiple of ~100~ is 2000, which is a leap year. We count those strictly before the year ~2000+n~.

   If the year ~2000+n~ is a leap year, then ~n=4q~ and ~k~ goes from ~0~ to ~q-1~: there are ~q~ of them. Otherwise, ~n=4q+r~ with ~r=1~, ~2~ or ~3~, and ~k~ goes from ~0~ to ~q~: there are ~q+1~ of them.

   **1 January.** Since $365=52\times7+1$, we have $365\equiv1\ [7]$: each year moves us forward one day, and each 29 February one more day. We start from code ~0~. So the code of 1 January is congruent to ~n+q~ if the year is a leap year, and to ~n+q+1~ otherwise.

   **The day we want.** We then move forward ~m~ days (keeping only the remainder) to reach the 1st of the month, then ~j-1~ days. In a leap year, from March onwards, we move forward one more day, because of 29 February.

   Not a leap year:

   $$(n+q+1)+m+(j-1)=j+m+n+q$$

   Leap year, in January or February:

   $$(n+q)+m+(j-1)=j+m+n+q-1$$

   Leap year, from March onwards:

   $$(n+q)+m+(j-1)+1=j+m+n+q$$

   In all three cases, we get the number ~C~ of the method. The code is between ~0~ and ~6~: it is **the remainder when ~C~ is divided by ~7~**.

3. **25 December 2026.** We have ~j=25~, ~m=5~, ~n=26~ and ~q=6~, because $26=4\times6+2$:

   $$C=25+5+26+6=62=8\times7+6$$

   The code is ~6~: it is a **Friday**.

   **A date of birth.** The answer depends on the date. For example, for 5 May 2010: ~C=5+1+10+2=18~. Since $18=2\times7+4$, the code is ~4~: it was a Wednesday.

4. For the 13th of a month, ~j=13~. We let ~K=13+n+q~: this number is the same for every month of the year.

   **Not a leap year.** The code of the 13th is congruent to ~K+m~. By question 1), ~m~ takes all the values from ~0~ to ~6~. The numbers ~K~, ~K+1~, …, ~K+6~ are seven consecutive integers: their remainders after division by ~7~ are ~0~, ~1~, …, ~6~ in some order. One of these remainders is ~6~, the code for Friday.

   **Leap year.** We subtract ~1~ in January and February. For January, this gives ~-1~, and $-1\equiv6\ [7]$; for February, ~2~. So the numbers added to ~K~ are:

   | Jan. | Feb. | Mar. | Apr. | May | June |
   | --- | --- | --- | --- | --- | --- |
   | $6$ | $2$ | $3$ | $6$ | $1$ | $4$ |

   | July | Aug. | Sept. | Oct. | Nov. | Dec. |
   | --- | --- | --- | --- | --- | --- |
   | $6$ | $2$ | $5$ | $0$ | $3$ | $5$ |

   All the values from ~0~ to ~6~ still appear. In both cases, **there is at least one Friday the 13th**.

   **The maximum.** The 13th is a Friday in the months that have one particular value in these tables. The value repeated most often appears three times: ~3~ in a year that is not a leap year (February, March, November), ~6~ in a leap year (January, April, July). So there are **at most three Fridays the 13th** in a year.

   This maximum is reached in 2026: ~K=13+26+6=45~ and $45\equiv3\ [7]$. The months with shift ~3~ give the code ~3+3=6~: February, March and November have a Friday the 13th.
