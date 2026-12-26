The idea: the keystrokes are independent, so we multiply the probabilities. A particular word is very rare. But if we try again many times, a rare event often ends up happening.

1.
   a. At each keystroke, A and B have probability $\dfrac{1}{2}$. The keystrokes are independent: these probabilities are the same at each level.

      ```probtree
      A:1/2
        A:1/2
          A:1/2
          B:1/2
        B:1/2
          A:1/2
          B:1/2
      B:1/2
        A:1/2
          A:1/2
          B:1/2
        B:1/2
          A:1/2
          B:1/2
      ```

   b. We multiply along the path which gives ABA:

      $$\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{8}$$

      The path which gives AAA has the same probability. **The words ABA and AAA both have probability $\dfrac{1}{8}$.** AAA looks less “random”, but it is no rarer.

   c. The complement of “at least one A” is “no A”, that is, BBB, with probability $\dfrac{1}{8}$. **The probability of getting at least one A is $1-\dfrac{1}{8}=\dfrac{7}{8}$.**

2.
   a. Each letter has probability $\dfrac{1}{26}$, and the keystrokes are independent. **The probability of getting LE is $\dfrac{1}{26}\times\dfrac{1}{26}=\dfrac{1}{676}$.**
   b. We multiply four times:

      $$\left(\dfrac{1}{26}\right)^4=\dfrac{1}{456\,976}\approx2.2\times10^{-6}$$

      **The probability of getting MATH is $\dfrac{1}{456\,976}$**: about two chances in a million.

   c. **No.** Each letter of XQZK also has probability $\dfrac{1}{26}$: this word has exactly the same probability as MATH. **We notice MATH because this word means something to us.** To the monkey, all four-letter words are the same.

3.
   a. In each attempt, the monkey does not write MATH with probability ~1-p~. To never write it, it must fail in all ~n~ attempts. The attempts are independent: we multiply ~n~ factors equal to ~1-p~. **We get $(1-p)^n$.**
   b. With a calculator, for $n=1\,000\,000$:

      $$\left(1-\dfrac{1}{456\,976}\right)^{1\,000\,000}\approx0.112$$

      “Writing MATH at least once” is the complementary event, and ~1-0.112=0.888~. **In a million attempts, the monkey writes MATH at least once with probability about ~0.888~**, which is nearly ~89~ times out of ~100~.

   c. One day has ~24*3600=86400~ seconds. We divide:

      $$\dfrac{1\,000\,000}{86\,400}\approx11.6$$

      **It takes a little less than ~12~ days.**

4.
   a. For each number of attempts ~n~, we work out $1-(1-p)^n$:

      | Number of attempts | Probability of writing MATH at least once |
      | --- | --- |
      | $100\,000$ | $0.19654$ |
      | $1\,000\,000$ | $0.88789$ |
      | $3\,000\,000$ | $0.99859$ |
      | $5\,000\,000$ | $0.99998$ |

   b. We find about ~0.4999997~ for $316\,751$ attempts, and about ~0.5000008~ for $316\,752$ attempts. The probability increases with the number of attempts. **So it takes $316\,752$ attempts for the monkey to have more than a one in two chance of having written MATH.**
   c. We go from one term to the next by always multiplying by ~1-p~. **The sequence is geometric, with common ratio ~1-p~.** This common ratio is between ~0~ and ~1~: the sequence is decreasing and **gets closer and closer to ~0~**.

      So the probability of writing MATH at least once gets closer and closer to ~1~. But $(1-p)^n$ is never equal to ~0~. **If it keeps trying, the monkey is almost sure to succeed, but this is never a certainty.**

5.
   a. We multiply ~36~ factors equal to $\dfrac{1}{26}$. **The probability is $\dfrac{1}{26^{36}}$, with $26^{36}\approx8.7\times10^{50}$.**
   b. A billion is $10^9$. We multiply the number of monkeys, the number of attempts per second and the number of seconds:

      $$10^9\times10^9\times4.4\times10^{17}=4.4\times10^{35}$$

      **They have made about $4.4\times10^{35}$ attempts.**

   c. We multiply this number of attempts by the probability of succeeding in one attempt:

      $$\dfrac{4.4\times10^{35}}{8.7\times10^{50}}\approx5.1\times10^{-16}$$

      **The probability that one of the monkeys has written the sentence, even once, is no more than about $5.1\times10^{-16}$**: less than one chance in a million billion. Writing the sentence is possible in theory, but in practice it never happens. A whole book is even more unlikely by far.

      Note: a calculator cannot work out $1-\dfrac{1}{26^{36}}$. It displays ~1~, because the difference is too small for it. This is why we use the property we accepted.
