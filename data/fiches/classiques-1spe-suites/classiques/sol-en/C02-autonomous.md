We reduce the problem with ~n+1~ discs to the problem with ~n~ discs, then we use a geometric sequence.

1. One disc needs one move: ~h_1=1~. For ~2~ discs, the small one goes to ~B~, the large one to ~C~, then the small one to ~C~. It cannot be done in fewer moves, because the small disc must move both before and after the large one: ~h_2=3~. For ~3~ discs, transfer the two small ones to ~B~ (~3~ moves), the large one to ~C~, then the two small ones to ~C~ (~3~ moves), that is ~7~ moves. Question 2) shows that it cannot be done in fewer: ~h_3=7~.

2. **It can be done in ~2h_n+1~ moves**: transfer the ~n~ smallest discs to ~B~ (~h_n~ moves), the largest to ~C~ (~1~ move), then the ~n~ smallest to ~C~ (~h_n~ moves).

   **It cannot be done in fewer**: when the largest disc moves, it is alone on its rod and the rod it goes to is empty. So the ~n~ other discs are all stacked on the third rod. At least ~h_n~ moves were needed to bring them there before the first move of the largest disc, and at least ~h_n~ are needed after its last move to bring them back on top of it.

   So, for every integer ~n>=1~, ~h_{n+1}=2h_n+1~.

3. Let ~v_n=h_n+1~. For every integer ~n>=1~:

   $$\begin{align*} v_{n+1} &= 2h_n+1+1 \\ &= 2(h_n+1) \\ &= 2v_n \end{align*}$$

   The sequence ~(v_n)~ is geometric with common ratio ~2~ and first term ~v_1=2~, so ~v_n=2*2^{n-1}=2^n~. Hence **~h_n=2^n-1~**.

4. A year of ~365~ days has ~31536000~ seconds. For ~64~ discs:

   $$\dfrac{2^{64}-1}{31536000}\approx5.8\times10^{11}$$

   About **~580~ billion years** are needed.

   In one hour, at most ~3600~ moves are made. Now ~h_{11}=2047~ and ~h_{12}=4095~, and the sequence ~(h_n)~ is increasing: the largest stack has **~11~ discs**.
