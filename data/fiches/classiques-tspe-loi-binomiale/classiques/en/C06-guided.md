A digital message is a sequence of **bits**: each bit is ~0~ or ~1~. When it is sent, a poor-quality line sometimes turns a ~0~ into a ~1~, or a ~1~ into a ~0~: we say that the bit is **flipped**. Each bit sent is flipped with probability ~p~ (~0<p<1~), independently of the others.

For protection, we send each bit of the message ~r~ times in a row, where ~r~ is an **odd** integer. The receiver keeps the most frequent value among the ~r~ copies received. With ~r=3~, for example, if the receiver gets ~1~, ~0~, ~1~, it keeps ~1~.

1. Tripling each bit: ~r=3~. Let ~X~ be the number of flipped copies among the ~3~ copies of a bit.
   a. Explain why ~X~ follows a binomial distribution and give its parameters.
   b. Let ~f(p)~ be the probability that the receiver keeps a wrong value. Show that ~f(p)=3p^2-2p^3~.
   c. Calculate ~f(0.1)~. Comment.
2. Is it always useful?
   a. Show that $f(p)-p=-p(1-p)(1-2p)$.
   b. For which values of ~p~ is it better to triple each bit than to send it only once?
   c. Why not send only ~2~ copies? Calculate the probability that the two copies received are different, then the probability that they are both flipped. What can the receiver do in each case?
3. A message of $1\,000$ bits, with ~p=0.01~. We say that the message is **intact** if the receiver keeps the right value for each of its $1\,000$ bits.
   a. What is the probability that the message is intact if each bit is sent only once?
   b. And if each bit is tripled?
4. How many copies? We keep ~p=0.01~ and $1\,000$ bits. Write a Python program that gives the smallest odd integer ~r~ for which the message is intact with a probability of at least ~0.999~. How many bits are then sent? After `from math import comb`, the instruction `comb(r, k)` gives the binomial coefficient $\binom{r}{k}$.
5. Better than repeating. In 1950, Richard Hamming publishes a code that turns each block of ~4~ bits of the message into a block of ~7~ bits, sent only once. We accept without proof that the receiver recovers the ~4~ bits of the message if at most one of the ~7~ bits is flipped. If there are more, we count the block as wrong. We keep ~p=0.01~.
   a. Calculate the probability that a block is right.
   b. What is the probability that the message of $1\,000$ bits is intact? How many bits are sent?
   c. In a table, give for each method (a single copy, Hamming's code, ~3~, ~5~ and ~7~ copies) the number of bits sent and the probability that the message is intact. Comment.
