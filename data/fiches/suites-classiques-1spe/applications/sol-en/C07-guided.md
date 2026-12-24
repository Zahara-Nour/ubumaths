We work out the total distance and the total duration after ~n~ stages with the sum of the terms of a geometric sequence: they remain bounded, however many stages there are.

1.
   a. Achilles runs ~100~ m at ~10~ m/s: ~t_0=100/10=10~ s. During this time, the tortoise moves ~10~ m. In the next stage, Achilles must run these ~10~ m: ~d_1=10~.
   b. ~t_1=10/10=1~ s. The tortoise moves ~1~ m during this time, so ~d_2=1~.

2.
   a. During stage ~n~, Achilles runs ~d_n~ metres at ~10~ m/s, so $t_n=\dfrac{d_n}{10}=0.1d_n$. During this time, the tortoise moves ~1*t_n=0.1d_n~ metres at ~1~ m/s. This is exactly the distance that Achilles must run in the next stage: ~d_{n+1}=0.1d_n~.
   b. The sequence ~(d_n)~ is geometric with common ratio ~0.1~ and first term ~d_0=100~: **~d_n=100*0.1^n~**. So ~t_n=0.1d_n~, that is **~t_n=10*0.1^n~**.

3.
   a. ~D_1=100~, ~D_2=110~, ~D_3=111~ and ~D_4=111.1~. The total distance increases by less and less; it seems to get closer and closer to a number near ~111.1~.
   b. ~D_n~ is the sum of the first ~n~ terms of a geometric sequence with common ratio ~0.1~:

      $$\begin{align*} D_n &= 100\times\dfrac{1-0.1^n}{1-0.1} \\ &= \dfrac{100}{0.9}\times(1-0.1^n) \\ &= \dfrac{1000}{9}\times(1-0.1^n) \end{align*}$$

      Each duration is ~0.1~ times the distance run, so ~R_n=0.1D_n~:

      $$R_n=\dfrac{100}{9}\times(1-0.1^n)$$

   c. ~0.1^n>0~, so ~1-0.1^n<1~. Multiplying by the positive numbers $\dfrac{1000}{9}$ and $\dfrac{100}{9}$, we obtain $D_n<\dfrac{1000}{9}$ and $R_n<\dfrac{100}{9}$.

4. After ~t~ seconds, Achilles is ~10t~ metres from his starting point and the tortoise is ~100+t~ metres from the same point. He catches up with it when:

   $$\begin{align*} 10t &= 100+t \\ 9t &= 100 \\ t &= \dfrac{100}{9} \end{align*}$$

   He has then run $10\times\dfrac{100}{9}=\dfrac{1000}{9}$ metres. **Achilles catches up with the tortoise after $\dfrac{100}{9}$ s, that is about ~11.1~ s, about ~111.1~ m from his starting point.** These are the two numbers of question 3) c).

5. Zeno splits the race into infinitely many stages, and concludes that it lasts for ever. This is the mistake: **infinitely many stages can fit into a bounded duration**, because the stages are shorter and shorter. All the stages described take place before the time $\dfrac{100}{9}$ s; the reasoning says nothing about what happens at that moment or afterwards.
