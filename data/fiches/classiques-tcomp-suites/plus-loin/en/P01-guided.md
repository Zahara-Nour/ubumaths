Tomorrow's weather, a customer's phone company: a system moves at random from one state to another. The Russian mathematician Andrey Markov studied such sequences of states at the beginning of the twentieth century. In 1913, he applied them to the sequence of vowels and consonants in *Eugene Onegin*, a novel in verse by Pushkin.

**Markov chain.** A system can be in several **states**. At each step, it changes state or stays where it is, at random. It is a Markov chain if the probabilities of these moves depend only on the present state: not on the past, nor on the number of the step.

Example: each morning, a machine is either working or broken. If it is working, it is still working the next day with probability ~0.9~. If it is broken, it is working the next day with probability ~0.3~.

**Graph.** Each state is a circle. Each arrow carries the probability of moving from the starting state to the finishing state; a loop means that the system stays in the same state. The probabilities on the arrows leaving any one state add up to ~1~.

```figure
fenetre: -4.3 ; 4.3 ; -1.08 ; 1.08
taille: moyenne
description: Two circles, “working” and “broken”. Arrow from working to broken: 0.1. Arrow from broken to working: 0.3. Loop on working: 0.9. Loop on broken: 0.7.
---
cercle(point(-1.85, 0, visible=faux), rayon=0.9, couleur="bleu")
cercle(point(1.85, 0, visible=faux), rayon=0.9, couleur="orange")
texte(-1.85, 0, "working")
texte(1.85, 0, "broken")
vecteur(point(-0.985, 0.25, visible=faux), point(0.985, 0.25, visible=faux), couleur="bleu")
vecteur(point(0.985, -0.25, visible=faux), point(-0.985, -0.25, visible=faux), couleur="orange")
texte(0, 0.5, "0.1", couleur="bleu")
texte(0, -0.5, "0.3", couleur="orange")
arc(point(-3, 0, visible=faux), rayon=0.55, debut=49.889, fin=288.111, couleur="bleu")
vecteur(point(-2.829, -0.523, visible=faux), point(-2.646, -0.421, visible=faux), couleur="bleu")
texte(-3.97, 0, "0.9", couleur="bleu")
arc(point(3, 0, visible=faux), rayon=0.55, debut=229.889, fin=468.111, couleur="orange")
vecteur(point(2.829, 0.523, visible=faux), point(2.646, 0.421, visible=faux), couleur="orange")
texte(3.97, 0, "0.7", couleur="orange")
```

**Transition matrix.** This is the table of these probabilities. Each row corresponds to a starting state, each column to a finishing state. Here, in the order working, broken:

$$M=\begin{pmatrix} 0.9 & 0.1 \\ 0.3 & 0.7 \end{pmatrix}$$

For example, ~0.3~ (row 2, column 1) is the probability of moving from broken to working.

**Distribution.** This is the row made up of the probabilities of each state, at a given step. They add up to ~1~. If the machine is working this morning with probability ~0.6~, the distribution is $\begin{pmatrix} 0.6 & 0.4 \end{pmatrix}$.

**Product of a row and a matrix.** By the law of total probability, the machine is working tomorrow with probability:

$$0.6\times0.9+0.4\times0.3=0.66$$

We multiplied each number in the row by the number in the same position in column 1 of ~M~, then we added. In the same way, column 2 gives the probability that it is broken: $0.6\times0.1+0.4\times0.7=0.34$. We write:

$$\begin{pmatrix} 0.6 & 0.4 \end{pmatrix}\times M=\begin{pmatrix} 0.66 & 0.34 \end{pmatrix}$$

So **distribution at one step × matrix = distribution at the next step**.

**Invariant distribution.** This is a distribution that is left unchanged by this product. Here, $\begin{pmatrix} 0.75 & 0.25 \end{pmatrix}$ is invariant, because $0.75\times0.9+0.25\times0.3=0.75$ and $0.75\times0.1+0.25\times0.7=0.25$.

1. **The weather.** In this model, each day is either dry or rainy. After a dry day, the next day is dry with probability ~0.8~. After a rainy day, the next day is dry with probability ~0.4~.
   a. Draw the graph and write down the transition matrix ~T~, in the order dry, rainy.
   b. Today is dry. Let ~s_n~ be the probability that it is dry in ~n~ days' time; so ~s_0=1~. Calculate ~s_1~ and ~s_2~.
   c. Show that, for every natural number ~n~, ~s_{n+1}=0.4s_n+0.4~.
   d. Find the constant sequence, equal to a number ~k~, that satisfies this relation. Show that the sequence ~(s_n-k)~ is geometric, then express ~s_n~ in terms of ~n~. What is the limit of ~(s_n)~?
   e. Now suppose that today is rainy, and let ~r_n~ be the probability that it is dry in ~n~ days' time; so ~r_0=0~. The sequence ~(r_n)~ satisfies the same relation as ~(s_n)~: why? Calculate ~r_1~, ~r_2~ and ~r_3~, then express ~r_n~ in terms of ~n~. Compare the limits of ~(s_n)~ and ~(r_n)~.
   f. Calculate $\begin{pmatrix} 0.8 & 0.2 \end{pmatrix}\times T$, then $\begin{pmatrix} 0.4 & 0.6 \end{pmatrix}\times T$. We put these two results, in this order, in the two rows of a matrix called ~T^2~. What does the number in row 2, column 1 of ~T^2~ mean?
2. **Three phone companies.** Three phone companies, A, B and C, share a group of customers. In this model, each customer chooses once a year, according to the transition matrix ~K~ (in the order A, B, C):

   $$K=\begin{pmatrix} 0.8 & 0.1 & 0.1 \\ 0.2 & 0.7 & 0.1 \\ 0.2 & 0.2 & 0.6 \end{pmatrix}$$

   We choose a customer at random. Let ~a_n~, ~b_n~ and ~c_n~ be the probabilities that this customer is with A, with B and with C after ~n~ years: these are also the market shares of the companies. At the start, the distribution is $\begin{pmatrix} 0.2 & 0.3 & 0.5 \end{pmatrix}$.
   a. What does the number ~0.7~ in the matrix ~K~ mean? Calculate the distribution after one year.
   b. Show that, for every natural number ~n~, ~a_{n+1}=0.6a_n+0.2~ and ~c_{n+1}=0.5c_n+0.1~. You may use ~a_n+b_n+c_n=1~.
   c. Express ~a_n~ and ~c_n~ in terms of ~n~, then deduce ~b_n~.
   d. Find the limits of the sequences ~(a_n)~, ~(b_n)~ and ~(c_n)~. Check that these three limits form an invariant distribution.
   e. Suppose that this invariant distribution has been reached. What proportion of all the customers leaves A each year? What proportion joins A? Are the customers fixed, like the market shares?
3. **Always a limit?** A lamp is flashing: every second, if it is on, it goes off; if it is off, it comes on.
   a. Write down the transition matrix ~L~, in the order on, off. Check that $\begin{pmatrix} 0.5 & 0.5 \end{pmatrix}$ is an invariant distribution.
   b. At the start, the lamp is on: the distribution is $\begin{pmatrix} 1 & 0 \end{pmatrix}$. Give the distributions at the next four steps. Does the probability that the lamp is on after ~n~ seconds have a limit?
   c. When a Markov chain has an invariant distribution, does it always get closer and closer to it?
