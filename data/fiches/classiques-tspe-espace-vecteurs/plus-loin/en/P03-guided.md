After the line segment, the square and the cube comes the **hypercube**, a “cube” in four-dimensional space. We cannot see it, but we can count its vertices, measure its diagonals and even draw it.

**Tool 1: points with four coordinates.** A point in the plane is located by two numbers, a point in space by three. By definition, a point in four-dimensional space is a list of four real numbers $(x\,;y\,;z\,;t)$. We do not place it anywhere: we calculate with its coordinates.

**Tool 2: from the segment to the hypercube.** We take all the points whose coordinates are each between ~0~ and ~1~. With one coordinate, we obtain a segment; with two, a square; with three, a cube. With four, the set obtained is, by definition, the hypercube. To describe its pieces, we say that a coordinate is **fixed** if it equals ~0~ or ~1~, and **free** if it takes every value in $[0\,;1]$.

- A **vertex** has all its coordinates fixed.
- An **edge** has one free coordinate; the others are fixed.
- A **square face** has two free coordinates; the others are fixed.
- A **cube** has three free coordinates; the others are fixed.

Examples in the hypercube: the points $(1\,;y\,;0\,;1)$, where $y$ is free, form the edge joining the vertices $(1\,;0\,;0\,;1)$ and $(1\,;1\,;0\,;1)$. The points $(x\,;0\,;z\,;1)$, where $x$ and $z$ are free, form a square face; its four vertices are $(0\,;0\,;0\,;1)$, $(1\,;0\,;0\,;1)$, $(0\,;0\,;1\,;1)$ and $(1\,;0\,;1\,;1)$.

**Tool 3: distance.** In the plane, the distance between two points is the square root of the sum of the squares of the differences between their coordinates. We keep the same definition with three or four coordinates. For example, the distance between $(1\,;0\,;2\,;-1)$ and $(3\,;1\,;0\,;-1)$ is:

$$\sqrt{2^2+1^2+(-2)^2+0^2}=\sqrt{9}=3$$

1. The square and the cube.
   a. Write down the four vertices of the square, then describe its four edges by giving, for each one, the free coordinate and the value of the other.
   b. For the cube, count the vertices, the edges and the square faces in the same way, by first choosing the free coordinates, then the values of the others.
2. The hypercube.
   a. How many vertices does it have? How many edges does it have?
   b. How many edges start from a given vertex? Use this to find the number of edges again.
3. Its faces and its cubes.
   a. How many square faces does the hypercube have? How many cubes does it contain?
   b. We add and subtract in turn: vertices, minus edges, plus square faces, minus cubes. What do we find? Also work out the number of vertices, minus the number of edges, plus the number of faces of the cube.
4. In dimension $n$, where $n$ is an integer greater than or equal to ~1~. We consider the points with $n$ coordinates, all between ~0~ and ~1~. For an integer $k$ from ~0~ to $n$, a “piece of dimension $k$” is a set of points with $k$ free coordinates and the others fixed. For $k=n$, it is the whole set.
   a. Prove that the number of pieces of dimension $k$ is $\dbinom{n}{k}\times2^{n-k}$.
   b. By giving each coordinate one of the three states “~0~”, “~1~” or “free”, find the total number of pieces. Check for $n=4$.
5. Distances. Let $O$ be the vertex whose coordinates are all zero.
   a. Work out the distance from $O$ to a vertex of the hypercube that has exactly $k$ coordinates equal to ~1~. How many such vertices are there, for each value of $k$?
   b. The **long diagonal** joins $O$ to the vertex whose coordinates are all ~1~. Work it out for the square, the cube and the hypercube. For which values of $n$ is it an integer, in dimension $n$?
6. Drawing the hypercube. In the plane, we choose a point $O$ and four vectors $\overrightarrow{OA}$, $\overrightarrow{OB}$, $\overrightarrow{OC}$ and $\overrightarrow{OD}$. The vertex $(x\,;y\,;z\,;t)$ is represented by the point $S$ such that:

   $$\overrightarrow{OS}=x\overrightarrow{OA}+y\overrightarrow{OB}+z\overrightarrow{OC}+t\overrightarrow{OD}$$

   In the figure, vertices joined by an edge have been connected. Two lines may cross somewhere other than at a vertex: that crossing exists only in the drawing.

   ```figure
   fenetre: -5 ; 5 ; -0.9 ; 8.7
   taille: grande
   description: Drawing of the hypercube: 16 vertices and 32 edges in four colours, one for each direction. Four thicker edges start from O, at the bottom, and end at A, B, C and D.
   ---
   O = point(0, 0, etiquette="bas")
   A = point(2.9, 1.2, etiquette="bas-droite")
   B = point(1.2, 2.9, etiquette="bas-droite")
   C = point(-1.2, 2.9, etiquette="bas-gauche")
   D = point(-2.9, 1.2, etiquette="bas-gauche")
   S0011 = point(-4.1, 4.1, etiquette="aucune")
   S0101 = point(-1.7, 4.1, etiquette="aucune")
   S0110 = point(0, 5.8, etiquette="aucune")
   S0111 = point(-2.9, 7, etiquette="aucune")
   S1001 = point(0, 2.4, etiquette="aucune")
   S1010 = point(1.7, 4.1, etiquette="aucune")
   S1011 = point(-1.2, 5.3, etiquette="aucune")
   S1100 = point(4.1, 4.1, etiquette="aucune")
   S1101 = point(1.2, 5.3, etiquette="aucune")
   S1110 = point(2.9, 7, etiquette="aucune")
   S1111 = point(0, 8.2, etiquette="aucune")
   segment(O, A, couleur="bleu", epaisseur=4)
   segment(D, S1001, couleur="bleu")
   segment(C, S1010, couleur="bleu")
   segment(S0011, S1011, couleur="bleu")
   segment(B, S1100, couleur="bleu")
   segment(S0101, S1101, couleur="bleu")
   segment(S0110, S1110, couleur="bleu")
   segment(S0111, S1111, couleur="bleu")
   segment(O, B, couleur="orange", epaisseur=4)
   segment(D, S0101, couleur="orange")
   segment(C, S0110, couleur="orange")
   segment(S0011, S0111, couleur="orange")
   segment(A, S1100, couleur="orange")
   segment(S1001, S1101, couleur="orange")
   segment(S1010, S1110, couleur="orange")
   segment(S1011, S1111, couleur="orange")
   segment(O, C, couleur="vert", epaisseur=4)
   segment(D, S0011, couleur="vert")
   segment(B, S0110, couleur="vert")
   segment(S0101, S0111, couleur="vert")
   segment(A, S1010, couleur="vert")
   segment(S1001, S1011, couleur="vert")
   segment(S1100, S1110, couleur="vert")
   segment(S1101, S1111, couleur="vert")
   segment(O, D, couleur="noir", epaisseur=4)
   segment(C, S0011, couleur="noir")
   segment(B, S0101, couleur="noir")
   segment(S0110, S0111, couleur="noir")
   segment(A, S1001, couleur="noir")
   segment(S1010, S1011, couleur="noir")
   segment(S1100, S1101, couleur="noir")
   segment(S1110, S1111, couleur="noir")
   ```

   a. Which vertices do the points $A$, $B$, $C$ and $D$ represent? Plot the points $M$ and $N$ representing $(1\,;0\,;1\,;0)$ and $(1\,;1\,;0\,;1)$.
   b. Two edges of the same colour are parallel and of equal length in the drawing. Why? How many are there of each colour?
