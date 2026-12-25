The law of total probability turns each chain into sequences of the form ~u_{n+1}=au_n+b~, which we know how to study.

1.
   a. The arrows leaving any one state add up to ~1~. So after a dry day, it rains with probability ~1-0.8=0.2~; after a rainy day, it rains with probability ~1-0.4=0.6~.

      ```figure
      fenetre: -4.3 ; 4.3 ; -1.08 ; 1.08
      taille: moyenne
      description: Two circles, “dry” and “rainy”. Arrow from dry to rainy: 0.2. Arrow from rainy to dry: 0.4. Loop on dry: 0.8. Loop on rainy: 0.6.
      ---
      cercle(point(-1.85, 0, visible=faux), rayon=0.9, couleur="bleu")
      cercle(point(1.85, 0, visible=faux), rayon=0.9, couleur="orange")
      texte(-1.85, 0, "dry")
      texte(1.85, 0, "rainy")
      vecteur(point(-0.985, 0.25, visible=faux), point(0.985, 0.25, visible=faux), couleur="bleu")
      vecteur(point(0.985, -0.25, visible=faux), point(-0.985, -0.25, visible=faux), couleur="orange")
      texte(0, 0.5, "0.2", couleur="bleu")
      texte(0, -0.5, "0.4", couleur="orange")
      arc(point(-3, 0, visible=faux), rayon=0.55, debut=49.889, fin=288.111, couleur="bleu")
      vecteur(point(-2.829, -0.523, visible=faux), point(-2.646, -0.421, visible=faux), couleur="bleu")
      texte(-3.97, 0, "0.8", couleur="bleu")
      arc(point(3, 0, visible=faux), rayon=0.55, debut=229.889, fin=468.111, couleur="orange")
      vecteur(point(2.829, 0.523, visible=faux), point(2.646, 0.421, visible=faux), couleur="orange")
      texte(3.97, 0, "0.6", couleur="orange")
      ```

      $$T=\begin{pmatrix} 0.8 & 0.2 \\ 0.4 & 0.6 \end{pmatrix}$$

   b. Today is dry, so **~s_1=0.8~**. Tomorrow's distribution is $\begin{pmatrix} 0.8 & 0.2 \end{pmatrix}$. We multiply it by column 1 of ~T~:

      $$s_2=0.8\times0.8+0.2\times0.4=0.72$$

   c. In ~n~ days' time, it is dry with probability ~s_n~ and rainy with probability ~1-s_n~. By the law of total probability:

      $$\begin{align*} s_{n+1} &= 0.8s_n+0.4(1-s_n) \\ &= 0.4s_n+0.4 \end{align*}$$

   d. The constant sequence equal to ~k~ satisfies the relation if ~k=0.4k+0.4~, that is ~0.6k=0.4~, so $k=\dfrac{2}{3}$.

      We subtract the equalities ~s_{n+1}=0.4s_n+0.4~ and ~k=0.4k+0.4~:

      $$s_{n+1}-k=0.4(s_n-k)$$

      So the sequence ~(s_n-k)~ is geometric, with common ratio ~0.4~ and first term $1-\dfrac{2}{3}=\dfrac{1}{3}$. For every natural number ~n~:

      $$s_n=\dfrac{2}{3}+\dfrac{1}{3}\times0.4^n$$

      As ~0<0.4<1~, $\lim\limits_{n \to +\infty} 0.4^n=0$. So $\lim\limits_{n \to +\infty} s_n=\dfrac{2}{3}$.

   e. The working in question 1) c) does not use today's weather: it depends only on the transition probabilities. So ~r_{n+1}=0.4r_n+0.4~, and:

      $$\begin{align*} r_1 &= 0.4\times0+0.4=0.4 \\ r_2 &= 0.4\times0.4+0.4=0.56 \\ r_3 &= 0.4\times0.56+0.4=0.624 \end{align*}$$

      As in question 1) d), the sequence with general term $r_n-\dfrac{2}{3}$ is geometric with common ratio ~0.4~. Its first term is $0-\dfrac{2}{3}=-\dfrac{2}{3}$. So:

      $$r_n=\dfrac{2}{3}-\dfrac{2}{3}\times0.4^n$$

      We get $\lim\limits_{n \to +\infty} r_n=\dfrac{2}{3}$. **The two limits are equal**: in the long term, the probability of a dry day is close to $\dfrac{2}{3}$, whatever today's weather. The chain “forgets” its starting state.

   f. The rows $\begin{pmatrix} 0.8 & 0.2 \end{pmatrix}$ and $\begin{pmatrix} 0.4 & 0.6 \end{pmatrix}$ are tomorrow's distributions, after a dry day and after a rainy day. So multiplying them by ~T~ gives the distributions in two days' time. For the first row:

      $$\begin{align*} 0.8\times0.8+0.2\times0.4 &= 0.72 \\ 0.8\times0.2+0.2\times0.6 &= 0.28 \end{align*}$$

      For the second row:

      $$\begin{align*} 0.4\times0.8+0.6\times0.4 &= 0.56 \\ 0.4\times0.2+0.6\times0.6 &= 0.44 \end{align*}$$

      So:

      $$T^2=\begin{pmatrix} 0.72 & 0.28 \\ 0.56 & 0.44 \end{pmatrix}$$

      The number ~0.56~ is the **probability that it is dry in two days' time, given that today is rainy**. It is equal to ~r_2~. The matrix ~T^2~ contains the transition probabilities over two days.

2.
   a. The number ~0.7~ is in the row for B and in the column for B: it is the probability that a customer of B stays with B the following year.

      We multiply the starting row by each column of ~K~:

      $$\begin{align*} a_1 &= 0.2\times0.8+0.3\times0.2+0.5\times0.2 \\ &= 0.32 \\ b_1 &= 0.2\times0.1+0.3\times0.7+0.5\times0.2 \\ &= 0.33 \\ c_1 &= 0.2\times0.1+0.3\times0.1+0.5\times0.6 \\ &= 0.35 \end{align*}$$

      After one year, the distribution is $\begin{pmatrix} 0.32 & 0.33 & 0.35 \end{pmatrix}$. The sum is indeed ~1~.

   b. We use column 1 of ~K~, then ~b_n+c_n=1-a_n~:

      $$\begin{align*} a_{n+1} &= 0.8a_n+0.2b_n+0.2c_n \\ &= 0.8a_n+0.2(1-a_n) \\ &= 0.6a_n+0.2 \end{align*}$$

      In the same way, we use column 3, then ~a_n+b_n=1-c_n~:

      $$\begin{align*} c_{n+1} &= 0.1a_n+0.1b_n+0.6c_n \\ &= 0.1(1-c_n)+0.6c_n \\ &= 0.5c_n+0.1 \end{align*}$$

   c. **For ~a_n~.** The constant solution satisfies ~x=0.6x+0.2~, so ~0.4x=0.2~ and ~x=0.5~. By subtraction, ~a_{n+1}-0.5=0.6(a_n-0.5)~: the sequence ~(a_n-0.5)~ is geometric, with common ratio ~0.6~ and first term ~0.2-0.5=-0.3~. So:

      $$a_n=0.5-0.3\times0.6^n$$

      **For ~c_n~.** The constant solution satisfies ~x=0.5x+0.1~, so ~0.5x=0.1~ and ~x=0.2~. The sequence ~(c_n-0.2)~ is geometric, with common ratio ~0.5~ and first term ~0.5-0.2=0.3~. So:

      $$c_n=0.2+0.3\times0.5^n$$

      **For ~b_n~.** As ~b_n=1-a_n-c_n~:

      $$b_n=0.3+0.3\times0.6^n-0.3\times0.5^n$$

   d. As ~0<0.6<1~ and ~0<0.5<1~, the sequences ~(0.6^n)~ and ~(0.5^n)~ have limit ~0~. So:

      $$\begin{align*} \lim\limits_{n \to +\infty} a_n &= 0.5 \\ \lim\limits_{n \to +\infty} b_n &= 0.3 \\ \lim\limits_{n \to +\infty} c_n &= 0.2 \end{align*}$$

      These limits add up to ~1~. We multiply the row $\begin{pmatrix} 0.5 & 0.3 & 0.2 \end{pmatrix}$ by each column of ~K~:

      $$\begin{align*} 0.5\times0.8+0.3\times0.2+0.2\times0.2 &= 0.5 \\ 0.5\times0.1+0.3\times0.7+0.2\times0.2 &= 0.3 \\ 0.5\times0.1+0.3\times0.1+0.2\times0.6 &= 0.2 \end{align*}$$

      We get the same row again: **this distribution is invariant**.

   e. A customer of A leaves with probability ~0.1+0.1=0.2~. Half of the customers are with A, so the proportion of all the customers that leaves A is:

      $$0.5\times0.2=0.1$$

      Customers of B and customers of C move to A with probability ~0.2~. The proportion that joins A is:

      $$0.3\times0.2+0.2\times0.2=0.1$$

      Each year, ~10~% of all the customers leave A and ~10~% join it: departures and arrivals balance out. **The market shares are fixed, but the customers are not**: they keep changing company.

3.
   a. Each change of state has probability ~1~:

      $$L=\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$

      The two columns give $0.5\times0+0.5\times1=0.5$ and $0.5\times1+0.5\times0=0.5$. We get $\begin{pmatrix} 0.5 & 0.5 \end{pmatrix}$ again: this distribution is **invariant**.

   b. Every second, the lamp changes state. The next four distributions are:

      $$\begin{pmatrix} 0 & 1 \end{pmatrix},\ \begin{pmatrix} 1 & 0 \end{pmatrix},\ \begin{pmatrix} 0 & 1 \end{pmatrix},\ \begin{pmatrix} 1 & 0 \end{pmatrix}$$

      The probability that the lamp is on is ~1~ if ~n~ is even and ~0~ if ~n~ is odd. It does not get close to any one number: **it has no limit**.

   c. **No.** The lamp has an invariant distribution, $\begin{pmatrix} 0.5 & 0.5 \end{pmatrix}$, but, if it is on at the start, its distribution alternates for ever and does not get closer to it.
