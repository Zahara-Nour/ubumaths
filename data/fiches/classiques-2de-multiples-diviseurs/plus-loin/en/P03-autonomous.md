According to the historian Suetonius, Julius Caesar wrote his secret messages by shifting each letter three places along the alphabet: A becomes D, B becomes E, and so on. To read such a message, we only have to try the ~25~ possible shifts. Here we study a method that is harder to guess.

**Numbering the letters.** Each letter has a number, from ~0~ for A to ~25~ for Z. In the table, we add the number at the start of the row and the one at the top of the column. *Example.* R is in row ~12~, in column ~+5~: its number is ~12+5=17~.

| | $+0$ | $+1$ | $+2$ | $+3$ | $+4$ | $+5$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0$ | A | B | C | D | E | F |
| $6$ | G | H | I | J | K | L |
| $12$ | M | N | O | P | Q | R |
| $18$ | S | T | U | V | W | X |
| $24$ | Y | Z | | | | |

**A new tool: congruence.** Two integers ~x~ and ~y~ are **congruent modulo ~26~** when ~x-y~ is a multiple of ~26~. We write $x\equiv y\ [26]$. *Examples.* $60\equiv8\ [26]$, because $60-8=52=2\times26$. Similarly $-1\equiv25\ [26]$, because ~-1-25=-26~. Every natural number is congruent to its remainder when divided by ~26~.

We can link two congruences: if $x\equiv y\ [26]$ and $y\equiv z\ [26]$, then $x\equiv z\ [26]$, because ~x-z=(x-y)+(y-z)~ is the sum of two multiples of ~26~. We can also add the same integer ~k~ to both sides: if $x\equiv y\ [26]$, then $x+k\equiv y+k\ [26]$, because the difference does not change.

**The affine cipher.** We choose a **key**, made of two integers ~a~ and ~b~ between ~0~ and ~25~. The letter with number ~x~ is replaced by the one whose number ~y~ is the remainder when ~ax+b~ is divided by ~26~. So $y\equiv ax+b\ [26]$. *Example.* With ~a=3~ and ~b=1~, the letter K, with number ~10~, gives $3\times10+1=31\equiv5\ [26]$: K becomes F.

**The inverse of a number.** An integer ~c~ is an **inverse** of ~a~ modulo ~26~ when $ac\equiv1\ [26]$. *Example.* $3\times9=27\equiv1\ [26]$, so ~9~ is an inverse of ~3~, and ~3~ is an inverse of ~9~. Multiplying by ~9~ undoes a multiplication by ~3~.

1. Let ~k~ be an integer. Prove that, if $x\equiv y\ [26]$, then $kx\equiv ky\ [26]$. Then encrypt the word MATHS with the key ~a=5~ and ~b=8~.
2. A key is good if two different letters are always encrypted as two different letters.
   a. Prove that a key where ~a~ is even is bad, by comparing the letters A and N. Prove that a key where ~a=13~ is bad too.
   b. Prove that, if ~a~ has an inverse modulo ~26~, then the key is good.
   c. Work out $5\times21$, $7\times15$, $11\times19$, $17\times23$ and $25\times25$. Deduce all the good values of ~a~, then the number of good keys. How many of them really change the message?
3. For the key ~a=5~ and ~b=8~, express ~x~ in terms of ~y~ using a congruence. Decrypt the word found in question 1) to check.
4. We intercept a long message in French, encrypted with an unknown good key. By studying the most frequent letters, we suppose that E has become C and that A has become I. Find the key.
