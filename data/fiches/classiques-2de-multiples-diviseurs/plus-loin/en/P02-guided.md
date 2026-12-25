We can find the day of the week of a date in our head, without a calendar. The idea: the days of the week come back every ~7~ days, so only the remainders after division by ~7~ matter.

**A new tool: congruence.** Two integers ~a~ and ~b~ are **congruent modulo ~7~** when ~a-b~ is a multiple of ~7~. We write $a\equiv b\ [7]$. *Examples.* $33\equiv5\ [7]$, because $33-5=28=4\times7$. Similarly $6\equiv-1\ [7]$, because ~6-(-1)=7~. Every natural number is congruent to its remainder when divided by ~7~: if ~a=7q+r~, then ~a-r=7q~.

1. Calculating with congruences.
   a. Give the remainder when each of ~28~, ~30~, ~31~, ~365~ and ~366~ is divided by ~7~. Write down the congruences obtained.
   b. Suppose that $a\equiv b\ [7]$ and $c\equiv d\ [7]$. Prove that $a+c\equiv b+d\ [7]$.
   c. Suppose that $a\equiv b\ [7]$ and $b\equiv c\ [7]$. Prove that $a\equiv c\ [7]$.
2. The shifts of the months. The **shift** ~m~ of a month is the remainder, after division by ~7~, of the number of days between 1 January and the 1st of that month. We consider a year that is not a leap year: February has ~28~ days.
   a. Explain why the shifts of February and March are equal.
   b. Complete the two tables, adding the length of the previous month each time. Remember that April, June, September and November have ~30~ days.

      | Month | Jan. | Feb. | Mar. | Apr. | May | June |
      | --- | --- | --- | --- | --- | --- | --- |
      | $m$ | $0$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

      | Month | July | Aug. | Sept. | Oct. | Nov. | Dec. |
      | --- | --- | --- | --- | --- | --- | --- |
      | $m$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

3. A method for the years 2000 to 2099. We give each day a code:

   | Code | $0$ | $1$ | $2$ | $3$ |
   | --- | --- | --- | --- | --- |
   | Day | Saturday | Sunday | Monday | Tuesday |

   | Code | $4$ | $5$ | $6$ |
   | --- | --- | --- | --- |
   | Day | Wednesday | Thursday | Friday |

   1 January 2000 was a Saturday. A year is a **leap year** (it has a 29 February) if it is a multiple of ~4~, except for the multiples of ~100~ that are not multiples of ~400~: 2000 is a leap year, 2100 is not.

   **The method.** We want day number ~j~ of a month with shift ~m~, in the year ~2000+n~. Let ~q~ be the quotient when ~n~ is divided by ~4~. We work out ~C=j+m+n+q~, and subtract ~1~ if the year is a leap year and the month is January or February. The code of the day is the remainder when ~C~ is divided by ~7~. *Example.* For 1 January 2000: ~C=1+0+0+0-1=0~, a Saturday.

   a. How many 29 Februaries are there between 1 January 2000 and 1 January 2011? And up to 1 January 2012? In the general case, show that between 1 January 2000 and 1 January of the year ~2000+n~, there are ~q~ of them if the year ~2000+n~ is a leap year, and ~q+1~ otherwise.
   b. Deduce that the code of 1 January of the year ~2000+n~ is congruent to ~n+q~ if the year is a leap year, and to ~n+q+1~ otherwise.
   c. Justify the method. Consider three cases: not a leap year; a leap year, in January or February; a leap year, from March onwards.
4. A few dates.
   a. What day of the week was 14 July 2011? 29 February 2012? 25 December 2026?
   b. Find the day of the week of your own date of birth.
5. The years 1901 to 1999.
   a. Explain why there are $36\,525$ days between a date in one of these years and the same date a hundred years later.
   b. Deduce the rule: we apply the method with the last two digits of the year, then add ~1~.
   c. What day of the week was 12 July 1998?
6. Friday the 13th. We choose a year from 1901 to 2099.
   a. The year is not a leap year. Show that the code of the 13th of a month is congruent to ~K+m~, where ~K~ is the same number for every month. Deduce that there is at least one Friday the 13th in the year.
   b. The year is a leap year. Show that the conclusion is the same.
   c. What is the maximum number of Fridays the 13th in a year? How many are there in 2026, and in which months?
   d. In ~400~ consecutive years, there are exactly ~97~ leap years. Show that the calendar repeats every ~400~ years.
