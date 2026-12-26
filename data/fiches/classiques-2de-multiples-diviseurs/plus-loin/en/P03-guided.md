According to the historian Suetonius, Julius Caesar wrote his secret messages by shifting each letter three places along the alphabet. We study this method, then another one that is harder to guess.

**Numbering the letters.** Each letter has a number, from ~0~ for A to ~25~ for Z. In the table, we add the number at the start of the row and the one at the top of the column. *Example.* R is in row ~12~, in column ~+5~: its number is ~12+5=17~.

| | $+0$ | $+1$ | $+2$ | $+3$ | $+4$ | $+5$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0$ | A | B | C | D | E | F |
| $6$ | G | H | I | J | K | L |
| $12$ | M | N | O | P | Q | R |
| $18$ | S | T | U | V | W | X |
| $24$ | Y | Z | | | | |

**A new tool: congruence.** Two integers ~x~ and ~y~ are **congruent modulo ~26~** when ~x-y~ is a multiple of ~26~. We write $x\equiv y\ [26]$. *Examples.* $60\equiv8\ [26]$, because $60-8=52=2\times26$. Similarly $-1\equiv25\ [26]$, because ~-1-25=-26~. Every natural number is congruent to its remainder when divided by ~26~. If $x\equiv y\ [26]$ and $y\equiv z\ [26]$, then $x\equiv z\ [26]$, because ~x-z=(x-y)+(y-z)~ is the sum of two multiples of ~26~.

1. Two rules for calculating. Let ~k~ be an integer. Suppose that $x\equiv y\ [26]$.
   a. Prove that $x+k\equiv y+k\ [26]$.
   b. Prove that $kx\equiv ky\ [26]$.
2. The Caesar cipher. The letter with number ~x~ is replaced by the letter whose number ~y~ is the remainder when ~x+3~ is divided by ~26~. *Example.* Y has number ~24~, and $24+3=27\equiv1\ [26]$: Y becomes B.
   a. Encrypt the word MATHS.
   b. Show that $x\equiv y+23\ [26]$. Decrypt the message ODFOHHVWFDFKHH, which was written in French.
   c. We replace ~3~ by another shift, which is unknown. How many shifts really change the message? How can we recover the message without knowing the shift?
3. The affine cipher. We choose a **key**, made of two integers ~a~ and ~b~ between ~0~ and ~25~. The letter with number ~x~ is replaced by the one whose number ~y~ is the remainder when ~ax+b~ is divided by ~26~. So $y\equiv ax+b\ [26]$. *Example.* With ~a=3~ and ~b=1~, the letter K, with number ~10~, gives $3\times10+1=31\equiv5\ [26]$: K becomes F.
   a. Encrypt the word MATHS with the key ~a=5~ and ~b=8~.
   b. With the key ~a=4~ and ~b=1~, encrypt the letters A and N. Why is this a bad key?
   c. Show that A and N are always encrypted as the same letter when ~a~ is even. Show that, for ~a=13~, the letters A and C are encrypted as the same letter.
4. Decrypting. An integer ~c~ is an **inverse** of ~a~ modulo ~26~ when $ac\equiv1\ [26]$. *Example.* $3\times9=27\equiv1\ [26]$, so ~9~ is an inverse of ~3~, and ~3~ is an inverse of ~9~. Multiplying by ~9~ undoes a multiplication by ~3~.
   a. Check that ~21~ is an inverse of ~5~. For the key ~a=5~ and ~b=8~, deduce that $x\equiv21(y-8)\ [26]$.
   b. Decrypt the word found in question 3) a), and check that you get MATHS back.
   c. Suppose that ~a~ has an inverse ~c~. Prove that two different letters are always encrypted as two different letters.
5. Counting the good keys. A key is good if two different letters are always encrypted as two different letters.
   a. Work out $7\times15$, $11\times19$, $17\times23$ and $25\times25$, then complete the table of inverses.

      | $a$ | $1$ | $3$ | $5$ | $7$ | $9$ | $11$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | inverse | $\ldots$ | $9$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

      | $a$ | $15$ | $17$ | $19$ | $21$ | $23$ | $25$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | inverse | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ | $\ldots$ |

   b. What are all the good values of ~a~? How many good keys are there? How many of them really change the message?
6. Programming and breaking the cipher.
   a. In Python, `n % 26` gives the remainder when `n` is divided by ~26~. The instruction `ord("A")` gives ~65~, `ord("B")` gives ~66~, and so on; `chr(65)` gives `"A"`, `chr(66)` gives `"B"`. The loop `for lettre in mot` takes the letters of the word one by one, from left to right (in French, *lettre* means letter and *mot* means word). The sign `+` joins two pieces of text together. Fill in the dots, then check with `code_mot("MATHS", 5, 8)`.

      ```python
      def chiffre(x, a, b):
          return ..................

      def code_mot(mot, a, b):
          resultat = ""
          for lettre in mot:
              x = ord(lettre) - ......
              y = ..................
              resultat = resultat + chr(y + 65)
          return resultat
      ```

   b. We intercept a long message in French, encrypted with an unknown good key. By studying the most frequent letters, we suppose that E has become C and that A has become I. Find ~b~, then show that $4a\equiv20\ [26]$. Find the key by trying all the good values of ~a~.
