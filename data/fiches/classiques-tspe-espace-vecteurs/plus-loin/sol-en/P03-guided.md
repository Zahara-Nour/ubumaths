We replace sight by a code: for each piece, we choose which coordinates are free, then we fix the others at ~0~ or ~1~.

1.
   a. The vertices of the square are $(0\,;0)$, $(1\,;0)$, $(0\,;1)$ and $(1\,;1)$. Its four edges are:

      - first coordinate free, second equal to ~0~ or ~1~: two edges;
      - second coordinate free, first equal to ~0~ or ~1~: two edges.

   b. We count in the same way for the cube, which has three coordinates.

      - Vertices: each coordinate equals ~0~ or ~1~, so there are $2^3=8$.
      - Edges: ~3~ choices for the free coordinate, then $2^2$ choices for the other two, so $3\times2^2=12$.
      - Faces: ~3~ choices for the two free coordinates (this amounts to choosing the fixed one), then ~2~ choices for the last one, so $3\times2=6$.

      We do find **~8~ vertices, ~12~ edges and ~6~ faces**.

2.
   a. Each of the four coordinates of a vertex equals ~0~ or ~1~: there are $2^4=16$ vertices.

      For an edge, there are ~4~ choices for the free coordinate, then $2^3$ choices for the other three, so $4\times2^3=32$. The hypercube has **~16~ vertices and ~32~ edges**.

   b. Starting from a vertex, we obtain an edge by freeing one of its four coordinates: **~4~ edges** start from each vertex. With ~16~ vertices, this gives $16\times4=64$ starts. Each edge has two endpoints, so it is counted twice: there are $\dfrac{64}{2}=32$ edges. This is indeed the same number.

3.
   a. For a square face, we choose ~2~ free coordinates out of ~4~, then the values of the other two:

      $$\dbinom{4}{2}\times2^2=6\times4=24$$

      For a cube, we choose ~3~ free coordinates out of ~4~, then the value of the last one:

      $$\dbinom{4}{3}\times2=4\times2=8$$

      The hypercube has **~24~ square faces** and contains **~8~ cubes**.

   b. For the hypercube, we find ~16-32+24-8=0~. For the cube, we find ~8-12+6=2~.

4.
   a. There are $\dbinom{n}{k}$ ways of choosing the $k$ free coordinates out of the $n$. The $n-k$ others each equal ~0~ or ~1~, which gives $2^{n-k}$ choices. By the multiplication principle, there are **$\dbinom{n}{k}\times2^{n-k}$ pieces of dimension $k$**.

   b. A piece is described by the list of the states of its $n$ coordinates, with ~3~ possible states for each: it is an $n$-tuple of elements of a set with three elements. So there are **$3^n$ pieces altogether**.

      For $n=4$, we add the vertices, the edges, the square faces, the cubes and the hypercube itself: ~16+32+24+8+1=81~, and $3^4=81$.

5.
   a. We work out the distance with the differences between coordinates: $k$ of them equal ~1~ and the others equal ~0~. The sum of the squares is $k$: the distance is **$\sqrt{k}$**.

      To obtain such a vertex, we choose the $k$ coordinates equal to ~1~ out of the ~4~: there are $\dbinom{4}{k}$ of them.

      | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | distance | $0$ | $1$ | $\sqrt{2}$ | $\sqrt{3}$ | $2$ |
      | vertices | $1$ | $4$ | $6$ | $4$ | $1$ |

      We do find ~1+4+6+4+1=16~ vertices.

   b. In dimension $n$, all the differences equal ~1~: the long diagonal has length $\sqrt{n}$. This is $\sqrt{2}$ for the square, $\sqrt{3}$ for the cube and $\sqrt{4}=2$ for the hypercube, exactly **twice the edge**.

      It is an integer if and only if $n$ is **the square of an integer**: ~1~, ~4~, ~9~, ~16~…

6.
   a. For $(1\,;0\,;0\,;0)$, we obtain $\overrightarrow{OS}=\overrightarrow{OA}$: the point $A$ represents $(1\,;0\,;0\,;0)$. In the same way, $B$ represents $(0\,;1\,;0\,;0)$, $C$ represents $(0\,;0\,;1\,;0)$ and $D$ represents $(0\,;0\,;0\,;1)$.

      The point $M$ is given by $\overrightarrow{OM}=\overrightarrow{OA}+\overrightarrow{OC}$: we go from $O$ to $A$, then follow an edge parallel to $(OC)$, of the same colour.

      The point $N$ is given by $\overrightarrow{ON}=\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OD}$: we follow one edge in each of the three colours of $[OA]$, $[OB]$ and $[OD]$.

      ```figure
      fenetre: -5 ; 5 ; -0.9 ; 8.7
      taille: grande
      description: Drawing of the hypercube: 16 vertices and 32 edges in four colours, one for each direction. Four thicker edges start from O, at the bottom, and end at A, B, C and D. The points M and N are marked.
      ---
      O = point(0, 0, etiquette="bas")
      A = point(2.9, 1.2, etiquette="bas-droite")
      B = point(1.2, 2.9, etiquette="bas-droite")
      C = point(-1.2, 2.9, etiquette="bas-gauche")
      D = point(-2.9, 1.2, etiquette="bas-gauche")
      M = point(1.7, 4.1, etiquette="droite", couleur="rouge")
      N = point(1.2, 5.3, etiquette="haut-droite", couleur="rouge")
      S0011 = point(-4.1, 4.1, etiquette="aucune")
      S0101 = point(-1.7, 4.1, etiquette="aucune")
      S0110 = point(0, 5.8, etiquette="aucune")
      S0111 = point(-2.9, 7, etiquette="aucune")
      S1001 = point(0, 2.4, etiquette="aucune")
      S1011 = point(-1.2, 5.3, etiquette="aucune")
      S1100 = point(4.1, 4.1, etiquette="aucune")
      S1110 = point(2.9, 7, etiquette="aucune")
      S1111 = point(0, 8.2, etiquette="aucune")
      segment(O, A, couleur="bleu", epaisseur=4)
      segment(D, S1001, couleur="bleu")
      segment(C, M, couleur="bleu")
      segment(S0011, S1011, couleur="bleu")
      segment(B, S1100, couleur="bleu")
      segment(S0101, N, couleur="bleu")
      segment(S0110, S1110, couleur="bleu")
      segment(S0111, S1111, couleur="bleu")
      segment(O, B, couleur="orange", epaisseur=4)
      segment(D, S0101, couleur="orange")
      segment(C, S0110, couleur="orange")
      segment(S0011, S0111, couleur="orange")
      segment(A, S1100, couleur="orange")
      segment(S1001, N, couleur="orange")
      segment(M, S1110, couleur="orange")
      segment(S1011, S1111, couleur="orange")
      segment(O, C, couleur="vert", epaisseur=4)
      segment(D, S0011, couleur="vert")
      segment(B, S0110, couleur="vert")
      segment(S0101, S0111, couleur="vert")
      segment(A, M, couleur="vert")
      segment(S1001, S1011, couleur="vert")
      segment(S1100, S1110, couleur="vert")
      segment(N, S1111, couleur="vert")
      segment(O, D, couleur="noir", epaisseur=4)
      segment(C, S0011, couleur="noir")
      segment(B, S0101, couleur="noir")
      segment(S0110, S0111, couleur="noir")
      segment(A, S1001, couleur="noir")
      segment(M, S1011, couleur="noir")
      segment(S1100, N, couleur="noir")
      segment(S1110, S1111, couleur="noir")
      ```

   b. The two endpoints of an edge have three equal coordinates; the fourth goes from ~0~ to ~1~. If it is the first one, let $S$ and $S'$ be the points representing $(0\,;y\,;z\,;t)$ and $(1\,;y\,;z\,;t)$. When we subtract, all that remains is:

      $$\overrightarrow{SS'}=\overrightarrow{OS'}-\overrightarrow{OS}=\overrightarrow{OA}$$

      This vector does not depend on $y$, $z$ or $t$: all the edges whose first coordinate is free are represented by the same vector $\overrightarrow{OA}$. In the same way, the others are represented by $\overrightarrow{OB}$, $\overrightarrow{OC}$ or $\overrightarrow{OD}$, depending on the free coordinate. **So two edges of the same colour are parallel and of equal length.**

      Once the free coordinate has been chosen, there remain $2^3=8$ choices for the others: there are **~8~ edges of each colour**, and $4\times8=32$.
