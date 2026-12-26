You already know how to recognise a multiple of ~3~ or ~9~ by adding its digits. We are going to prove why this works, find a test for ~11~, and then explain a magic trick.

**Notation.** We write $\overline{abcd}$ for the four-digit number written with the digits ~a~, ~b~, ~c~ and ~d~, in this order. The bar avoids confusion with a product. For example, with ~a=4~, ~b=5~, ~c=1~ and ~d=8~, the number $\overline{abcd}$ is ~4518~. So:

$$\overline{abcd}=1000a+100b+10c+d$$

1. An example.
   a. Copy and fill in the two missing numbers:

      $$\begin{align*} 4518 &= 4\times(999+1)+5\times(99+1) \\ &\ \ \ +1\times(9+1)+8 \\ &= 9\times\ldots+\ldots \end{align*}$$

   b. Deduce, without doing a division, that ~4518~ is a multiple of ~9~.
2. The tests for ~9~ and ~3~. Let ~N~ be the number $\overline{abcd}$ and let ~S~ be the sum of its digits: ~S=a+b+c+d~.
   a. Show that ~N=9(111a+11b+c)+S~.
   b. Suppose that ~S~ is a multiple of ~9~. Show that ~N~ is a multiple of ~9~.
   c. Suppose that ~N~ is a multiple of ~9~. Show that ~S~ is a multiple of ~9~. Which equivalence has been proved? What does it become if ~9~ is replaced by ~3~?
   d. Show that ~N~ and ~S~ have the same remainder when divided by ~9~. Without doing the division, give the remainder of ~7352~.
   e. A student claims: "If the sum of the digits of a number is a multiple of ~7~, then the number is a multiple of ~7~." Show that the student is wrong.
3. A test for ~11~.
   a. Check that ~99~ and ~1001~ are multiples of ~11~.
   b. Let ~T=-a+b-c+d~. By writing ~10=11-1~, ~100=99+1~ and ~1000=1001-1~, show that ~N=11(91a+9b+c)+T~.
   c. Deduce that ~N~ is a multiple of ~11~ if and only if ~T~ is a multiple of ~11~.
   d. The number ~T~ can be zero or negative: ~0=11*0~ and ~-22=11*(-2)~ are multiples of ~11~. Is ~9174~ a multiple of ~11~? What about a number of the form $\overline{abba}$, such as ~3773~?
4. Two missing digits. A number is written $\overline{5xy\,2}$: the digits ~x~ and ~y~ have been rubbed out. We know that it is a multiple of ~9~ and of ~11~.
   a. Using the test for ~9~, show that ~x+y=2~ or ~x+y=11~.
   b. Using the test for ~11~, show that ~x-y=3~ or ~x-y=-8~.
   c. By studying the four possible cases, find the number.
5. A magic trick. A spectator secretly chooses a number with at least three digits, then shuffles its digits to get another number. She subtracts the smaller one from the larger one. In the result, she hides one **non-zero** digit, then she announces the sum of the other digits. The magician immediately names the hidden digit.
   a. The spectator chooses ~7352~ and shuffles it into ~2357~. Work out the difference, then the sum of the digits of this difference.
   b. We assume that the results of question 2) hold for any number of digits. Show that the difference is always a multiple of ~9~.
   c. Another spectator announces ~13~. Which digit has she hidden? Explain the magician's method.
   d. Why must the hidden digit not be ~0~?
6. In Python, `n // 10` gives the quotient when `n` is divided by `10`, and `n % 10` gives the remainder. The function `somme(n)` must return the sum of the digits of the whole number `n`.

   ```python
   def somme(n):
       s = 0
       while n > 0:
           s = s + ......
           n = ......
       return s
   ```

   a. What are the values of `4518 % 10` and `4518 // 10`?
   b. Fill in the dots.
   c. Which condition, written with `somme(n)`, tells us whether `n` is a multiple of `9`?
