Choose a strictly positive integer ~u_0~, then work out each term from the previous one:

- if ~u_n~ is even, then ~u_{n+1}=u_n/2~;
- if ~u_n~ is odd, then ~u_{n+1}=3u_n+1~.

The **flight time** is the number of steps needed to reach ~1~ for the first time, and the **maximum altitude** is the largest term met on the way.

1. Start with ~u_0=7~.
   a. Work out the terms of the sequence until you reach ~1~.
   b. Give the flight time and the maximum altitude of ~7~.
2. Continue the calculation after reaching ~1~. What happens? Does the sequence seem to get closer and closer to a number?
3. Find the flight time of ~32~, then that of ~2^k~, where ~k~ is a natural number.
4. The function `temps_de_vol(n)` must return the flight time of the integer `n`.

   ```python
   def temps_de_vol(n):
       u = n
       t = 0
       while ......... :
           if u % 2 == 0:
               u = u // 2
           else:
               u = .........
           t = .........
       return t
   ```

   a. Fill in the dotted gaps, then give the flight time of ~27~.
   b. Write a function `altitude(n)` that returns the maximum altitude of `n`. Give that of ~27~.
5. Start with an integer of the form ~4k+1~, where ~k~ is an integer and ~k>=1~.
   a. Show that after three steps you obtain ~3k+1~.
   b. Compare this result with the starting integer. Check with the integer ~13~.
6. A student has checked with a program that every integer from ~1~ to ~10000~ eventually reaches ~1~. Has the student proved that this is true for all strictly positive integers?
