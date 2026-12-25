There are ~13~ digits under a barcode. The last one is the **check digit**: it is used to detect reading errors.

Here is how the check digit is found. The first ~12~ digits are multiplied, from left to right, by ~1~, ~3~, ~1~, ~3~, and so on up to the twelfth. Let ~S~ be the sum of the results. The check digit is the digit that must be added to ~S~ to get a multiple of ~10~.

A code is **valid** when the total "~S~ + check digit" is a multiple of ~10~.

1. The first ~12~ digits of a code are 204713560928. Work out its check digit.
2. On a valid code, the fourth digit cannot be read. Let ~x~ be this digit, and write the code as 210x463052182. Find ~x~. Explain why a missing digit in this position can always be found, whatever the code.
3. A scanner misreads just one of the ~13~ digits of a valid code.
   a. Prove that the error is always detected. You may call ~t~ the difference "digit read − true digit".
   b. Is this still true if the multiplier ~3~ is replaced by ~2~?
4. When a valid code is typed by hand, two different neighbouring digits among the first ~12~ are swapped. Call them ~a~ and ~b~, in the order of the true code. By how much does the total change? Which swaps go unnoticed?
