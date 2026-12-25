In 1978, George Sicherman invented two strange dice. They are fair and have six faces:

| die | faces |
| --- | --- |
| red | $1$ ; $2$ ; $2$ ; $3$ ; $3$ ; $4$ |
| blue | $1$ ; $3$ ; $4$ ; $5$ ; $6$ ; $8$ |

We roll these two dice together, independently. An **ordinary** die is fair and has the numbers from ~1~ to ~6~.

1. Show that the sum of the two Sicherman dice has the same distribution as the sum of two ordinary dice.
2. Behind a screen, a player rolls the same pair of dice a very large number of times: either two ordinary dice, or the two Sicherman dice. Can we guess which pair is being used if the player only announces the sum, at each roll? What if the player also says, at each roll, whether the two numbers are equal?
3. We encode a die as a polynomial function: we add up the $x^k$, where ~k~ is the number on each of the six faces. An ordinary die is encoded as $d(x)=x+x^2+x^3+x^4+x^5+x^6$, the red die as $r(x)=x+2x^2+2x^3+x^4$. Let ~b(x)~ be the code of the blue die, and let $q(x)=1-x+x^2$.
   a. Explain why, when we expand $r(x)\times b(x)$, the coefficient of $x^s$ is the number of ways of getting the sum ~s~ with the two Sicherman dice.
   b. Show that $d(x)=r(x)\times q(x)$ and that $b(x)=d(x)\times q(x)$. In this way, find the result of question 1) again, without a table.
