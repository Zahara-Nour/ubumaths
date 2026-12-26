When we imagine that all the sets are played, the number of sets won by A follows a binomial distribution; we then only have to study a polynomial.

1. Out of ~3~ sets, only one player can win at least ~2~; out of ~5~ sets, only one can win at least ~3~. As soon as the winner has her sets, the added sets do not allow the other player to have as many. **So the winner does not change.**

   We repeat the same trial, "play a set", ~3~ times (or ~5~ times) independently. It has two outcomes: A wins the set (success, with probability ~p~) or not. So the number ~X~ of sets won by A out of ~3~ follows the distribution $\mathcal{B}(3\,;p)$, and the number ~Y~ of sets won by A out of ~5~ follows the distribution $\mathcal{B}(5\,;p)$.

   $$\begin{align*} f(p) &= P(X\geqslant 2) \\ &= 3p^2(1-p)+p^3 \\ &= 3p^2-2p^3 \end{align*}$$

   $$\begin{align*} g(p) &= P(Y\geqslant 3) \\ &= 10p^3(1-p)^2+5p^4(1-p)+p^5 \\ &= 10p^3-15p^4+6p^5 \end{align*}$$

2. We first take out the factor ~3p^2~:

   $$\begin{align*} g(p)-f(p) &= 6p^5-15p^4+12p^3-3p^2 \\ &= 3p^2(2p^3-5p^2+4p-1) \end{align*}$$

   The number ~1~ is a root of ~2p^3-5p^2+4p-1~, because ~2-5+4-1=0~. We factorise by ~p-1~, then we factorise the quadratic obtained, of which ~1~ is again a root:

   $$\begin{align*} 2p^3-5p^2+4p-1 &= (p-1)(2p^2-3p+1) \\ &= (p-1)(p-1)(2p-1) \end{align*}$$

   **So $g(p)-f(p)=3p^2(1-p)^2(2p-1)$.** Since ~0<p<1~, this difference has the sign of ~2p-1~. If $p>\dfrac{1}{2}$, the long format favours A; if $p<\dfrac{1}{2}$, it favours B; if $p=\dfrac{1}{2}$, the two formats are equivalent.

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

3. We study the function ~h~ defined by ~h(p)=g(p)-f(p)~ on $\left[\dfrac{1}{2}\,;1\right]$. We differentiate its expanded form:

   $$\begin{align*} h'(p) &= 30p^4-60p^3+36p^2-6p \\ &= 6p(5p^3-10p^2+6p-1) \end{align*}$$

   The number ~1~ is a root of ~5p^3-10p^2+6p-1~, because ~5-10+6-1=0~. We factorise:

   $$\begin{align*} h'(p) &= 6p(p-1)(5p^2-5p+1) \\ &= 6p(1-p)(-5p^2+5p-1) \end{align*}$$

   On $\left[\dfrac{1}{2}\,;1\right[$, $6p(1-p)$ is strictly positive: ~h'(p)~ has the sign of ~-5p^2+5p-1~. This quadratic has discriminant ~5~ and roots $\dfrac{5-\sqrt{5}}{10}\approx 0.276$ and $\dfrac{5+\sqrt{5}}{10}\approx 0.724$. It is strictly positive between its roots and strictly negative outside them. Let $p_0=\dfrac{5+\sqrt{5}}{10}$. The function ~h~ is strictly increasing on $\left[\dfrac{1}{2}\,;p_0\right]$, then strictly decreasing on $[p_0\,;1]$.

   **The advantage is greatest for $p_0=\dfrac{5+\sqrt{5}}{10}\approx 0.724$.**

   Since $p_0$ is a root of the quadratic, $5p_0(1-p_0)=1$, so $p_0(1-p_0)=\dfrac{1}{5}$. Moreover, $2p_0-1=\dfrac{\sqrt{5}}{5}$. We deduce:

   $$\begin{align*} h(p_0) &= 3\times\left(\dfrac{1}{5}\right)^2\times\dfrac{\sqrt{5}}{5} \\ &= \dfrac{3\sqrt{5}}{125} \\ &\approx 0.0537 \end{align*}$$

   **The probability that A wins then increases by about ~0.0537~**: at best, the long format adds less than ~5.4~ percentage points to the better player's chances.
