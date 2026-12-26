The idea is to replace the probability with the odds: each word we read then becomes a simple multiplication.

1.
   a. Among the ~400~ spam messages, $400\times0.5=200$ contain "free". Among the ~600~ useful messages, $600\times0.05=30$ contain it.

      | | $G$ | $\overline{G}$ | total |
      | --- | --- | --- | --- |
      | $S$ | $200$ | $200$ | $400$ |
      | $\overline{S}$ | $30$ | $570$ | $600$ |
      | total | $230$ | $770$ | $1000$ |

   b. We choose a message at random: the ~1000~ messages are equally likely. Among the ~230~ that contain "free", ~200~ are spam. **The probability is $P_G(S)=\dfrac{200}{230}=\dfrac{20}{23}\approx0.870$.**

   c. Before: $\dfrac{400}{600}=\dfrac{2}{3}$. After: $\dfrac{200}{30}=\dfrac{20}{3}$. **The odds go from $\dfrac{2}{3}$ to $\dfrac{20}{3}$: they have been multiplied by ~10~.** The rule gives the factor $\dfrac{P_S(G)}{P_{\overline{S}}(G)}=\dfrac{0.5}{0.05}=10$: it is indeed the same.

2.
   a. $P(S\cap G)=P(S)\times P_S(G)$ and $P(\overline{S}\cap G)=P(\overline{S})\times P_{\overline{S}}(G)$.

   b. By definition, $P_G(S)=\dfrac{P(S\cap G)}{P(G)}$ and $P_G(\overline{S})=\dfrac{P(\overline{S}\cap G)}{P(G)}$. **In the quotient, the two denominators ~P(G)~ cancel out.**

   c. We substitute using question a):

      $$\begin{align*} \dfrac{P_G(S)}{P_G(\overline{S})} &= \dfrac{P(S)\times P_S(G)}{P(\overline{S})\times P_{\overline{S}}(G)} \\ &= \dfrac{P(S)}{P(\overline{S})}\times\dfrac{P_S(G)}{P_{\overline{S}}(G)} \end{align*}$$

      **The new odds are the old odds multiplied by the factor.**

   d. We multiply $c=\dfrac{p}{1-p}$ by ~1-p~: ~c(1-p)=p~, so ~c-cp=p~. We add ~cp~ to both sides: $c=p+cp=p(1+c)$. Odds are positive or zero, so ~1+c~ is not zero. We divide: **$p=\dfrac{c}{1+c}$.**

3.
   a. The factor of "urgent" is $\dfrac{0.3}{0.06}=5$. The odds become $\dfrac{20}{3}\times5=\dfrac{100}{3}$. We deduce the probability:

      $$\begin{align*} p &= \dfrac{100}{3}\div\dfrac{103}{3} \\ &= \dfrac{100}{103} \\ &\approx 0.971 \end{align*}$$

      **The message is spam with probability $\dfrac{100}{103}$.**

   b. By the filter's assumption, among the ~200~ spam messages with "free", we expect $200\times0.3=60$ with "urgent". Among the ~30~ useful messages with "free", we expect $30\times0.06=1.8$ on average. **We find again $\dfrac{60}{60+1.8}=\dfrac{600}{618}=\dfrac{100}{103}$.**

   c. The factor of "meeting" is $\dfrac{0.02}{0.2}=\dfrac{1}{10}$. The odds become $\dfrac{100}{3}\times\dfrac{1}{10}=\dfrac{10}{3}$. **The probability goes back down to $\dfrac{10}{3}\div\dfrac{13}{3}=\dfrac{10}{13}\approx0.769$.** A word that is common in useful messages lowers the odds.

   d. We multiply $\dfrac{2}{3}$ by the three factors ~10~, ~5~ and $\dfrac{1}{10}$. A product does not depend on the order of its factors. **The order of the words changes nothing.**

4.
   a. We have $p=\dfrac{c}{1+c}$, and ~1+c~ is strictly positive: we can multiply by ~1+c~ without changing the direction of the inequality. Each line is equivalent to the next one.

      $$\begin{align*} \dfrac{c}{1+c} &\geqslant 0.99 \\ c &\geqslant 0.99+0.99c \\ 0.01c &\geqslant 0.99 \\ c &\geqslant 99 \end{align*}$$

      **So saying that $p\geqslant0.99$ is the same as saying that $c\geqslant99$.**

   b. The odds are $\dfrac{100}{3}\approx33.3$. This is less than ~99~: **this message does not go to the bin.**

   c. The factor of "click" is $\dfrac{0.2}{0.05}=4$. The odds are $\dfrac{100}{3}\times4=\dfrac{400}{3}\approx133.3$. This is more than ~99~: **this message goes to the bin.** The probability is $\dfrac{400}{403}\approx0.993$.

5.
   a. We multiply the odds by the factor, then we use $p=\dfrac{c}{1+c}$.

      ```python
      def new_odds(odds, s, u):
          return odds * s / u

      def proba(odds):
          return odds / (1 + odds)

      c = 400 / 600
      c = new_odds(c, 0.5, 0.05)
      c = new_odds(c, 0.3, 0.06)
      print(c, proba(c))
      ```

   b. **It is the message that contains "free" and "urgent".** The program displays about ~33.33~ and ~0.971~, as in question 3) a).

   c. We add the line `c = new_odds(c, 0.2, 0.05)`. The program then displays about ~133.33~ and ~0.993~.

6.
   a. The filter multiplies by ~10~ twice: it finds $\dfrac{2}{3}\times10\times10=\dfrac{200}{3}$, which gives a probability of $\dfrac{200}{203}\approx0.985$. But once we have read "free", we already know that "gift" is there: this word tells us nothing. The true odds are $\dfrac{20}{3}$, which gives a probability of $\dfrac{20}{23}\approx0.870$. **The filter counts the same information twice.** The naive assumption is false here: the presence of "free" changes the frequency of "gift".

   b. The frequency is ~0~ among spam messages and $\dfrac{30}{600}=0.05$ among useful ones: the factor is $\dfrac{0}{0.05}=0$. **The odds become ~0~, and they stay at zero whatever the other words.** Writing "invoice" in a spam message would be enough to fool the filter.

   c. With the four extra messages, there are ~402~ spam messages, ~1~ of them with "invoice", and ~602~ useful messages, ~31~ of them with "invoice". The factor becomes:

      $$\begin{align*} \dfrac{1}{402}\div\dfrac{31}{602} &= \dfrac{602}{402\times31} \\ &= \dfrac{301}{6231} \\ &\approx 0.0483 \end{align*}$$

      The odds are $\dfrac{400}{3}\times\dfrac{301}{6231}\approx6.44$. **The probability that the message is spam is about $\dfrac{6.44}{7.44}\approx0.87$.** The word "invoice" lowers the odds, but it no longer decides on its own.
