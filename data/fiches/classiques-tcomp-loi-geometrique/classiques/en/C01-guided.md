Each packet of cereal contains a sticker, chosen at random from ~6~ designs. All the designs are equally likely, and the contents of a packet do not depend on those of the others. A collector opens packets one by one. How many must he open, on average, to have all ~6~ designs?

Round probabilities to $10^{-4}$.

1. He already has ~4~ different designs. Let ~X~ be the number of packets to open until he gets a new design.
   a. Explain why ~X~ follows a geometric distribution and state its parameter.
   b. Calculate $P(X=2)$ and $P(X>5)$.
   c. Calculate $E(X)$ and interpret the result.
2. The complete collection. We assume that the expected value of a sum is the sum of the expected values.
   a. He already has ~i~ different designs, where ~i~ is an integer between ~0~ and ~5~. Express in terms of ~i~ the average number of packets to open until he gets a new design.
   b. He now starts from nothing. Let ~N~ be the total number of packets opened to have all ~6~ designs. Calculate $E(N)$.
   c. Compare the average number of packets needed for the first three designs and for the last three.
3. Only one design is still missing. Let ~Y~ be the number of packets to open, from this moment on, until he finds it. He has just opened ~10~ of them, without success, and thinks: "It is bound to turn up soon."
   a. Calculate the probability that he still needs more than ~6~ packets.
   b. How many packets must he still open, on average? What do you think of his sentence?
4. A large album contains ~n~ different stickers. They are bought one by one, at random, still with the same assumptions.
   a. Express in terms of ~n~ the average number of purchases needed to complete the album. Take ~n~ out as a factor.
   b. Write a Python function `mean(n)` that returns this number. Test it with ~n=6~, then use it for ~n=50~, ~n=100~ and ~n=660~.
   c. The album has ~660~ stickers. How many purchases are needed on average for the last ~50~? For the first half of the album? What advice would you give the collector?
5. A simulation, if Python is available.
   a. Write a function `collection(n)` that simulates a complete collection of ~n~ designs and returns the number of packets opened. After `from random import randint`, the instruction `randint(1, n)` returns a random integer between ~1~ and ~n~.
   b. Calculate the mean obtained over ~10000~ collections of ~6~ designs. Compare it with the result of question 2) b).
