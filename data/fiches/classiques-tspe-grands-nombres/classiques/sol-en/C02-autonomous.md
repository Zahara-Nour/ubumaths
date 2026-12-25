We count the outcomes in a two-way table, then we find the result again by multiplying polynomials.

1. The two dice are fair and independent: the ~36~ cells of the table are equally likely. The faces of the red die are in columns, those of the blue die in rows:

   | blue / red | $1$ | $2$ | $2$ | $3$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- | --- |
   | $1$ | $2$ | $3$ | $3$ | $4$ | $4$ | $5$ |
   | $3$ | $4$ | $5$ | $5$ | $6$ | $6$ | $7$ |
   | $4$ | $5$ | $6$ | $6$ | $7$ | $7$ | $8$ |
   | $5$ | $6$ | $7$ | $7$ | $8$ | $8$ | $9$ |
   | $6$ | $7$ | $8$ | $8$ | $9$ | $9$ | $10$ |
   | $8$ | $9$ | $10$ | $10$ | $11$ | $11$ | $12$ |

   We count the cells that give each sum:

   | sum | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
   | --- | --- | --- | --- | --- | --- | --- |
   | cells | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |

   | sum | $8$ | $9$ | $10$ | $11$ | $12$ |
   | --- | --- | --- | --- | --- | --- |
   | cells | $5$ | $4$ | $3$ | $2$ | $1$ |

   With two ordinary dice, we also count ~36~ equally likely cells, and exactly the same numbers of cells for each sum. **So the two sums have the same distribution.**

2. **If the player only announces the sum, we cannot guess**, even after a million rolls: the two sums have the same distribution, so the observed frequencies get closer to the same probabilities.

   If the player also announces the doubles, we compare their probabilities. With two ordinary dice, it is $\dfrac{6}{36}=\dfrac{1}{6}$. With the Sicherman dice, double ~1~ can be obtained in one way, double ~3~ in two ways and double ~4~ in one way; the other numbers are not on both dice:

   $$\dfrac{1+2+1}{36}=\dfrac{4}{36}=\dfrac{1}{9}$$

   By the law of large numbers, the frequency of doubles is very rarely far from their probability when the number of rolls is large. **It will be close to $\dfrac{1}{6}\approx 0.167$ or to $\dfrac{1}{9}\approx 0.111$: we will know almost surely which pair is being used.**

3.
   a. When we expand, we multiply each term $x^i$ of a red face by each term $x^j$ of a blue face. We get $x^{i+j}$: the exponent is the sum of the two numbers. So each pair of faces whose sum is ~s~ contributes $x^s$ once, and the other pairs contribute none. **The coefficient of $x^s$ is the number of these pairs of faces.**
   b. The blue die is encoded as $b(x)=x+x^3+x^4+x^5+x^6+x^8$. We expand:

      $$\begin{align*} r(x)\times q(x) &= (x+2x^2+2x^3+x^4) \\ &-(x^2+2x^3+2x^4+x^5) \\ &+(x^3+2x^4+2x^5+x^6) \\ &= x+x^2+x^3+x^4+x^5+x^6 \\ &= d(x) \end{align*}$$

      $$\begin{align*} d(x)\times q(x) &= (x+x^2+x^3+x^4+x^5+x^6) \\ &-(x^2+x^3+x^4+x^5+x^6+x^7) \\ &+(x^3+x^4+x^5+x^6+x^7+x^8) \\ &= x+x^3+x^4+x^5+x^6+x^8 \\ &= b(x) \end{align*}$$

      We deduce:

      $$\begin{align*} r(x)\times b(x) &= r(x)\times d(x)\times q(x) \\ &= d(x)\times r(x)\times q(x) \\ &= d(x)\times d(x) \end{align*}$$

      By question 3) a), which also holds for two ordinary dice, the coefficients of $d(x)\times d(x)$ count the ways of getting each sum with two ordinary dice. They are the same as those of $r(x)\times b(x)$. **So each sum can be obtained in the same number of ways, out of ~36~, with both pairs: they have the same distribution.**
