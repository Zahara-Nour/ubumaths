A number that is not prime always has a small prime divisor. This idea is used both for the sieve and for testing a single number.

1.
   a. The prime numbers are in bold. All the others should be crossed out.

      | Col. 1 | Col. 2 | Col. 3 | Col. 4 | Col. 5 | Col. 6 |
      | --- | --- | --- | --- | --- | --- |
      | $1$ | $\mathbf{2}$ | $\mathbf{3}$ | $4$ | $\mathbf{5}$ | $6$ |
      | $\mathbf{7}$ | $8$ | $9$ | $10$ | $\mathbf{11}$ | $12$ |
      | $\mathbf{13}$ | $14$ | $15$ | $16$ | $\mathbf{17}$ | $18$ |
      | $\mathbf{19}$ | $20$ | $21$ | $22$ | $\mathbf{23}$ | $24$ |
      | $25$ | $26$ | $27$ | $28$ | $\mathbf{29}$ | $30$ |
      | $\mathbf{31}$ | $32$ | $33$ | $34$ | $35$ | $36$ |
      | $\mathbf{37}$ | $38$ | $39$ | $40$ | $\mathbf{41}$ | $42$ |
      | $\mathbf{43}$ | $44$ | $45$ | $46$ | $\mathbf{47}$ | $48$ |
      | $49$ | $50$ | $51$ | $52$ | $\mathbf{53}$ | $54$ |
      | $55$ | $56$ | $57$ | $58$ | $\mathbf{59}$ | $60$ |
      | $\mathbf{61}$ | $62$ | $63$ | $64$ | $65$ | $66$ |
      | $\mathbf{67}$ | $68$ | $69$ | $70$ | $\mathbf{71}$ | $72$ |
      | $\mathbf{73}$ | $74$ | $75$ | $76$ | $77$ | $78$ |
      | $\mathbf{79}$ | $80$ | $81$ | $82$ | $\mathbf{83}$ | $84$ |
      | $85$ | $86$ | $87$ | $88$ | $\mathbf{89}$ | $90$ |
      | $91$ | $92$ | $93$ | $94$ | $95$ | $96$ |
      | $\mathbf{97}$ | $98$ | $99$ | $100$ | $\mathbf{101}$ | $102$ |
      | $\mathbf{103}$ | $104$ | $105$ | $106$ | $\mathbf{107}$ | $108$ |
      | $\mathbf{109}$ | $110$ | $111$ | $112$ | $\mathbf{113}$ | $114$ |
      | $115$ | $116$ | $117$ | $118$ | $119$ | $120$ |

      There are **~30~ numbers** left: ~2~, ~3~, ~5~, ~7~, ~11~, ~13~, ~17~, ~19~, ~23~, ~29~, ~31~, ~37~, ~41~, ~43~, ~47~, ~53~, ~59~, ~61~, ~67~, ~71~, ~73~, ~79~, ~83~, ~89~, ~97~, ~101~, ~103~, ~107~, ~109~, ~113~.

   b. A number that is crossed out is not prime: it is ~1~, or a multiple of ~2~, ~3~, ~5~ or ~7~ greater than that divisor.

      We must show that all the non-prime numbers are crossed out. Let ~n~ be an integer between ~2~ and ~120~ that is not prime. We can write ~n=d*q~, where ~d~ and ~q~ are integers such that ~1<d<=q~. Then ~d*d<=d*q~, that is ~d^2<=n~. So ~d^2<=120~. Since ~11^2=121~, we have ~d<=10~.

      The integer ~d~ has a prime divisor, less than or equal to ~10~: it is ~2~, ~3~, ~5~ or ~7~. This number divides ~d~, so it divides ~n~. Since ~n~ is not prime, it is different from this divisor: ~n~ has been crossed out.

      **So the numbers that are left are exactly the prime numbers up to ~120~.**

2. From the second row onwards, they are only in **columns ~1~ and ~5~**. Here is the proof. The numbers in one row can be written ~6k+1~, ~6k+2~, ~6k+3~, ~6k+4~, ~6k+5~ and ~6k+6~, where ~k~ is a natural number. Among them:

   - ~6k+2=2(3k+1)~, ~6k+4=2(3k+2)~ and ~6k+6=2(3k+3)~ are multiples of ~2~;
   - ~6k+3=3(2k+1)~ is a multiple of ~3~.

   A prime number ~p>=5~ is neither a multiple of ~2~ nor a multiple of ~3~. **So it can be written ~6k+1~ or ~6k+5~.**

   However, not all the numbers in these columns are prime: ~25=6*4+1~, but ~25=5*5~.

3. By question 2), ~p=6k+1~ or ~p=6k+5~. In the first case, let ~m=k~. In the second, ~6k+5=6(k+1)-1~, and we let ~m=k+1~. So there is an integer ~m~ such that ~p=6m+1~ or ~p=6m-1~.

   **If ~p=6m+1~:**

   $$\begin{align*} p^2-1 &= (6m+1)(6m+1)-1 \\ &= 36m^2+12m \\ &= 12m(3m+1) \end{align*}$$

   **If ~p=6m-1~:**

   $$\begin{align*} p^2-1 &= (6m-1)(6m-1)-1 \\ &= 36m^2-12m \\ &= 12m(3m-1) \end{align*}$$

   We still have to show that ~m(3m+1)~ and ~m(3m-1)~ are even.

   If ~m~ is even, these two products are multiples of ~m~, so they are even.

   If ~m~ is odd, there is an integer ~r~ such that ~m=2r+1~. Then ~3m+1=6r+4=2(3r+2)~ and ~3m-1=6r+2=2(3r+1)~ are even, so both products are too.

   In every case, there is an integer ~s~ such that the product is equal to ~2s~, and ~p^2-1=12*2s=24s~. **The number ~p^2-1~ is a multiple of ~24~.** For example, ~7^2-1=48=24*2~.

4. We try the prime numbers in order: ~2021=43*47~, so **~2021~ is not prime**.

   If ~2027~ were not prime, we would have ~2027=d*q~ with ~1<d<=q~, so ~d^2<=2027~. Since ~47^2=2209~ is greater than ~2027~, we would have ~d<47~, and ~2027~ would have a prime divisor less than ~47~. So **~14~ trials** are enough, with the prime numbers from ~2~ to ~43~.

   The remainders when ~2027~ is divided by ~2~, ~3~, ~5~, ~7~, ~11~, ~13~ and ~17~ are ~1~, ~2~, ~2~, ~4~, ~3~, ~12~ and ~4~. The remainders for ~19~, ~23~, ~29~, ~31~, ~37~, ~41~ and ~43~ are ~13~, ~3~, ~26~, ~12~, ~29~, ~18~ and ~6~. None of them is zero: **~2027~ is prime**.
