We work out the first terms by hand, then leave long calculations to a program. Algebra allows us to prove a result that holds for infinitely many integers.

1.
   a. We apply the rule to each term:

      $$7,\ 22,\ 11,\ 34,\ 17,\ 52,\ 26,\ 13,\ 40$$

      $$20,\ 10,\ 5,\ 16,\ 8,\ 4,\ 2,\ 1$$

   b. We have worked out ~17~ terms, from ~u_0~ to ~u_{16}=1~: the flight time of ~7~ is **~16~** and its maximum altitude is **~52~**.

2. ~1~ is odd, so the next term is ~3*1+1=4~, then ~2~, then ~1~. We are back to ~1~, so the same calculations start again: the sequence endlessly repeats the values ~1~, ~4~, ~2~. It always takes these three values, so it **does not get closer and closer to any number**.

3. ~32~, ~16~, ~8~, ~4~, ~2~, ~1~: the flight time of ~32~ is **~5~**.

   More generally, until ~1~ is reached, a power of ~2~ is even, and half of it is the previous power of ~2~: we go from ~2^k~ to ~2^{k-1}~, then to ~2^{k-2}~, and so on down to ~2^0=1~. The exponent goes down by ~1~ at each step: the flight time of ~2^k~ is **~k~**. For ~k=0~, we start from ~1~ and the flight time is indeed ~0~.

4.
   a. We carry on as long as ~1~ has not been reached, and we count one step each time the loop runs.

      ```python
      def temps_de_vol(n):
          u = n
          t = 0
          while u != 1:
              if u % 2 == 0:
                  u = u // 2
              else:
                  u = 3 * u + 1
              t = t + 1
          return t
      ```

      For the integer ~7~, the function does return `16`. For the integer ~27~, it returns `111`: the flight time of ~27~ is **~111~**.

   b. We keep the largest term met so far in memory.

      ```python
      def altitude(n):
          u = n
          maxi = n
          while u != 1:
              if u % 2 == 0:
                  u = u // 2
              else:
                  u = 3 * u + 1
              if u > maxi:
                  maxi = u
          return maxi
      ```

      `altitude(27)` returns `9232`: the maximum altitude of ~27~ is **~9232~**.

5.
   a. ~4k~ is even, so ~4k+1~ is odd. First step:

      $$3(4k+1)+1=12k+4$$

      ~12k+4=2(6k+2)~ is even: the second step gives ~6k+2~. ~6k+2=2(3k+1)~ is even: the third step gives **~3k+1~**.

   b. ~4k+1-(3k+1)=k~ and ~k>=1~, so ~3k+1<4k+1~: **after three steps, we are below the starting integer**. For ~13=4*3+1~, we have ~k=3~ and the steps give ~40~, ~20~, ~10~: we do obtain ~3*3+1=10~, and ~10<13~.

6. **No.** The student has checked ~10000~ cases, but infinitely many integers are left to test: one of them might never reach ~1~. Examples, however many, do not replace a proof. To this day, nobody has proved that all integers reach ~1~, nor found an integer that does not: it is a **conjecture**.
