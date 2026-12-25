The idea is to replace the probability with the odds: each word we read then becomes a simple multiplication.

1.
   a. We write in two ways the probability that the message is spam and contains "free":

      $$\begin{align*} P(S\cap G) &= P(G)\times P_G(S) \\ P(S\cap G) &= P(S)\times P_S(G) \end{align*}$$

      So $P_G(S)=\dfrac{P(S)\times P_S(G)}{P(G)}$. In the same way, $P_G(\overline{S})=\dfrac{P(\overline{S})\times P_{\overline{S}}(G)}{P(G)}$. In the quotient, the two denominators ~P(G)~ cancel out:

      $$\begin{align*} \dfrac{P_G(S)}{P_G(\overline{S})} &= \dfrac{P(S)\times P_S(G)}{P(\overline{S})\times P_{\overline{S}}(G)} \\ &= \dfrac{P(S)}{P(\overline{S})}\times\dfrac{P_S(G)}{P_{\overline{S}}(G)} \end{align*}$$

      **The new odds are the old odds multiplied by the factor.**

   b. We multiply $c=\dfrac{p}{1-p}$ by ~1-p~: ~c-cp=p~. So $c=p+cp=p(1+c)$. Odds are positive or zero, so ~1+c~ is not zero. We divide: **$p=\dfrac{c}{1+c}$.**

2.
   a. *With the rule.* The starting odds are $\dfrac{400}{600}=\dfrac{2}{3}$. The factor of "free" is $\dfrac{0.5}{0.05}=10$. The odds become $\dfrac{2}{3}\times10=\dfrac{20}{3}$, and the probability is $\dfrac{20}{3}\div\dfrac{23}{3}=\dfrac{20}{23}$.

      *With the numbers of messages.* "Free" is in $400\times0.5=200$ spam messages and in $600\times0.05=30$ useful ones. The messages are equally likely, so $P_G(S)=\dfrac{200}{230}=\dfrac{20}{23}$.

      **The probability is $\dfrac{20}{23}\approx0.870$.**

   b. *With the rule.* The factor of "urgent" is $\dfrac{0.3}{0.06}=5$. The odds become $\dfrac{20}{3}\times5=\dfrac{100}{3}$, and the probability is $\dfrac{100}{3}\div\dfrac{103}{3}=\dfrac{100}{103}$.

      *With the numbers of messages.* By the filter's assumption, we expect $200\times0.3=60$ spam messages and $30\times0.06=1.8$ useful messages with both words, on average. We find again $\dfrac{60}{60+1.8}=\dfrac{600}{618}=\dfrac{100}{103}$.

      **The probability is $\dfrac{100}{103}\approx0.971$.**

   c. The factor of "meeting" is $\dfrac{0.02}{0.2}=\dfrac{1}{10}$. The odds become $\dfrac{100}{3}\times\dfrac{1}{10}=\dfrac{10}{3}$. **The probability goes back down to $\dfrac{10}{3}\div\dfrac{13}{3}=\dfrac{10}{13}\approx0.769$.** We multiplied $\dfrac{2}{3}$ by ~10~, by ~5~ and by $\dfrac{1}{10}$. A product does not depend on the order of its factors: **the order of the words changes nothing.**

3.
   a. We have $p=\dfrac{c}{1+c}$, and ~1+c~ is strictly positive: we can multiply by ~1+c~ without changing the direction of the inequality. Each line is equivalent to the next one.

      $$\begin{align*} \dfrac{c}{1+c} &\geqslant 0.99 \\ c &\geqslant 0.99+0.99c \\ 0.01c &\geqslant 0.99 \\ c &\geqslant 99 \end{align*}$$

      **The message goes to the bin when its odds are greater than or equal to ~99~.**

      With "free" and "urgent", the odds are $\dfrac{100}{3}\approx33.3$: **the message does not go to the bin.** The factor of "click" is $\dfrac{0.2}{0.05}=4$. With the three words, the odds are $\dfrac{100}{3}\times4=\dfrac{400}{3}\approx133.3$: **the message goes to the bin.** Its probability is $\dfrac{400}{403}\approx0.993$.

   b. We multiply the odds by the factor, then we use $p=\dfrac{c}{1+c}$.

      ```python
      def new_odds(odds, s, u):
          return odds * s / u

      def proba(odds):
          return odds / (1 + odds)

      c = 400 / 600
      c = new_odds(c, 0.5, 0.05)
      c = new_odds(c, 0.3, 0.06)
      print(c, proba(c))
      c = new_odds(c, 0.2, 0.05)
      print(c, proba(c))
      ```

      **The program displays about ~33.33~ and ~0.971~, then ~133.33~ and ~0.993~**: these are the results of question a).

4.
   a. The filter multiplies by ~10~ twice. It finds the odds $\dfrac{2}{3}\times10\times10=\dfrac{200}{3}$, so the probability $\dfrac{200}{203}\approx0.985$. But once we have read "free", we already know that "gift" is there: this word tells us nothing. The true probability is $\dfrac{20}{23}\approx0.870$. **The filter counts the same information twice, and it exaggerates.** The naive assumption is false here: the presence of "free" changes the frequency of "gift".

   b. The frequency of "invoice" is ~0~ among spam messages and $\dfrac{30}{600}=0.05$ among useful ones: the factor is $\dfrac{0}{0.05}=0$. **The odds and the probability become ~0~, and they stay there whatever the other words.** Writing "invoice" in a spam message would be enough to fool the filter.

   c. With the four extra messages, there are ~402~ spam messages, ~1~ of them with "invoice", and ~602~ useful messages, ~31~ of them with "invoice". The factor becomes:

      $$\begin{align*} \dfrac{1}{402}\div\dfrac{31}{602} &= \dfrac{602}{402\times31} \\ &= \dfrac{301}{6231} \\ &\approx 0.0483 \end{align*}$$

      By question 3) a), the odds with the three other words are $\dfrac{400}{3}$. They become $\dfrac{400}{3}\times\dfrac{301}{6231}\approx6.44$. **The probability that the message is spam is about $\dfrac{6.44}{7.44}\approx0.87$.** The word "invoice" lowers the odds, but it no longer decides on its own.
