A number that is not prime always has a small prime divisor. This is why it is enough to cross out the multiples of a few numbers.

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

   b. There are **~30~ prime numbers** left: ~2~, ~3~, ~5~, ~7~, ~11~, ~13~, ~17~, ~19~, ~23~, ~29~, ~31~, ~37~, ~41~, ~43~, ~47~, ~53~, ~59~, ~61~, ~67~, ~71~, ~73~, ~79~, ~83~, ~89~, ~97~, ~101~, ~103~, ~107~, ~109~, ~113~.

2.
   a. ~91=7*13~, so ~d=7~ and ~q=13~.
   b. Since ~d<=q~ and ~d~ is positive, ~d*d<=d*q~, that is ~d^2<=n~. Now ~n<=120~, so ~d^2<=120~. Since ~11^2=121~, the number ~d~ is less than ~11~. It is an integer, so ~d<=10~.
   c. The integer ~d~ is greater than or equal to ~2~, so it has a prime divisor. This divisor is less than or equal to ~d~, and so to ~10~: it is ~2~, ~3~, ~5~ or ~7~. Since it divides ~d~ and ~d~ divides ~n~, it also divides ~n~. So ~n~ is a multiple of ~2~, ~3~, ~5~ or ~7~.

      This number ~n~ is not prime, so it is different from ~2~, ~3~, ~5~ and ~7~: it has been crossed out. **So all the non-prime numbers are crossed out once we have finished with ~7~.** The numbers that are left are prime.

3.
   a. From the second row onwards, the prime numbers are only in **columns ~1~ and ~5~**.
   b. Let ~p~ be a prime number with ~p>=5~. It is in one of the six columns. We rule out four of them:

      - ~6k+2=2(3k+1)~, ~6k+4=2(3k+2)~ and ~6k+6=2(3k+3)~ are multiples of ~2~;
      - ~6k+3=3(2k+1)~ is a multiple of ~3~.

      A prime number ~p>=5~ is neither a multiple of ~2~ nor a multiple of ~3~. **So it can be written ~6k+1~ or ~6k+5~.**

   c. **No.** For example, ~25=6*4+1~ and ~35=6*5+5~, but ~25=5*5~ and ~35=5*7~ are not prime. Just one of these counterexamples is enough.
   d. By question b), ~p~ can be written ~6k+1~ or ~6k+5~.

      If ~p=6k+1~, then ~p+2=6k+3=3(2k+1)~ is a multiple of ~3~ greater than ~3~: it is not prime. This case is impossible.

      So ~p=6k+5~, and ~p+1=6k+6=6(k+1)~. **The number ~p+1~ is a multiple of ~6~.** For example, ~12~ is between ~11~ and ~13~.

4.
   a. ~5^2-1=24~, ~7^2-1=48=24*2~ and ~11^2-1=120=24*5~: they are indeed multiples of ~24~.
   b. By question 3) b), ~p~ can be written ~6k+1~ or ~6k+5~. In the first case, we take ~m=k~. In the second, we notice that ~6k+5=6(k+1)-1~, and we take ~m=k+1~.
   c. **First case: ~p=6m+1~.**

      $$\begin{align*} p^2-1 &= (6m+1)(6m+1)-1 \\ &= 36m^2+6m+6m+1-1 \\ &= 36m^2+12m \\ &= 12m(3m+1) \end{align*}$$

      **Second case: ~p=6m-1~.**

      $$\begin{align*} p^2-1 &= (6m-1)(6m-1)-1 \\ &= 36m^2-6m-6m+1-1 \\ &= 36m^2-12m \\ &= 12m(3m-1) \end{align*}$$

   d. **If ~m~ is even**, the products ~m(3m+1)~ and ~m(3m-1)~ are multiples of ~m~, so they are even.

      **If ~m~ is odd**, there is an integer ~r~ such that ~m=2r+1~. Then ~3m+1=6r+4=2(3r+2)~ and ~3m-1=6r+2=2(3r+1)~ are even, so both products are too.

      In every case, there is an integer ~s~ such that the product is equal to ~2s~. Then ~p^2-1=12*2s=24s~. **For every prime number ~p>=5~, the number ~p^2-1~ is a multiple of ~24~.**

5.
   a. We try ~2~, ~3~, ~5~, ~7~, ~11~, ~13~, and so on. The divisions are not exact until ~43~: ~2021=43*47~. **~2021~ is not prime.**
   b. If ~2027~ were not prime, we could write ~2027=d*q~ with ~1<d<=q~, so ~d^2<=2027~. Since ~47^2=2209~ is greater than ~2027~, we would have ~d<47~. Then ~2027~ would have a prime divisor less than ~47~.

      So it is enough to try **the ~14~ prime numbers from ~2~ to ~43~**. The remainders when ~2027~ is divided by ~2~, ~3~, ~5~, ~7~, ~11~, ~13~ and ~17~ are ~1~, ~2~, ~2~, ~4~, ~3~, ~12~ and ~4~. The remainders for ~19~, ~23~, ~29~, ~31~, ~37~, ~41~ and ~43~ are ~13~, ~3~, ~26~, ~12~, ~29~, ~18~ and ~6~.

      No remainder is zero: **~2027~ is prime**.

6.
   a. If a divisor is found, `n` is not prime. If the loop ends without finding one, `n` is prime.

      ```python
      def est_premier(n):
          if n < 2:
              return False
          d = 2
          while d * d <= n:
              if n % d == 0:
                  return False
              d = d + 1
          return True


      def compte(N):
          c = 0
          for n in range(2, N + 1):
              if est_premier(n):
                  c = c + 1
          return c
      ```

   b. If `n` is not prime, it has a divisor ~d~ such that ~d^2<=n~, as in question 2) b). So if no divisor has been found when `d * d` is greater than `n`, there is none other than ~1~ and `n`.
   c. By question 1) b), `compte(120)` returns `30`. The computer gives **`168` for `compte(1000)`** and **`1229` for `compte(10000)`**. From ~1~ to ~1000~, ~16.8~% of the numbers are prime. From ~1~ to $10\,000$, ~12.29~% are. Yes, they become rarer.
