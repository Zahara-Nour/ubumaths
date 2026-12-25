There are ~13~ digits under a barcode. The last one is the **check digit**: it is used to detect reading errors.

Here is how the check digit is found. The first ~12~ digits are multiplied, from left to right, by ~1~, ~3~, ~1~, ~3~, and so on up to the twelfth. Let ~S~ be the sum of the results. The check digit is the digit that must be added to ~S~ to get a multiple of ~10~.

A code is **valid** when the total "~S~ + check digit" is a multiple of ~10~.

1. Calculating and checking.
   a. The first ~12~ digits of a code are 204713560928. Work out ~S~, then the check digit.
   b. A scanner displays the code 2047235609287. Is this code valid?
2. A missing digit. On a valid code, the fourth digit cannot be read. Let ~x~ be this digit, and write the code as 210x463052182.
   a. Show that the total "~S~ + check digit" is equal to ~68+3x~.
   b. Work out ~3x~ for each digit ~x~ from ~0~ to ~9~, and write down the last digit of the result.
   c. Deduce ~x~. Why can a missing digit in this position always be found, whatever the code?
3. A single reading error. A scanner misreads just one of the ~13~ digits. Let ~t~ be the difference "digit read − true digit". For example, if ~7~ is read as ~2~, then ~t=-5~.
   a. Explain why ~t~ is a non-zero integer between ~-9~ and ~9~.
   b. Explain why the total changes by ~t~ or by ~3t~, depending on the position of the digit.
   c. Show that neither ~t~ nor ~3t~ is a multiple of ~10~. Deduce that the error is always detected.
   d. The multiplier ~3~ is replaced by ~2~. Show that a digit ~1~ read as ~6~ can go unnoticed. Find an error that can go unnoticed with the multiplier ~5~.
4. Two swapped digits. When a valid code is typed by hand, two neighbouring digits among the first ~12~ are swapped. Call them ~a~ and ~b~, in the order of the true code, with ~a~ different from ~b~.
   a. In the code of question 1) a), the third and fourth digits are swapped. Work out the new total. Is the error detected?
   b. Show that, in every case, the total changes by ~2(a-b)~ or by ~2(b-a)~.
   c. Show that the swap goes unnoticed if and only if the gap between ~a~ and ~b~ is ~5~. Give two examples.
5. In Python, `n // 10` gives the quotient when `n` is divided by `10`, and `n % 10` gives the remainder. The function `cle(n)` must return the check digit of a ~12~-digit number `n`. It reads the digits starting from the right.

   ```python
   def cle(n):
       S = 0
       coef = 3
       while n > 0:
           S = S + coef * (n % 10)
           n = ......
           coef = 4 - coef
       return (10 - S % 10) % 10
   ```

   a. Why is `3` the first multiplier used? What is the line `coef = 4 - coef` for?
   b. Fill in the dots.
   c. The last line is replaced by `return 10 - S % 10`. What does the function then return when `S` is `120`? What is the last `% 10` for?
