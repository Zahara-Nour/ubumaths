In 1913, the French mathematician Émile Borel imagined monkeys hitting the keys of typewriters at random. Would they end up writing a book? To find out, we choose a simple model. The keyboard has ~26~ keys, one for each letter, with no space bar and no accents. At each keystroke, the monkey types a letter at random: the ~26~ letters are equally likely. The keystrokes are independent.

1. A small keyboard. To begin with, the keyboard has only two keys, A and B. The monkey types three letters.
   a. Draw a tree diagram of the situation.
   b. What is the probability of getting ABA? What about AAA?
   c. Work out the probability of getting at least one A.
2. The ~26~ letters. We now use the full keyboard.
   a. The monkey types two letters. What is the probability of getting LE?
   b. It types four letters. What is the probability of getting MATH? Give an approximate value in standard form.
   c. Is the word XQZK more likely than MATH? Why are we more likely to notice MATH?
3. Starting again. The monkey now makes attempts: in each attempt, it types ~4~ letters. The attempts are independent. Let $p=\dfrac{1}{456\,976}$ be the probability of writing MATH in one attempt. Reminder: as the attempts are independent, we multiply the probabilities along the path, even if it is very long.
   a. Explain why the probability of never writing MATH in ~n~ attempts is $(1-p)^n$.
   b. Work out this probability for $n=1\,000\,000$. Deduce the probability of writing MATH at least once in a million attempts.
   c. The monkey makes one attempt per second, without ever stopping. How many days does it take to make a million attempts?
4. Almost certain.
   a. Copy and complete the table with a calculator, rounding to the nearest $10^{-5}$.

      | Number of attempts | Probability of writing MATH at least once |
      | --- | --- |
      | $100\,000$ | $\ldots$ |
      | $1\,000\,000$ | $\ldots$ |
      | $3\,000\,000$ | $\ldots$ |
      | $5\,000\,000$ | $\ldots$ |

   b. Work out the probability of writing MATH at least once in $316\,751$ attempts, then in $316\,752$ attempts. What do you notice?
   c. What type of sequence has general term $(1-p)^n$? Which number does it get closer and closer to when ~n~ becomes very large? Can we be certain that the monkey will write MATH?
5. What about a whole sentence? We choose a French sentence by La Fontaine, the moral of “The Hare and the Tortoise”: “Rien ne sert de courir ; il faut partir à point”. Without the spaces, the accent and the punctuation, it has ~36~ letters.
   a. What is the probability of typing it without a mistake in one attempt of ~36~ letters? Give an approximate value of $26^{36}$ in standard form.
   b. A billion monkeys each make a billion attempts per second, and have done so since the Universe began, about $4.4\times10^{17}$ seconds ago. How many attempts have they made altogether?
   c. We accept that the probability of succeeding at least once is never more than the number of attempts multiplied by the probability of succeeding in one attempt. What can we conclude here?
