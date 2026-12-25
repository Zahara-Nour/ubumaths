Moving forward ~7~ days does not change the day of the week, so we count the days keeping only the remainders after division by ~7~.

1.
   a. We carry out the divisions:

      $$\begin{align*} 28 &= 4\times7+0 \\ 30 &= 4\times7+2 \\ 31 &= 4\times7+3 \\ 365 &= 52\times7+1 \\ 366 &= 52\times7+2 \end{align*}$$

      So $28\equiv0\ [7]$, $30\equiv2\ [7]$, $31\equiv3\ [7]$, $365\equiv1\ [7]$ and $366\equiv2\ [7]$.

   b. The numbers ~a-b~ and ~c-d~ are multiples of ~7~: there are integers ~k~ and ~p~ such that ~a-b=7k~ and ~c-d=7p~. Then:

      $$\begin{align*} (a+c)-(b+d) &= (a-b)+(c-d) \\ &= 7k+7p \\ &= 7(k+p) \end{align*}$$

      This is a multiple of ~7~, so $a+c\equiv b+d\ [7]$.

   c. There are integers ~k~ and ~p~ such that ~a-b=7k~ and ~b-c=7p~. Then ~a-c=(a-b)+(b-c)=7(k+p)~: this is a multiple of ~7~, so $a\equiv c\ [7]$.

      So, when we count days, we can replace each number by its remainder.

2.
   a. From 1 February to 1 March, there are ~28~ days, and $28\equiv0\ [7]$. So the shift does not change.

   b. We start from ~0~ in January. We add ~3~ after a month of ~31~ days, ~2~ after a month of ~30~ days and ~0~ after February. We subtract ~7~ as soon as we reach ~7~ or more.

      | Month | Jan. | Feb. | Mar. | Apr. | May | June |
      | --- | --- | --- | --- | --- | --- | --- |
      | $m$ | $0$ | $3$ | $3$ | $6$ | $1$ | $4$ |

      | Month | July | Aug. | Sept. | Oct. | Nov. | Dec. |
      | --- | --- | --- | --- | --- | --- | --- |
      | $m$ | $6$ | $2$ | $5$ | $0$ | $3$ | $5$ |

      For example, for May: ~6+2=8~, and $8\equiv1\ [7]$.

3.
   a. Up to 1 January 2011, we have passed the 29 Februaries of 2000, 2004 and 2008: there are **~3~**. Up to 1 January 2012, there are still **~3~**, because the one in 2012 has not come yet.

      **General case.** From 2000 to 2099, the leap years are the years ~2000+4k~, where ~k~ is a natural number: the only year that is a multiple of ~100~ is 2000, which is a leap year. We count those strictly before the year ~2000+n~.

      If the year ~2000+n~ is a leap year, then ~n=4q~. The possible values of ~k~ go from ~0~ to ~q-1~: there are **~q~** of them.

      Otherwise, ~n=4q+r~ with ~r=1~, ~2~ or ~3~. The possible values of ~k~ go from ~0~ to ~q~: there are **~q+1~** of them.

   b. Between the two 1 Januaries, there are ~n~ years of ~365~ days, plus one day for each 29 February. Now $365\equiv1\ [7]$: each year moves us forward one day. We start from code ~0~ (Saturday).

      So if the year is a leap year, the code of 1 January is congruent to **~n+q~**. Otherwise, it is congruent to **~n+q+1~**.

   c. From 1 January to day ~j~ of a month with shift ~m~, we move forward ~m~ days (keeping only the remainder) to reach the 1st of the month, then ~j-1~ days. In a leap year, from March onwards, we move forward one more day, because of 29 February.

      **Not a leap year.** The code is congruent to:

      $$(n+q+1)+m+(j-1)=j+m+n+q$$

      **Leap year, in January or February.** The code is congruent to:

      $$(n+q)+m+(j-1)=j+m+n+q-1$$

      **Leap year, from March onwards.** The code is congruent to:

      $$(n+q)+m+(j-1)+1=j+m+n+q$$

      In all three cases, we get the number ~C~ of the method. The code is between ~0~ and ~6~: it is **the remainder when ~C~ is divided by ~7~**.

4.
   a. **14 July 2011.** We have ~j=14~, ~m=6~, ~n=11~ and ~q=2~:

      $$C=14+6+11+2=33=4\times7+5$$

      The code is ~5~: it was a **Thursday**.

      **29 February 2012.** We have ~j=29~, ~m=3~, ~n=12~ and ~q=3~. The year is a leap year and the month is February, so we subtract ~1~:

      $$C=29+3+12+3-1=46=6\times7+4$$

      The code is ~4~: it was a **Wednesday**.

      **25 December 2026.** We have ~j=25~, ~m=5~, ~n=26~ and ~q=6~:

      $$C=25+5+26+6=62=8\times7+6$$

      The code is ~6~: it is a **Friday**.

   b. The answer depends on the date. For example, for 5 May 2010: ~j=5~, ~m=1~, ~n=10~ and ~q=2~, so ~C=5+1+10+2=18~. Since $18=2\times7+4$, the code is ~4~: it was a Wednesday. For someone born before 2000, the rule in question 5) is needed.

5.
   a. In a hundred years, there are ~100~ years of ~365~ days, plus one day for each 29 February. Among ~100~ consecutive years, ~25~ are multiples of ~4~. Here, they are all leap years, because the only multiple of ~100~ we meet is 2000. We get:

      $$100\times365+25=36\,525$$

   b. We have $36\,525=7\times5217+6$, so $36\,525\equiv6\ [7]$, and $6\equiv-1\ [7]$. So moving forward a hundred years decreases the code by ~1~ (modulo ~7~).

      The other way round, moving back a hundred years **increases it by ~1~**. So we apply the method to the year with the same last two digits, from 2001 to 2099, then add ~1~. The two years are leap years at the same time, so the correction for January and February is the same.

   c. We have ~j=12~, ~m=6~, ~n=98~ and ~q=24~. We add ~1~:

      $$12+6+98+24+1=141=20\times7+1$$

      The code is ~1~: it was a **Sunday**.

6.
   a. For the 13th of a month, ~j=13~. The code is congruent to ~13+m+n+q~, with ~1~ more for the years 1901 to 1999. So we let ~K=13+n+q~, or ~K=14+n+q~ before 2000: this number does not depend on the month, and the code is congruent to **~K+m~**.

      In the tables of question 2) b), the shift ~m~ takes all the values from ~0~ to ~6~. The numbers ~K~, ~K+1~, …, ~K+6~ are seven consecutive integers: their remainders after division by ~7~ are ~0~, ~1~, …, ~6~ in some order. One of these remainders is ~6~, the code for Friday: **there is at least one Friday the 13th**.

   b. We subtract ~1~ in January and February. For January, this gives ~0-1=-1~, and $-1\equiv6\ [7]$; for February, ~3-1=2~. The code of the 13th is still congruent to ~K~ plus a number, which is:

      | Jan. | Feb. | Mar. | Apr. | May | June |
      | --- | --- | --- | --- | --- | --- |
      | $6$ | $2$ | $3$ | $6$ | $1$ | $4$ |

      | July | Aug. | Sept. | Oct. | Nov. | Dec. |
      | --- | --- | --- | --- | --- | --- |
      | $6$ | $2$ | $5$ | $0$ | $3$ | $5$ |

      All the values from ~0~ to ~6~ still appear: **there is at least one Friday the 13th**, as in question 6) a).

   c. The 13th is a Friday in the months that have one particular value of the shift. So we only need to look for the value that is repeated most often. In a year that is not a leap year, it is ~3~, three times (February, March, November). In a leap year, it is ~6~, three times (January, April, July). So there are **at most three Fridays the 13th** in a year.

      In 2026, ~n=26~ and ~q=6~, so ~K=13+26+6=45~, and $45\equiv3\ [7]$. We want ~m~ such that $3+m\equiv6\ [7]$: this is ~m=3~. There are **three Fridays the 13th in 2026: in February, March and November**.

   d. In ~400~ years, the number of days is:

      $$400\times365+97=146\,097$$

      Now $146\,097=7\times20\,871$: this is a multiple of ~7~. So after ~400~ years, the same date falls on the same day of the week. Moreover, the leap years come back in the same places, because adding ~400~ does not change whether a number is a multiple of ~4~, of ~100~ or of ~400~. **The calendar repeats every ~400~ years.**
