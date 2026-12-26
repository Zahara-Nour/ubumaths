The idea is to work out the volume of the cube in two ways: all at once, then piece by piece.

1.
   a. Each plane cuts one dimension into two parts, ~a~ and ~b~. We get ~2*2*2=8~ pieces:

      - ~1~ large cube of edge ~a~, of volume ~a^3~: this is the hidden piece;
      - ~3~ slabs with dimensions ~a~, ~a~ and ~b~, of volume $a^2b$ each;
      - ~3~ bars with dimensions ~a~, ~b~ and ~b~, of volume $ab^2$ each;
      - ~1~ small cube of edge ~b~, of volume ~b^3~.

      The sum of these volumes is the volume of the cube of edge ~a+b~:

      $$(a+b)^3=a^3+3a^2b+3ab^2+b^3$$

   b. Let ~a~ and ~b~ be any two real numbers:

      $$\begin{align*} &(a+b)^3 \\ &= (a+b)(a+b)^2 \\ &= (a+b)(a^2+2ab+b^2) \\ &= a^3+2a^2b+ab^2 \\ &\ \ \ +a^2b+2ab^2+b^3 \\ &= a^3+3a^2b+3ab^2+b^3 \end{align*}$$

2. We work out the difference between the two sides:

   $$\begin{align*} (a+b)^3-(a^3+b^3) &= 3a^2b+3ab^2 \\ &= 3ab(a+b) \end{align*}$$

   The student is right exactly when this difference is zero. A product is zero when one of its factors is zero. So the equality is true only if ~a=0~, or ~b=0~, or ~a=-b~. For example, it is false for ~a=3~ and ~b=1~: ~(3+1)^3=64~, but ~3^3+1^3=28~.

3.
   a. The number of painted faces depends on where the small cube is.

      - Three faces: the corners of the large cube. There are ~8~ of them.
      - Two faces: on the ~12~ edges, without the two corners. There are ~12(n-2)~ of them.
      - One face: in the centre of the ~6~ faces, a square of ~n-2~ by ~n-2~. There are ~6(n-2)^2~ of them.
      - No face: inside, a cube with ~n-2~ small cubes along each edge. There are ~(n-2)^3~ of them.

   b. We write ~n=(n-2)+2~ and use the formula from question 1) with ~a=n-2~ and ~b=2~:

      $$\begin{align*} n^3 &= ((n-2)+2)^3 \\ &= (n-2)^3+3(n-2)^2\times2 \\ &\ \ \ +3(n-2)\times2^2+2^3 \\ &= (n-2)^3+6(n-2)^2 \\ &\ \ \ +12(n-2)+8 \end{align*}$$

      The total of the four numbers is indeed ~n^3~. For ~n=10~, we find $512+384+96+8=1\,000$.

4.
   a. We use the formula from question 1) with ~a=n~ and ~b=1~:

      $$\begin{align*} (n+1)^3-n^3 &= n^3+3n^2+3n+1-n^3 \\ &= 3n^2+3n+1 \end{align*}$$

   b. We find ~1~, ~7~, ~19~ and ~37~. Their sum is ~1+7+19+37=64~. It is a cube: ~64=4^3~.
   c. By question 4) a), each number is the difference of two consecutive cubes:

      - for ~n=0~, ~1=1^3-0^3~;
      - for ~n=1~, ~7=2^3-1^3~;
      - for ~n=2~, ~19=3^3-2^3~;
      - and so on, up to ~n=9~, which gives ~10^3-9^3~.

      When we add everything up, ~1^3~ is added then taken away, so is ~2^3~, and so on up to ~9^3~. Only ~10^3-0^3~ is left. The sum is $1\,000$.
