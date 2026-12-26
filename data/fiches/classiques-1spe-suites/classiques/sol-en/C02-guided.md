We reduce the problem with ~n+1~ discs to the problem with ~n~ discs: this gives a recurrence relation, then an explicit formula thanks to a geometric sequence.

1.
   a. One move is enough for one disc: ~h_1=1~. For ~2~ discs: the small one goes from ~A~ to ~B~, the large one from ~A~ to ~C~, the small one from ~B~ to ~C~. That makes ~3~ moves. It cannot be done in fewer: the small disc must move once to free the large one, then once to come back on top of it, and the large one must move at least once. So ~h_2=3~.
   b. Number the discs from the smallest, ~1~, to the largest, ~3~.

      | Move | Disc | From | To |
      | ---- | ---- | ---- | -- |
      | $1$ | $1$ | $A$ | $C$ |
      | $2$ | $2$ | $A$ | $B$ |
      | $3$ | $1$ | $C$ | $B$ |
      | $4$ | $3$ | $A$ | $C$ |
      | $5$ | $1$ | $B$ | $A$ |
      | $6$ | $2$ | $B$ | $C$ |
      | $7$ | $1$ | $A$ | $C$ |

2.
   a. The method has three phases, that is ~h_n+1+h_n=2h_n+1~ moves in all:

      - transfer the ~n~ smallest discs from ~A~ to ~B~: ~h_n~ moves (the largest disc, still at the bottom, is not in the way);
      - move the largest disc from ~A~ to ~C~: ~1~ move;
      - transfer the ~n~ smallest discs from ~B~ to ~C~: ~h_n~ moves.

   b. For the largest disc to be able to move, it must be alone on its rod, and the rod it goes to must be empty, since it cannot be placed on any other disc. **So the ~n~ other discs are all stacked on the third rod.**

      Before the first move of the largest disc, the whole stack of the ~n~ others therefore had to be transferred to another rod: at least ~h_n~ moves. After its last move, this stack must be brought back on top of it: again at least ~h_n~ moves. With at least ~1~ move of the largest disc, it cannot be done in fewer than ~2h_n+1~ moves.

   c. The method of question a) reaches this minimum, so **~h_{n+1}=2h_n+1~**. Hence ~h_3=2*3+1=7~, ~h_4=2*7+1=15~ and ~h_5=2*15+1=31~.

3.
   a. For every integer ~n>=1~:

      $$\begin{align*} v_{n+1} &= h_{n+1}+1 \\ &= 2h_n+1+1 \\ &= 2(h_n+1) \\ &= 2v_n \end{align*}$$

      The sequence ~(v_n)~ is geometric with common ratio ~2~, and ~v_1=h_1+1=2~.

   b. So ~v_n=2*2^{n-1}=2^n~. Since ~h_n=v_n-1~, we obtain **~h_n=2^n-1~**.

4. ~2^{64}-1~ seconds are needed. A year of ~365~ days has ~365*24*3600=31536000~ seconds. Now:

   $$\dfrac{2^{64}-1}{31536000}\approx5.8\times10^{11}$$

   About **~580~ billion years** are needed: there is no risk of seeing the end of the game.

5. One hour is ~3600~ seconds. We work out ~h_{11}=2^{11}-1=2047~ and ~h_{12}=2^{12}-1=4095~. Since ~2047<=3600<4095~ and the sequence ~(h_n)~ is increasing, at most **~11~ discs** can be transferred.
