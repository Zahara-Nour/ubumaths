Playing unnecessary sets does not change the winner, and the number of sets won by A then follows a binomial distribution.

1.
   a. Out of ~3~ sets, only one of the two players can win at least ~2~. If the match is over after ~2~ sets, the winner already has her ~2~ sets: the third set, which is imaginary, cannot give ~2~ sets to the other player. **So A wins the match exactly when she wins at least ~2~ of the ~3~ sets, that is, when $X\geqslant 2$.**
   b. We repeat the same trial, "play a set", ~3~ times independently. Each trial has two outcomes: A wins the set (success, with probability ~p~) or not. ~X~ counts the successes, so **~X~ follows the distribution $\mathcal{B}(3\,;p)$**.
   c. We apply the formula of the binomial distribution:

      $$\begin{align*} f(p) &= P(X=2)+P(X=3) \\ &= 3p^2(1-p)+p^3 \\ &= 3p^2-2p^3 \end{align*}$$

2.
   a. The argument is the same. Out of ~5~ sets, only one player can win at least ~3~: A wins the match exactly when $Y\geqslant 3$. We repeat the same trial ~5~ times independently, so ~Y~ follows the distribution $\mathcal{B}(5\,;p)$. The coefficients we need are $\binom{5}{3}=10$, $\binom{5}{4}=5$ and $\binom{5}{5}=1$:

      $$\begin{align*} g(p) &= 10p^3(1-p)^2+5p^4(1-p)+p^5 \\ &= 10p^3-20p^4+10p^5 \\ &+5p^4-5p^5+p^5 \\ &= 10p^3-15p^4+6p^5 \end{align*}$$

   b. We replace ~p~ with its value:

      | $p$ | $f(p)$ | $g(p)$ |
      | --- | --- | --- |
      | $0.5$ | $0.5$ | $0.5$ |
      | $0.6$ | $0.648$ | $0.68256$ |

      **Between two players of equal strength, the format changes nothing.** If A wins ~60~% of the sets, she wins more than ~60~% of the matches, and **the long format favours her a little more**.

3.
   a. We expand the given expression. First, $(1-p)^2(2p-1)=(1-2p+p^2)(2p-1)$, so:

      $$(1-p)^2(2p-1)=2p^3-5p^2+4p-1$$

      We multiply by ~3p^2~:

      $$6p^5-15p^4+12p^3-3p^2$$

      On the other hand:

      $$\begin{align*} g(p)-f(p) &= 10p^3-15p^4+6p^5-3p^2+2p^3 \\ &= 6p^5-15p^4+12p^3-3p^2 \end{align*}$$

      **The two expressions are equal**, so $h(p)=3p^2(1-p)^2(2p-1)$.
   b. Since ~0<p<1~, $3p^2(1-p)^2$ is strictly positive: ~h(p)~ has the sign of ~2p-1~.

      If $p>\dfrac{1}{2}$, then ~g(p)>f(p)~: the long format favours A. If $p<\dfrac{1}{2}$, then ~g(p)<f(p)~: it favours B. If $p=\dfrac{1}{2}$, the two formats are equivalent.

      **The long format always favours the better player.** On the graph, ~p~ is on the horizontal axis.

      ```courbe
      x: 0 ; 1
      y: 0 ; 1
      grille: 0.1 ; 0.1
      axes: x = p ; y = probability
      f(x) = 3*x^2-2*x^3   bleu   nom=f
      g(x) = 10*x^3-15*x^4+6*x^5   rouge   nom=g
      taille: grande
      description: The curves of f, in blue, and g, in red, rise from 0 to 1 and cross at the point with coordinates 0.5 and 0.5. Before this point, the red curve is below the blue curve; after it, the red curve is above.
      ```

4.
   a. We differentiate the expanded form $h(p)=6p^5-15p^4+12p^3-3p^2$:

      $$\begin{align*} h'(p) &= 30p^4-60p^3+36p^2-6p \\ &= 6p(5p^3-10p^2+6p-1) \end{align*}$$

      We also expand:

      $$\begin{align*} &(1-p)(-5p^2+5p-1) \\ &= -5p^2+5p-1+5p^3-5p^2+p \\ &= 5p^3-10p^2+6p-1 \end{align*}$$

      **So $h'(p)=6p(1-p)(-5p^2+5p-1)$.**
   b. On $\left[\dfrac{1}{2}\,;1\right[$, $6p(1-p)$ is strictly positive: ~h'(p)~ has the sign of ~-5p^2+5p-1~. The discriminant of this quadratic is $5^2-4\times(-5)\times(-1)=5$. Its roots are:

      $$\dfrac{5-\sqrt{5}}{10}\approx 0.276 \text{ and } \dfrac{5+\sqrt{5}}{10}\approx 0.724$$

      The quadratic is strictly positive between its roots and strictly negative outside them. Only the second root is in $\left[\dfrac{1}{2}\,;1\right]$. So ~h~ is strictly increasing on $\left[\dfrac{1}{2}\,;p_0\right]$, then strictly decreasing on $[p_0\,;1]$.

      **The maximum is reached only at $p_0=\dfrac{5+\sqrt{5}}{10}\approx 0.724$.**
   c. Since $p_0$ is a root of the quadratic, $-5p_0^2+5p_0-1=0$. So $5p_0(1-p_0)=1$, that is, **$p_0(1-p_0)=\dfrac{1}{5}$**.

      Moreover, $2p_0-1=\dfrac{5+\sqrt{5}}{5}-1=\dfrac{\sqrt{5}}{5}$. We deduce:

      $$\begin{align*} h(p_0) &= 3\times\left(\dfrac{1}{5}\right)^2\times\dfrac{\sqrt{5}}{5} \\ &= \dfrac{3\sqrt{5}}{125} \\ &\approx 0.0537 \end{align*}$$

      **At best, the long format adds less than ~5.4~ percentage points to the better player's chances.** This happens when she wins about ~72~% of the sets.

5.
   a. The match lasts ~2~ sets if the same player wins the first two. The sets are independent:

      $$P(S=2)=p^2+q^2=0.36+0.16=0.52$$

      Otherwise, it lasts ~3~ sets: $P(S=3)=1-0.52=0.48$.

      $$E(S)=2\times0.52+3\times0.48=2.48$$

      **In the short format, a match lasts ~2.48~ sets on average.**
   b. The match lasts ~3~ sets if the same player wins the first three:

      $$P(T=3)=p^3+q^3=0.216+0.064=0.28$$

      The match lasts ~4~ sets if the winner wins exactly two of the first three sets, then the fourth. By question 1) b), the number of sets won by A out of the first three follows the distribution $\mathcal{B}(3\,;p)$. A wins exactly two of them with probability ~3p^2q~; in the same way, B wins exactly two of them with probability ~3q^2p~. The fourth set is independent of the first three:

      $$\begin{align*} P(T=4) &= 3p^2q\times p+3q^2p\times q \\ &= 3pq(p^2+q^2) \\ &= 3\times0.24\times0.52 \\ &= 0.3744 \end{align*}$$

   c. The match lasts ~3~, ~4~ or ~5~ sets, so:

      $$P(T=5)=1-0.28-0.3744=0.3456$$

      $$\begin{align*} E(T) &= 3\times0.28+4\times0.3744 \\ &+5\times0.3456 \\ &= 4.0656 \end{align*}$$

      **In the long format, a match lasts about ~4.07~ sets on average**, that is, about ~1.59~ more sets. For this price, A's chances only go from ~0.648~ to about ~0.683~.

6. The argument is the same again: we imagine that all ~2m-1~ sets are played. The number of sets won by A follows the distribution $\mathcal{B}(2m-1\,;p)$, and A wins the match exactly when she wins at least ~m~ sets. We try ~m=1~, ~m=2~, and so on, until we reach ~0.95~.

   ```python
   from math import comb

   def wins(m, p):
       n = 2 * m - 1
       q = 1 - p
       s = 0
       for k in range(m, n + 1):
           s = s + comb(n, k) * p**k * q**(n-k)
       return s

   def smallest(p):
       m = 1
       while wins(m, p) < 0.95:
           m = m + 1
       return m

   print(smallest(0.6), smallest(0.55))
   ```

   The program displays `34 135`.

   For ~p=0.6~, **~34~ sets are needed to win**, so up to ~67~ sets are played: A then wins with a probability of about ~0.9515~, compared with about ~0.9490~ when ~33~ sets are needed. For ~p=0.55~, **~135~ sets are needed**, so up to ~269~ sets, for a probability of about ~0.9501~. No tournament can make a slightly better player almost certain to win!
