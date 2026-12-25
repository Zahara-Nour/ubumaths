A prime number is a natural number that has exactly two divisors: ~1~ and itself. To find all of them, up to a chosen number, we cross out the others. This method is named after Eratosthenes, a Greek scholar of the 3rd century BC.

Here are the whole numbers from ~1~ to ~120~, arranged in ~6~ columns.

| Col. 1 | Col. 2 | Col. 3 | Col. 4 | Col. 5 | Col. 6 |
| --- | --- | --- | --- | --- | --- |
| $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
| $13$ | $14$ | $15$ | $16$ | $17$ | $18$ |
| $19$ | $20$ | $21$ | $22$ | $23$ | $24$ |
| $25$ | $26$ | $27$ | $28$ | $29$ | $30$ |
| $31$ | $32$ | $33$ | $34$ | $35$ | $36$ |
| $37$ | $38$ | $39$ | $40$ | $41$ | $42$ |
| $43$ | $44$ | $45$ | $46$ | $47$ | $48$ |
| $49$ | $50$ | $51$ | $52$ | $53$ | $54$ |
| $55$ | $56$ | $57$ | $58$ | $59$ | $60$ |
| $61$ | $62$ | $63$ | $64$ | $65$ | $66$ |
| $67$ | $68$ | $69$ | $70$ | $71$ | $72$ |
| $73$ | $74$ | $75$ | $76$ | $77$ | $78$ |
| $79$ | $80$ | $81$ | $82$ | $83$ | $84$ |
| $85$ | $86$ | $87$ | $88$ | $89$ | $90$ |
| $91$ | $92$ | $93$ | $94$ | $95$ | $96$ |
| $97$ | $98$ | $99$ | $100$ | $101$ | $102$ |
| $103$ | $104$ | $105$ | $106$ | $107$ | $108$ |
| $109$ | $110$ | $111$ | $112$ | $113$ | $114$ |
| $115$ | $116$ | $117$ | $118$ | $119$ | $120$ |

1. The sieve.
   a. Cross out ~1~. Keep ~2~ and cross out all its other multiples. Do the same with ~3~, then with ~5~, then with ~7~.
   b. Write the list of the numbers that are left. How many are there?
2. Why can we stop at ~7~? Let ~n~ be an integer between ~2~ and ~120~ that is not prime. We can write ~n=d*q~, where ~d~ and ~q~ are integers such that ~1<d<=q~.
   a. Give ~d~ and ~q~ for ~n=91~.
   b. Show that ~d^2<=n~. Deduce that ~d<=10~.
   c. Recall that every integer greater than or equal to ~2~ has a prime divisor. Show that ~n~ is a multiple of ~2~, ~3~, ~5~ or ~7~. Conclude.
3. The columns.
   a. From the second row onwards, in which columns are there prime numbers?
   b. The numbers in one row can be written ~6k+1~, ~6k+2~, ~6k+3~, ~6k+4~, ~6k+5~ and ~6k+6~, where ~k~ is a natural number. Prove that every prime number ~p>=5~ can be written ~6k+1~ or ~6k+5~.
   c. Is the converse true: is a number that can be written ~6k+1~ or ~6k+5~ always prime?
   d. Two prime numbers ~p~ and ~p+2~ are called **twin primes**, like ~11~ and ~13~. Show that, if ~p>=5~, the number ~p+1~ between them is a multiple of ~6~.
4. A surprising property. Let ~p~ be a prime number with ~p>=5~.
   a. Work out ~p^2-1~ for ~p=5~, ~p=7~ and ~p=11~. Check that the three results are multiples of ~24~.
   b. Explain why there is an integer ~m~ such that ~p=6m+1~ or ~p=6m-1~.
   c. Show that ~p^2-1=12m(3m+1)~ in the first case, and that ~p^2-1=12m(3m-1)~ in the second.
   d. By studying the case where ~m~ is even and the case where ~m~ is odd, show that ~m(3m+1)~ and ~m(3m-1)~ are always even. Conclude.
5. Testing a single number.
   a. Is ~2021~ prime? Try the prime numbers in order, with a calculator.
   b. We are given ~47^2=2209~. Which prime numbers is it enough to try in order to know whether ~2027~ is prime? Conclude.
6. In Python, `n % d` gives the remainder when `n` is divided by `d`. The function `est_premier(n)` must return `True` if `n` is prime and `False` otherwise. The function `compte(N)` must return the number of prime numbers from `2` to `N`.

   ```python
   def est_premier(n):
       if n < 2:
           return False
       d = 2
       while d * d <= n:
           if n % d == 0:
               return ......
           d = d + 1
       return ......


   def compte(N):
       c = 0
       for n in range(2, N + 1):
           if est_premier(n):
               c = ......
       return c
   ```

   a. Fill in the dots.
   b. Why can the `while` loop stop as soon as `d * d` is greater than `n`?
   c. What value must `compte(120)` return? Run `compte(1000)` and `compte(10000)` on a computer. Do prime numbers become rarer?
