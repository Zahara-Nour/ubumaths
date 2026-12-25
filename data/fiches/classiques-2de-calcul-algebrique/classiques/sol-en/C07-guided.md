The idea is to work out the volume of the cube in two ways: all at once, then piece by piece.

1.
   a. ~(3+1)^3=4^3=64~, and ~3^3+1^3=27+1=28~. The two results are different: **the cube of a sum is not the sum of the cubes**.
   b. Each plane cuts one dimension into two parts, ~a~ and ~b~. We get ~2*2*2=8~ pieces. The hidden piece is the large cube of edge ~a~, behind one slab, under another and to the left of the third.
   c. For each of the three dimensions, a piece has length ~a~ or ~b~.

      | Piece | Number | Dimensions | Volume |
      | --- | --- | --- | --- |
      | Large cube | $1$ | $a\times a\times a$ | $a^3$ |
      | Slab | $3$ | $a\times a\times b$ | $a^2b$ |
      | Bar | $3$ | $a\times b\times b$ | $ab^2$ |
      | Small cube | $1$ | $b\times b\times b$ | $b^3$ |

      We check: ~1+3+3+1=8~ pieces.

2.
   a. The volume of the cube of edge ~a+b~ is ~(a+b)^3~. It is also the sum of the volumes of the eight pieces. So:

      $$(a+b)^3=a^3+3a^2b+3ab^2+b^3$$

   b. For ~a=3~ and ~b=1~:

      $$\begin{align*} &3^3+3\times3^2\times1+3\times3\times1^2+1^3 \\ &= 27+27+9+1 \\ &= 64 \end{align*}$$

      We do find ~4^3=64~ again.

3.
   a. We know that ~(a+b)^2=a^2+2ab+b^2~ for all real numbers. So:

      $$\begin{align*} &(a+b)^3 \\ &= (a+b)(a+b)^2 \\ &= (a+b)(a^2+2ab+b^2) \\ &= a^3+2a^2b+ab^2 \\ &\ \ \ +a^2b+2ab^2+b^3 \\ &= a^3+3a^2b+3ab^2+b^3 \end{align*}$$

      **So the formula is true for all real numbers**, not only for lengths.

   b. Since the formula is true for all real numbers, we can replace ~b~ with ~-b~. Now ~(-b)^2=b^2~ and ~(-b)^3=-b^3~. So:

      $$(a-b)^3=a^3-3a^2b+3ab^2-b^3$$

4.
   a. We write ~11=10+1~ and ~101=100+1~:

      $$\begin{align*} 11^3 &= 1\,000+3\times100+3\times10+1 \\ &= 1\,331 \end{align*}$$

      $$\begin{align*} 101^3 &= 1\,000\,000+3\times10\,000 \\ &\ \ \ +3\times100+1 \\ &= 1\,030\,301 \end{align*}$$

   b. We write ~99=100-1~:

      $$\begin{align*} 99^3 &= 1\,000\,000-3\times10\,000 \\ &\ \ \ +3\times100-1 \\ &= 970\,299 \end{align*}$$

   c. With ~a=1~ and ~b=0.1~:

      $$\begin{align*} 1.1^3 &= 1+3\times0.1+3\times0.01+0.001 \\ &= 1.331 \end{align*}$$

      The volume increases by $33.1\,\%$. The term ~3a^2b=0.3~ corresponds to the three slabs: on their own, they give $30\,\%$. The bars and the small cube only add $3.1\,\%$.

      In the same way, if the edge increases by $1\,\%$, we find ~1.01^3=1.030301~: the volume increases by about $3\,\%$.

5.
   a. We use the formula from question 2), then we factorise by ~3ab~:

      $$\begin{align*} (a+b)^3-(a^3+b^3) &= 3a^2b+3ab^2 \\ &= 3ab(a+b) \end{align*}$$

   b. The student's equality is true exactly when this difference is zero, so when ~3ab(a+b)=0~. A product is zero when one of its factors is zero. The equality is true only if ~a=0~, or ~b=0~, or ~a=-b~. For example, ~a=5~ and ~b=-5~ give ~0~ on both sides. For two lengths, it is never true.

6.
   a. The number of painted faces depends on where the small cube is.

      - Three painted faces: the corners of the large cube. There are ~8~ of them.
      - Two painted faces: on each edge, we take away the two corners, and ~1~ small cube is left. The cube has ~12~ edges: there are ~12~ of them.
      - One painted face: in the centre of each face. There are ~6~ of them.
      - No painted face: inside. There is ~1~.

      The total is ~8+12+6+1=27=3^3~.

   b. Along an edge, ~n-2~ small cubes are left when we take away the two corners. In the centre of a face, a square of ~n-2~ by ~n-2~ is left. Inside, a cube with ~n-2~ small cubes along each edge is left.

      | Painted faces | Number | For $n=10$ |
      | --- | --- | --- |
      | $3$ | $8$ | $8$ |
      | $2$ | $12(n-2)$ | $96$ |
      | $1$ | $6(n-2)^2$ | $384$ |
      | $0$ | $(n-2)^3$ | $512$ |

      The total for ~n=10~ is $8+96+384+512=1\,000$, and this is indeed ~10^3~.

   c. We use the formula with ~a=n-2~ and ~b=2~:

      $$\begin{align*} n^3 &= ((n-2)+2)^3 \\ &= (n-2)^3+3(n-2)^2\times2 \\ &\ \ \ +3(n-2)\times2^2+2^3 \\ &= (n-2)^3+6(n-2)^2 \\ &\ \ \ +12(n-2)+8 \end{align*}$$

      We recognise the four numbers from question 6) b). So their total is always ~n^3~: each small cube has been counted once and only once.
