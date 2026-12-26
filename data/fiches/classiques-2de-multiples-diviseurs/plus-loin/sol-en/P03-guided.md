Encrypting means calculating with numbers and keeping only the remainder after division by ~26~. Decrypting means undoing this calculation, which is not always possible.

1. Since $x\equiv y\ [26]$, there is an integer ~n~ such that ~x-y=26n~.
   a. We have ~(x+k)-(y+k)=x-y=26n~: this is a multiple of ~26~, so $x+k\equiv y+k\ [26]$.

   b. We have ~kx-ky=k(x-y)=26kn~. Since ~kn~ is an integer, this is a multiple of ~26~, so $kx\equiv ky\ [26]$.

2.
   a. We add ~3~ to each number:

      | Letter | M | A | T | H | S |
      | --- | --- | --- | --- | --- | --- |
      | $x$ | $12$ | $0$ | $19$ | $7$ | $18$ |
      | $y$ | $15$ | $3$ | $22$ | $10$ | $21$ |
      | Encrypted | P | D | W | K | V |

      MATHS becomes **PDWKV**.

   b. We have $y\equiv x+3\ [26]$. We add ~23~ to both sides, using question 1) a): $y+23\equiv x+26\ [26]$. Now $x+26\equiv x\ [26]$, so $x\equiv y+23\ [26]$. Moving forward ~23~ places is the same as moving back ~3~ places.

      For example, O has number ~14~, and $14+23=37\equiv11\ [26]$: this is L. In the same way, D becomes A and F becomes C. Carrying on, we read LACLEESTCACHEE, that is **« la clé est cachée »**, "the key is hidden".

   c. Only the remainder of the shift after division by ~26~ matters. The shift ~0~ changes nothing, so there are **~25~ useful shifts**, from ~1~ to ~25~.

      We only have to **try them all** and keep the one that gives a readable text. So the Caesar cipher is very easy to break.

3.
   a. We work out ~5x+8~, then its remainder:

      | Letter | M | A | T | H | S |
      | --- | --- | --- | --- | --- | --- |
      | $x$ | $12$ | $0$ | $19$ | $7$ | $18$ |
      | $5x+8$ | $68$ | $8$ | $103$ | $43$ | $98$ |
      | $y$ | $16$ | $8$ | $25$ | $17$ | $20$ |
      | Encrypted | Q | I | Z | R | U |

      For example, $68=2\times26+16$ and $103=3\times26+25$. MATHS becomes **QIZRU**.

   b. For A, ~x=0~ and $4\times0+1=1$: A becomes B. For N, ~x=13~ and $4\times13+1=53=2\times26+1$: N becomes B too.

      Someone who receives the letter B cannot tell whether to read A or N: **the message cannot be decrypted**.

   c. A, with number ~0~, is encrypted as ~b~. N, with number ~13~, gives ~13a+b~. If ~a~ is even, there is an integer ~n~ such that ~a=2n~, so ~13a=26n~ is a multiple of ~26~: $13a+b\equiv b\ [26]$. **A and N are encrypted as the same letter.**

      For ~a=13~, the letter C, with number ~2~, gives $13\times2+b=26+b\equiv b\ [26]$. **A and C are encrypted as the same letter.**

4.
   a. We have $5\times21=105=4\times26+1$, so $5\times21\equiv1\ [26]$: ~21~ is an inverse of ~5~.

      We start from $y\equiv5x+8\ [26]$. We add ~-8~ to both sides: $y-8\equiv5x\ [26]$. We multiply by ~21~, using question 1) b): $21(y-8)\equiv105x\ [26]$. Finally, $105\equiv1\ [26]$, so $105x\equiv x\ [26]$. We get **$x\equiv21(y-8)\ [26]$**.

   b. We work out ~21(y-8)~, then its remainder:

      | Letter | Q | I | Z | R | U |
      | --- | --- | --- | --- | --- | --- |
      | $y$ | $16$ | $8$ | $25$ | $17$ | $20$ |
      | $21(y-8)$ | $168$ | $0$ | $357$ | $189$ | $252$ |
      | $x$ | $12$ | $0$ | $19$ | $7$ | $18$ |
      | Decrypted | M | A | T | H | S |

      For example, $168=6\times26+12$ and $357=13\times26+19$. We do get **MATHS** back.

   c. We suppose that two letters, with numbers ~x~ and ~z~, are encrypted as the same letter, and we show that they are the same letter. We have:

      $$ax+b\equiv az+b\ [26]$$

      We add ~-b~ to both sides: $ax\equiv az\ [26]$. We multiply by ~c~: $acx\equiv acz\ [26]$. Since $ac\equiv1\ [26]$, we get $x\equiv z\ [26]$.

      So ~x-z~ is a multiple of ~26~. But ~x~ and ~z~ are between ~0~ and ~25~, so ~x-z~ is between ~-25~ and ~25~. The only possible multiple of ~26~ is ~0~: ~x=z~.

      So two different letters cannot give the same letter: **they are encrypted as two different letters**.

5.
   a. We work out:

      $$\begin{align*} 7\times15 &= 105=4\times26+1 \\ 11\times19 &= 209=8\times26+1 \\ 17\times23 &= 391=15\times26+1 \\ 25\times25 &= 625=24\times26+1 \end{align*}$$

      All these products are congruent to ~1~. Also, $1\times1=1$, $3\times9\equiv1\ [26]$ and $5\times21\equiv1\ [26]$. An inverse can be read both ways:

      | $a$ | $1$ | $3$ | $5$ | $7$ | $9$ | $11$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | inverse | $1$ | $9$ | $21$ | $15$ | $3$ | $19$ |

      | $a$ | $15$ | $17$ | $19$ | $21$ | $23$ | $25$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | inverse | $7$ | $23$ | $11$ | $5$ | $17$ | $25$ |

   b. By question 3) c), the even numbers and ~13~ do not work. By question 4) c), the numbers that have an inverse work. The table contains all the odd numbers from ~1~ to ~25~ other than ~13~: these are **the ~12~ good values of ~a~**.

      For each of them, there are ~26~ possible values of ~b~, from ~0~ to ~25~. So there are $12\times26=312$ **good keys**.

      A key changes nothing if each letter is encrypted as itself. For A, we need ~b=0~. For B, we then need ~a=1~. Only this key changes nothing: **~311~ keys really change the message**.

6.
   a. We get the number of a letter by subtracting ~65~, since `ord("A")` gives ~65~. We then work out the remainder of ~ax+b~:

      ```python
      def chiffre(x, a, b):
          return (a * x + b) % 26

      def code_mot(mot, a, b):
          resultat = ""
          for lettre in mot:
              x = ord(lettre) - 65
              y = chiffre(x, a, b)
              resultat = resultat + chr(y + 65)
          return resultat
      ```

      `code_mot("MATHS", 5, 8)` returns `"QIZRU"`, as in question 3) a).

   b. A, with number ~0~, has become I, with number ~8~: $a\times0+b\equiv8\ [26]$, so **~b=8~**.

      E, with number ~4~, has become C, with number ~2~: $4a+8\equiv2\ [26]$. We add ~-8~ to both sides: $4a\equiv-6\ [26]$. Now $-6\equiv20\ [26]$, so $4a\equiv20\ [26]$.

      We work out the remainder of ~4a~ for the ~12~ good values of ~a~:

      | $a$ | $1$ | $3$ | $5$ | $7$ | $9$ | $11$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | remainder of $4a$ | $4$ | $12$ | $20$ | $2$ | $10$ | $18$ |

      | $a$ | $15$ | $17$ | $19$ | $21$ | $23$ | $25$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | remainder of $4a$ | $8$ | $16$ | $24$ | $6$ | $14$ | $22$ |

      Only ~a=5~ gives ~20~. **The key is ~a=5~ and ~b=8~.** So guessing two letters is enough to break this cipher. If the text obtained made no sense, we would try another guess for the two letters.
