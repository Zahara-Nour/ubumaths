We replace sight by a code: for each piece, we choose which coordinates are free, then we fix the others at ~0~ or ~1~.

1. **The cube**, with three coordinates.

   - Vertices: each coordinate equals ~0~ or ~1~, so there are $2^3=8$.
   - Edges: ~3~ choices for the free coordinate, then $2^2$ choices for the other two, so $3\times2^2=12$.
   - Faces: ~3~ choices for the two free coordinates (this amounts to choosing the fixed one), then ~2~ choices for the last one, so $3\times2=6$.

   **The hypercube**, with four coordinates.

   - Vertices: $2^4=16$.
   - Edges: ~4~ choices for the free coordinate, then $2^3$ choices for the others, so $4\times2^3=32$.
   - Square faces: ~2~ free coordinates out of ~4~, then $2^2$ choices for the others, so $\dbinom{4}{2}\times2^2=6\times4=24$.
   - Cubes: ~3~ free coordinates out of ~4~, then ~2~ choices for the last one, so $\dbinom{4}{3}\times2=4\times2=8$.

   So the hypercube has **~16~ vertices, ~32~ edges, ~24~ square faces and ~8~ cubes**.

2. There are $\dbinom{n}{k}$ ways of choosing the $k$ free coordinates out of the $n$. The $n-k$ others each equal ~0~ or ~1~, which gives $2^{n-k}$ choices. By the multiplication principle, there are **$\dbinom{n}{k}\times2^{n-k}$ pieces of dimension $k$**.

   For the total, we could add these numbers for $k$ from ~0~ to $n$. There is a simpler way: a piece is described by the state of each of its $n$ coordinates, “~0~”, “~1~” or “free”. It is an $n$-tuple of elements of a set with three elements: there are **$3^n$ pieces altogether**.

   For $n=4$, we add the vertices, the edges, the square faces, the cubes and the hypercube itself: ~16+32+24+8+1=81~, and $3^4=81$.

3. Consider a vertex with exactly $k$ coordinates equal to ~1~. The differences between its coordinates and those of $O$ equal ~1~ for $k$ of them, and ~0~ for the others. The sum of their squares is $k$: the distance is $\sqrt{k}$.

   To obtain such a vertex, we choose the $k$ coordinates equal to ~1~ out of the ~4~: there are $\dbinom{4}{k}$ of them.

   | $k$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- |
   | distance | $1$ | $\sqrt{2}$ | $\sqrt{3}$ | $2$ |
   | vertices | $4$ | $6$ | $4$ | $1$ |

   We do find the ~15~ vertices other than $O$: ~4+6+4+1=15~.

   In dimension $n$, all the differences equal ~1~: the long diagonal has length $\sqrt{n}$. It is an integer if and only if $n$ is **the square of an integer**: ~1~, ~4~, ~9~, ~16~… So the hypercube is the first case after the segment: its long diagonal has length ~2~, exactly twice its edge.

4. The point $A$ represents $(1\,;0\,;0\,;0)$, the point $B$ represents $(0\,;1\,;0\,;0)$, and so on. The point $M$ is given by $\overrightarrow{OM}=\overrightarrow{OA}+\overrightarrow{OC}$: we go from $O$ to $A$, then follow an edge parallel to $(OC)$, of the same colour. The point $N$ is given by $\overrightarrow{ON}=\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OD}$: we follow one edge in each of the three colours of $[OA]$, $[OB]$ and $[OD]$.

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

   The two endpoints of an edge have three equal coordinates; the fourth goes from ~0~ to ~1~. If it is the first one, let $S$ and $S'$ be the points representing $(0\,;y\,;z\,;t)$ and $(1\,;y\,;z\,;t)$. When we subtract, all that remains is:

   $$\overrightarrow{SS'}=\overrightarrow{OS'}-\overrightarrow{OS}=\overrightarrow{OA}$$

   This vector does not depend on $y$, $z$ or $t$: all the edges whose first coordinate is free are represented by the same vector $\overrightarrow{OA}$. In the same way, the others are represented by $\overrightarrow{OB}$, $\overrightarrow{OC}$ or $\overrightarrow{OD}$, depending on the free coordinate. **So two edges of the same colour are parallel and of equal length.**

   Once the free coordinate has been chosen, there remain $2^3=8$ choices for the others: there are **~8~ edges of each colour**, and $4\times8=32$.
