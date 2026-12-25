We sort the rows into families. When ~p~ is prime, all the families have ~p~ rows, except those of the rows with only one colour: this is what gives the divisibility.

1. **With ~4~ beads.** The family of BBOO is BBOO, BOOB, OOBB, OBBO: it has ~4~ rows. That of BOBO is BOBO, OBOB: **it has only ~2~**. The number ~4~ is not prime.

   **With ~p~ prime.** The integer ~s~ exists, because shifting by ~p~ gives the row again. We write $p=s\times q+r$, with $0\leqslant r<s$. Shifting by ~s~ does not change the row, so shifting by $s\times q$ does not either. Shifting by ~p~ is shifting by $s\times q$, then by ~r~: since shifting by ~p~ gives the row again, so does shifting by ~r~. If ~r~ were not zero, it would be smaller than ~s~ and it would be suitable, which is impossible. So ~r=0~, and ~s~ divides ~p~. Since ~p~ is prime, ~s=1~ or ~s=p~.

   If ~s=1~, each bead has the same colour as the next one: all the beads have the same colour. So, for a row that has at least two colours, we have ~s=p~.

   Let us show that shifting by ~0~, ~1~, …, ~p-1~ then gives rows that are all different. Suppose that shifting by ~i~ and by ~j~ gives the same row, with $0\leqslant i<j\leqslant p-1$. We shift these two rows by a further ~p-i~: the first becomes the original row again, and the second is the original row shifted by ~p+(j-i)~, so by ~j-i~. Shifting by ~j-i~ would thus give the row again, with $1\leqslant j-i<p$: this is impossible, since ~s=p~.

   Shifting by ~p~ or more gives nothing new. **The family contains exactly ~p~ rows.**

2. **The theorem.** There are $a^p$ rows, of which ~a~ have only one colour. There remain $a^p-a$. We can always go back (shifting by ~k~, then by ~p-k~, gives the row again), so each row belongs to only one family. The $a^p-a$ rows are thus divided into families of ~p~ rows, with no common element. **So ~p~ divides $a^p-a$.**

   **The necklaces.** A necklace corresponds to a family. There are ~a~ families with one row and $\dfrac{a^p-a}{p}$ families with ~p~ rows. **The number of necklaces is $\dfrac{a^p-a}{p}+a$.** For ~p=5~ and ~a=3~:

   $$\dfrac{3^5-3}{5}+3=\dfrac{240}{5}+3=48+3=51$$

   **We can make ~51~ necklaces.**

3. **The number ~9~.** If ~9~ were prime, it would divide $2^9-2$, by question 2) with ~a=2~. But $2^9-2=510=9\times56+6$: the remainder is ~6~, it is not zero. **So ~9~ is not prime.**

   **The student's suggestion.** This is the converse of the theorem. The instruction `pow(2, 341, 341)` returns ~2~: there is an integer ~q~ such that $2^{341}=341\times q+2$, so ~341~ divides $2^{341}-2$. And yet $341=11\times31$ is not prime. **The suggestion is false**: this test can prove that a number is not prime, but not that it is prime.
