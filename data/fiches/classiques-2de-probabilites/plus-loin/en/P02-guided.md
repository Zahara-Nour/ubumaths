How does a mailbox guess that a message is spam? It looks at certain words, and each word changes a number: the **odds**. The rule it uses is a form of Bayes' formula, named after Thomas Bayes, who lived in the 18th century.

**A first tool: the odds.** Let ~A~ be an event with probability ~p~, where $p\neq1$. The **odds** of ~A~ are the number:

$$c=\dfrac{P(A)}{P(\overline{A})}=\dfrac{p}{1-p}$$

*Example.* Out of ~100~ days, it rained on ~20~ days and it did not rain on ~80~ days. We choose one of these days at random. The probability that it rained is ~0.2~. The odds of rain are $\dfrac{0.2}{0.8}=\dfrac{1}{4}$: ~1~ day with rain for ~4~ days without rain. We can also work them out from the numbers of days: $\dfrac{20}{80}=\dfrac{1}{4}$.

*The other way round.* If we know the odds ~c~, we can find the probability:

$$p=\dfrac{c}{1+c}$$

Here, $c=\dfrac{1}{4}$ and $1+c=\dfrac{5}{4}$, so $p=\dfrac{1}{4}\div\dfrac{5}{4}=\dfrac{1}{5}=0.2$.

**A second tool: the updating rule.** We learn that an event ~B~ has happened. The new odds of ~A~ are $\dfrac{P_B(A)}{P_B(\overline{A})}$. **To get them, we multiply the old odds by a factor:**

$$\text{factor}=\dfrac{P_A(B)}{P_{\overline{A}}(B)}$$

This rule assumes that $P_{\overline{A}}(B)$ is not zero. It will be proved in question 2).

*Example.* The morning was cloudy on ~90~ % of the days with rain, and on ~30~ % of the days without rain.

| | cloudy morning | other morning | total |
| --- | --- | --- | --- |
| rain | $18$ | $2$ | $20$ |
| no rain | $24$ | $56$ | $80$ |

We learn that the morning was cloudy. From the numbers of days, the new odds of rain are $\dfrac{18}{24}=\dfrac{3}{4}$. With the rule, the factor is $\dfrac{0.9}{0.3}=3$, and $\dfrac{1}{4}\times3=\dfrac{3}{4}$: the result is the same. The probability that it rained is now $\dfrac{3}{4}\div\dfrac{7}{4}=\dfrac{3}{7}\approx0.429$.

*A second piece of information.* It was windy on ~50~ % of the days with rain, and on ~25~ % of the days without rain: the factor is ~2~. We assume that, **among the days with rain**, this frequency is the same whether the morning was cloudy or not, and that the same is true **among the days without rain**. Then we can multiply again: $\dfrac{3}{4}\times2=\dfrac{3}{2}$. The numbers of days confirm it: $18\times0.5=9$ days with rain and $24\times0.25=6$ days without rain, and $\dfrac{9}{6}=\dfrac{3}{2}$.

**The messages.** The data are made up. A mailbox contains ~1000~ messages: ~400~ spam messages and ~600~ useful ones. We choose one at random. We write ~S~ for "the message is spam" and ~G~ for "the message contains the word *free*". Here is the frequency of four words.

| word | among spam messages | among useful messages |
| --- | --- | --- |
| free | $0.5$ | $0.05$ |
| urgent | $0.3$ | $0.06$ |
| click | $0.2$ | $0.05$ |
| meeting | $0.02$ | $0.2$ |

**The filter's assumption.** Among spam messages, the presence of one word does not change the frequency of the other words. The same is true among useful messages. So we can multiply the odds by one factor for each word present. This assumption is called **naive**, because it is not always true. The filter ignores the words that are absent: a message that contains none of the words in the table keeps the starting odds.

1. A first word, using the numbers of messages.
   a. Copy and complete the table.

      | | $G$ | $\overline{G}$ | total |
      | --- | --- | --- | --- |
      | $S$ | $\ldots$ | $\ldots$ | $400$ |
      | $\overline{S}$ | $\ldots$ | $\ldots$ | $600$ |
      | total | $\ldots$ | $\ldots$ | $1000$ |

   b. A message contains "free". Work out the probability that it is spam.
   c. Work out the odds of ~S~ before reading the message, then its odds when we know that ~G~ has happened. What have they been multiplied by? Check that this is the factor given by the rule.
2. Proving the two tools.
   a. Write $P(S\cap G)$ as a product that contains ~P(S)~. Do the same for $P(\overline{S}\cap G)$ with $P(\overline{S})$.
   b. Explain why $\dfrac{P_G(S)}{P_G(\overline{S})}=\dfrac{P(S\cap G)}{P(\overline{S}\cap G)}$.
   c. Deduce the updating rule for ~S~ and ~G~.
   d. Start from $c=\dfrac{p}{1-p}$. Show that ~c=p(1+c)~, then find again $p=\dfrac{c}{1+c}$.
3. Several words.
   a. A message contains "free" and "urgent". Work out the factor of the word "urgent", the new odds, then the probability that the message is spam.
   b. Find this probability again using the numbers expected on average: among the messages that contain "free", how many contain "urgent" too?
   c. The message also contains "meeting". What do the odds and the probability become?
   d. Does the order in which we read the words change the result?
4. The bin. The filter sends a message to the bin if the probability ~p~ that it is spam satisfies $p\geqslant0.99$.
   a. Show that this is the same as saying that the odds satisfy $c\geqslant99$.
   b. A message contains "free" and "urgent". Does it go to the bin?
   c. Another message contains "free", "urgent" and "click". Does it go to the bin?
5. The program. In the function `new_odds`, the number `s` is the frequency of the word among spam messages and `u` is its frequency among useful messages.
   a. Complete the two functions.

      ```python
      def new_odds(odds, s, u):
          return .........

      def proba(odds):
          return .........

      c = 400 / 600
      c = new_odds(c, 0.5, 0.05)
      c = new_odds(c, 0.3, 0.06)
      print(c, proba(c))
      ```

   b. Which message does this program deal with? Roughly which numbers does it display?
   c. Which line should we add before `print` if the message also contains "click"?
6. The limits of the filter.
   a. The word "gift" has the same frequencies as "free", and the two words always appear together. A message contains both words. What odds does the filter work out? What are the true odds? Which assumption is false?
   b. The word "invoice" is in ~30~ of the ~600~ useful messages, and in none of the ~400~ spam messages. What is its factor? What do the odds become for a message that contains it, whatever its other words?
   c. To avoid this, we act as if the mailbox contained four more messages: one spam and one useful message with the word, one spam and one useful message without it. Work out the new factor of "invoice". A message contains "free", "urgent", "click" and "invoice". What is now the probability that it is spam?
