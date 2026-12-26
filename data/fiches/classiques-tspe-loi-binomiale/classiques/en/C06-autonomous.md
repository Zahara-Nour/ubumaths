A digital message is a sequence of **bits**: each bit is ~0~ or ~1~. When it is sent, a poor-quality line sometimes turns a ~0~ into a ~1~, or a ~1~ into a ~0~: we say that the bit is **flipped**. Each bit sent is flipped with probability ~p~ (~0<p<1~), independently of the others.

For protection, we send each bit of the message ~r~ times in a row, where ~r~ is an **odd** integer. The receiver keeps the most frequent value among the ~r~ copies received. With ~r=3~, for example, if the receiver gets ~1~, ~0~, ~1~, it keeps ~1~.

We say that the message is **intact** if the receiver recovers the right value of all its bits.

1. We take ~r=3~. Express in terms of ~p~ the probability that the receiver keeps a wrong value for a given bit. For which values of ~p~ is it better to triple each bit than to send it only once?
2. We send a message of $1\,000$ bits, with ~p=0.01~. Calculate the probability that it is intact if each bit is sent only once, then if each bit is tripled. With a Python program, find the smallest odd integer ~r~ for which this probability is at least ~0.999~. After `from math import comb`, the instruction `comb(r, k)` gives the binomial coefficient $\binom{r}{k}$.
3. In 1950, Richard Hamming publishes a code that turns each block of ~4~ bits of the message into a block of ~7~ bits, sent only once. We accept without proof that the receiver recovers the ~4~ bits of the message if at most one of the ~7~ bits is flipped. If there are more, we count the block as wrong. For the message of question 2), compare this code with tripling: number of bits sent, probability that the message is intact.
