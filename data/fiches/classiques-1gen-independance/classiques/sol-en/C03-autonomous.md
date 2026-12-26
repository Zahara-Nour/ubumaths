The idea: the keystrokes are independent, so we multiply the probabilities. A particular word is very rare. But if we try again many times, a rare event often ends up happening.

1.
   a. Each letter has probability $\dfrac{1}{26}$, and the four keystrokes are independent:

      $$\left(\dfrac{1}{26}\right)^4=\dfrac{1}{456\,976}\approx2.2\times10^{-6}$$

      **The probability of getting MATH is $\dfrac{1}{456\,976}$**: about two chances in a million.

   b. **No.** Each letter of XQZK also has probability $\dfrac{1}{26}$: this word has exactly the same probability as MATH. **We notice MATH because this word means something to us.**

2. Let $p=\dfrac{1}{456\,976}$ be the probability of writing MATH in one attempt.
   a. In each attempt, the monkey does not write MATH with probability ~1-p~. The ~n~ attempts are independent: we multiply ~n~ factors equal to this number. **The probability of never writing MATH in ~n~ attempts is $(1-p)^n$.**
   b. With a calculator, for $n=1\,000\,000$:

      $$\left(1-\dfrac{1}{456\,976}\right)^{1\,000\,000}\approx0.112$$

      “Writing MATH at least once” is the complementary event, and ~1-0.112=0.888~. **In a million attempts, the monkey writes MATH at least once with probability about ~0.888~.**

   c. One day has ~24*3600=86400~ seconds. We divide:

      $$\dfrac{1\,000\,000}{86\,400}\approx11.6$$

      **It takes a little less than ~12~ days.**

3. The probability of writing MATH at least once in ~n~ attempts is $1-(1-p)^n$. It increases with ~n~: the more attempts, the greater the chances. So we look for two consecutive thousands, one on each side of the probability we want.
   a. With a calculator:

      | Number of attempts | Probability |
      | --- | --- |
      | $300\,000$ | $0.4813$ |
      | $316\,000$ | $0.4992$ |
      | $317\,000$ | $0.5003$ |

      **It takes $317\,000$ attempts, as a whole number of thousands.** If we look for the exact number, we find that $316\,752$ attempts are enough, but $316\,751$ are not.

   b. We carry on:

      | Number of attempts | Probability |
      | --- | --- |
      | $2\,000\,000$ | $0.98743$ |
      | $2\,104\,000$ | $0.98999$ |
      | $2\,105\,000$ | $0.99001$ |

      **It takes $2\,105\,000$ attempts, as a whole number of thousands.** The exact number is $2\,104\,450$ attempts. At one attempt per second, this takes a little more than ~24~ days.

   c. The sequence with general term $(1-p)^n$ is geometric, and its common ratio ~1-p~ is between ~0~ and ~1~. It is decreasing and gets closer and closer to ~0~, but it is never equal to ~0~. **If it keeps trying, the monkey is almost sure to succeed, but this is never a certainty.**

4.
   a. We multiply ~36~ factors equal to $\dfrac{1}{26}$. **The probability is $\dfrac{1}{26^{36}}$, with $26^{36}\approx8.7\times10^{50}$.**
   b. A billion is $10^9$. We multiply the number of monkeys, the number of attempts per second and the number of seconds:

      $$10^9\times10^9\times4.4\times10^{17}=4.4\times10^{35}$$

      **They have made about $4.4\times10^{35}$ attempts.**

   c. We multiply this number of attempts by the probability of succeeding in one attempt:

      $$\dfrac{4.4\times10^{35}}{8.7\times10^{50}}\approx5.1\times10^{-16}$$

      The probability that one of the monkeys has written the sentence, even once, is no more than about $5.1\times10^{-16}$. This is less than one chance in a million billion. **No, the monkeys have no reasonable chance of having written the sentence**: it is possible in theory, but in practice it never happens. A whole book is even more unlikely by far.

      Note: a calculator cannot work out $1-\dfrac{1}{26^{36}}$. It displays ~1~, because the difference is too small for it. This is why we use the property we accepted.
