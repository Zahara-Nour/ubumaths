Each packet of cereal contains a sticker, chosen at random from ~6~ designs. All the designs are equally likely, and the contents of a packet do not depend on those of the others. A collector opens packets one by one.

We assume that the expected value of a sum is the sum of the expected values. Round probabilities to $10^{-4}$.

1. How many packets must he open, on average, to have all ~6~ designs? Compare the average number of packets needed for the first three designs and for the last three. You may study the number of packets to open when he already has ~i~ different designs, until he gets a new one.
2. Only one design is still missing. Since then, he has opened ~10~ packets without finding it, and thinks: "It is bound to turn up soon." What do you think of his sentence? Calculate the probability that he still needs more than ~6~ packets, then the average number of packets he must still open.
3. An album contains ~660~ different stickers, bought one by one with the same assumptions. Using a Python program, calculate the average number of purchases needed to complete it, then the proportion of these purchases spent on finding the last ~50~ stickers. What advice would you give the collector?
4. Check the result of question 1) with a simulation of ~10000~ collections. After `from random import randint`, the Python instruction `randint(1, 6)` returns a random integer between ~1~ and ~6~.
