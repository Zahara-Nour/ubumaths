In 1935, the statistician Ronald Fisher describes the following experiment. A lady claims that she can tell, by tasting, whether the milk was poured into her cup before the tea or the tea before the milk. Does she really have this talent, or does she answer at random?

We set a rule before we start: **we believe the lady if a person who answers at random has a probability of at most ~5~% of doing as well as she does, or better.**

1. First design: ~8~ cups. For each cup, we toss a coin to decide what is poured first, without telling the lady. She tastes and gives one answer per cup. We first assume that she answers at random, and we let ~X~ be the number of correct answers.
   a. Explain why ~X~ follows the distribution $\mathcal{B}\left(8\,;\dfrac{1}{2}\right)$.
   b. Calculate $P(X=8)$, $P(X\geqslant 7)$ and $P(X\geqslant 6)$.
   c. What is the minimum number of correct answers needed for us to believe the lady?
2. What if she has a talent? We now assume that she recognises each cup with probability ~0.8~, independently of the others.
   a. With the ~8~ cups and the rule above, what is the probability that we believe the lady? Comment.
   b. We now use ~20~ cups. If the lady answers at random, let ~S~ be the number of correct answers. With a calculator, calculate $P(S\geqslant 14)$ and $P(S\geqslant 15)$. How many correct answers are now needed for us to believe her?
   c. With ~20~ cups, what is the probability that we believe the lady if she recognises each cup with probability ~0.8~? Comment.
3. Second design, Fisher's own: again ~8~ cups, but ~4~ of each kind, presented in random order. The lady knows this, and must pick out the ~4~ cups in which the milk was poured first.
   a. Why does the number of correctly classified cups no longer follow a binomial distribution? You may suppose that ~7~ cups are correctly classified, and look at what happens to the eighth.
   b. How many ways are there to choose ~4~ cups out of ~8~? If the lady answers at random, what is the probability that her ~4~ cups are all correct?
   c. If she answers at random, what is the probability that exactly ~3~ of the ~4~ chosen cups are correct? Do we believe her in this case?
4. Saving cups. We keep Fisher's idea, with as many cups of each kind: the lady picks out those in which the milk was poured first. What is the smallest number of cups that allows us to believe a lady who gets everything right?
5. Drawing the right conclusion. The lady gets everything right with Fisher's design. A journalist writes: "There is only a ~1.4~% chance that she answered at random." Explain why this sentence is wrong, then correct it.
