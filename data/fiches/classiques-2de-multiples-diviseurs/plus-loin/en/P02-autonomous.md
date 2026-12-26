We can find the day of the week of a date in our head, without a calendar. The idea: the days of the week come back every ~7~ days, so only the remainders after division by ~7~ matter.

**A new tool: congruence.** Two integers ~a~ and ~b~ are **congruent modulo ~7~** when ~a-b~ is a multiple of ~7~. We write $a\equiv b\ [7]$. *Examples.* $33\equiv5\ [7]$, because $33-5=28=4\times7$. Similarly $6\equiv-1\ [7]$, because ~6-(-1)=7~. Every natural number is congruent to its remainder when divided by ~7~: if ~a=7q+r~, then ~a-r=7q~. Finally, if $a\equiv b\ [7]$ and $b\equiv c\ [7]$, then $a\equiv c\ [7]$, because ~a-c=(a-b)+(b-c)~ is the sum of two multiples of ~7~.

**The calendar.** A year is a **leap year** (it has a 29 February) if it is a multiple of ~4~, except for the multiples of ~100~ that are not multiples of ~400~: 2000 is a leap year, 2100 is not. 1 January 2000 was a Saturday. We give each day a code:

| Code | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- |
| Day | Saturday | Sunday | Monday | Tuesday |

| Code | $4$ | $5$ | $6$ |
| --- | --- | --- | --- |
| Day | Wednesday | Thursday | Friday |

The **shift** ~m~ of a month is the remainder, after division by ~7~, of the number of days between 1 January and the 1st of that month, in a year that is not a leap year. *Example.* January has ~31~ days and $31\equiv3\ [7]$, so the shift of February is ~3~.

1. Suppose that $a\equiv b\ [7]$ and $c\equiv d\ [7]$. Prove that $a+c\equiv b+d\ [7]$. Then work out the shifts of the twelve months. Remember that April, June, September and November have ~30~ days.
2. **The method, from 2000 to 2099.** We want day number ~j~ of a month with shift ~m~, in the year ~2000+n~. Let ~q~ be the quotient when ~n~ is divided by ~4~. We work out ~C=j+m+n+q~, and subtract ~1~ if the year is a leap year and the month is January or February. The code of the day is the remainder when ~C~ is divided by ~7~. *Example.* For 1 January 2000: ~C=1+0+0+0-1=0~, a Saturday.

   Justify this method. You may start by counting the 29 Februaries between 1 January 2000 and 1 January of the year ~2000+n~.
3. What day of the week is 25 December 2026? Also find the day of the week of your own date of birth (or of another date since 2000).
4. Prove that every year, from 2000 to 2099, has at least one Friday the 13th. What is the maximum number it can have?
