The idea is to show that $O$, $I$ and $J$ are aligned, then that $P$, $I$ and $J$ are aligned too.

1.
   a. We write $\overrightarrow{DC}$ in two ways, going through $O$:

      $$\begin{align*} \overrightarrow{DC} &= \overrightarrow{OC}-\overrightarrow{OD}=n\overrightarrow{OB}-m\overrightarrow{OA} \\ \overrightarrow{DC} &= k\overrightarrow{AB}=k\overrightarrow{OB}-k\overrightarrow{OA} \end{align*}$$

      So $(n-k)\overrightarrow{OB}=(m-k)\overrightarrow{OA}$. The point $O$ is not on $(AB)$, so $\overrightarrow{OA}$ and $\overrightarrow{OB}$ are not collinear. From the tool, ~n-k=0~ and ~m-k=0~, so ~m=n=k~. **We do have $\overrightarrow{OD}=k\overrightarrow{OA}$ and $\overrightarrow{OC}=k\overrightarrow{OB}$.**

   b. Since $I$ is the midpoint of $[AB]$, we have $\overrightarrow{IA}+\overrightarrow{IB}=\vec{0}$:

      $$\begin{align*} \overrightarrow{OA}+\overrightarrow{OB} &= \overrightarrow{OI}+\overrightarrow{IA}+\overrightarrow{OI}+\overrightarrow{IB} \\ &= 2\overrightarrow{OI} \end{align*}$$

      In the same way, $\overrightarrow{OC}+\overrightarrow{OD}=2\overrightarrow{OJ}$, because $J$ is the midpoint of $[CD]$. So:

      $$\begin{align*} 2\overrightarrow{OJ} &= k\overrightarrow{OB}+k\overrightarrow{OA} \\ &= 2k\overrightarrow{OI} \end{align*}$$

      We get $\overrightarrow{OJ}=k\overrightarrow{OI}$. **The points $O$, $I$ and $J$ are aligned.**

2. We let $\overrightarrow{PC}=r\overrightarrow{PA}$ and $\overrightarrow{PD}=s\overrightarrow{PB}$, because $P$ is on both diagonals. Then:

   $$\begin{align*} \overrightarrow{DC} &= \overrightarrow{PC}-\overrightarrow{PD}=r\overrightarrow{PA}-s\overrightarrow{PB} \\ \overrightarrow{DC} &= k\overrightarrow{AB}=k\overrightarrow{PB}-k\overrightarrow{PA} \end{align*}$$

   So $(r+k)\overrightarrow{PA}=(s+k)\overrightarrow{PB}$. The point $P$ is not on $(AB)$, so $\overrightarrow{PA}$ and $\overrightarrow{PB}$ are not collinear. From the tool, ~r=-k~ and ~s=-k~.

   As in question 1), $\overrightarrow{PA}+\overrightarrow{PB}=2\overrightarrow{PI}$ and $\overrightarrow{PC}+\overrightarrow{PD}=2\overrightarrow{PJ}$. We deduce that $2\overrightarrow{PJ}=-2k\overrightarrow{PI}$, so $\overrightarrow{PJ}=-k\overrightarrow{PI}$. **The points $P$, $I$ and $J$ are aligned.**

   The points $I$ and $J$ are different, because they are on two distinct parallel lines. So $O$ and $P$ are both on the line $(IJ)$. **The four points $O$, $I$, $P$ and $J$ are aligned.**

3. In a parallelogram, $\overrightarrow{DC}=\overrightarrow{AB}$, so ~k=1~. The lines $(AD)$ and $(BC)$ are parallel: **the point $O$ no longer exists**. Question 2) still holds and gives $\overrightarrow{PJ}=-\overrightarrow{PI}$. **The point $P$ is the midpoint of $[IJ]$.**

4. **Construction.** We choose a point $O$ such that $d$ passes between $O$ and the line $(AB)$. The lines $(OA)$ and $(OB)$ meet $d$ at $D$ and $C$. The lines $(AC)$ and $(BD)$ meet at $P$. **The line $(OP)$ meets $[AB]$ at its midpoint $I$.**

   ```figure
   fenetre: -1 ; 11 ; -1 ; 9
   taille: moyenne
   description: The segment AB and the line d, in grey. The lines OA and OB, in blue, meet d at D and C. The lines AC and BD, in orange, meet at P. The line OP, in red, meets AB at its midpoint I.
   ---
   segment(point(-1, 4, visible=faux), point(11, 4, visible=faux), couleur="gris", epaisseur=2)
   segment(point(0, 0, visible=faux), point(10, 0, visible=faux), couleur="gris", epaisseur=3)
   segment(point(4, 8, visible=faux), point(0, 0, visible=faux), couleur="bleu")
   segment(point(4, 8, visible=faux), point(10, 0, visible=faux), couleur="bleu")
   segment(point(0, 0, visible=faux), point(7, 4, visible=faux), couleur="orange")
   segment(point(10, 0, visible=faux), point(2, 4, visible=faux), couleur="orange")
   segment(point(4, 8, visible=faux), point(5, 0, visible=faux), couleur="rouge", epaisseur=2)
   A = point(0, 0, couleur="noir", etiquette="bas-gauche")
   B = point(10, 0, couleur="noir", etiquette="bas-droite")
   O = point(4, 8, couleur="noir", etiquette="haut")
   D = point(2, 4, couleur="noir", etiquette="haut-gauche")
   C = point(7, 4, couleur="noir", etiquette="haut-droite")
   P = point(4.667, 2.667, couleur="noir", etiquette="aucune")
   texte(5.2, 3.5, "P")
   I = point(5, 0, couleur="rouge", etiquette="bas")
   texte(10.4, 4.5, "d")
   ```

   **Justification.** The points $C$ and $D$ are on $d$, so $(CD)$ is parallel to $(AB)$. Since $d$ passes between $O$ and $(AB)$, the length $CD$ is smaller than $AB$: $ABCD$ is a trapezium. Its sides $(AD)$ and $(BC)$ meet at $O$, and its diagonals at $P$. By the theorem, the midpoint of $[AB]$ is on $(OP)$. **So it is the point where $(OP)$ meets $[AB]$.** We have only drawn lines through two points: the ruler is enough.
