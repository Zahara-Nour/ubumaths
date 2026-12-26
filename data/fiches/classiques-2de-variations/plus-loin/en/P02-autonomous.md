Legend has it that Dido, on reaching the seashore, was granted as much land as she could enclose with an ox hide. She cut the hide into thin strips and laid them end to end.

Here, the hide is replaced by a rope ~100~ m long, and the shore is a straight line. The rope starts at the shore and comes back to it. Together with the shore, it encloses a piece of land. The shore needs no rope. Which outline gives the largest area?

1. Three pieces of land.
   a. The land is a rectangle with one side on the shore. Find the rectangle with the largest area and prove your result. *Hint.* Let ~x~ be the length of the sides perpendicular to the shore, then look for the maximum with a table of values before proving it.
   b. The land is a triangle ~AMB~, with ~A~ and ~B~ on the shore. The lengths ~MA~ and ~MB~ are fixed, but the angle ~AMB~ can change. Prove that the area is the largest when this angle is a right angle. *Hint.* Let ~K~ be the foot of the height from ~B~, on the line $(AM)$. Compare ~BK~ and ~MB~. Work out this maximum area for ~MA=MB=50~.
   c. The land is a half-disc. Work out its area to the nearest square metre. Compare the three pieces of land. What conjecture can we make?
2. Steiner's argument.

   **A new tool: improving a piece of land that is not perfect.** The idea is due to Jakob Steiner, a Swiss mathematician of the 19th century.

   *No dents.* A piece of land has **no dents** if the segment joining any two of its points always stays inside it. A disc and a rectangle have no dents; a star has dents. A piece of land with a dent is never the best: we pull the rope straight across the dent, we gain land and there is some rope left over. So we only study pieces of land with no dents.

   *Cutting.* The rope leaves the shore at ~A~ and comes back to it at ~B~. We choose a point ~M~ on the rope. The land is made up of the triangle ~AMB~ and two pieces, in blue and in orange, between the rope and the segments $[AM]$ and $[MB]$.

   ```figure
   fenetre: -5.6 ; 5.6 ; -1 ; 3.1
   taille: grande
   description: A piece of land on a straight shore, bounded by a curved rope from A to B. A point M is on the rope. The segments AM and MB separate the triangle AMB from two pieces, one blue, the other orange.
   ---
   pour i de 0 a 30:
       P[i] = point(4*cos(180-6*i) + 0.7*sin(6*i), 2.4*sin(6*i), visible=faux)
   polygone(P[0], P[1], P[2], P[3], P[4], P[5], P[6], P[7], P[8], P[9], P[10], P[11], P[12], couleur="bleu", remplissage="bleu", opacite_fond=0.3, epaisseur=1)
   polygone(P[12], P[13], P[14], P[15], P[16], P[17], P[18], P[19], P[20], P[21], P[22], P[23], P[24], P[25], P[26], P[27], P[28], P[29], P[30], couleur="orange", remplissage="orange", opacite_fond=0.3, epaisseur=1)
   pour i de 0 a 29:
       segment(P[i], P[i+1], couleur="noir", epaisseur=3)
   segment(point(-5.4, 0, visible=faux), point(5.4, 0, visible=faux), couleur="gris", epaisseur=3)
   A = point(-4, 0, couleur="noir", etiquette="bas")
   B = point(4, 0, couleur="noir", etiquette="bas")
   M = point(-0.5703, 2.2825, couleur="noir", etiquette="haut")
   segment(A, M, couleur="noir")
   segment(M, B, couleur="noir")
   texte(0, -0.6, "sea", couleur="gris")
   ```

   *Hinging.* We imagine that the two pieces are made of cardboard, attached to each other at ~M~ like the two legs of a pair of compasses. We slide ~A~ and ~B~ along the shore: the compasses open or close, but the pieces keep their shape. So the length of the rope, the lengths ~MA~ and ~MB~ and the areas of the two pieces do not change. **Only the area of the triangle ~AMB~ changes.**

   *Example.* With ~100~ m of rope, we enclose a rectangle ~20~ m by ~60~ m, with area ~1200~ m². We choose a corner for ~M~, as in the top figure. The angle ~AMB~ is not a right angle. The rope is straight between ~A~ and ~M~: there is only one piece, in blue, with area ~600~ m². The triangle ~AMB~ also has an area of ~600~ m², with ~MA=20~ and $MB=\sqrt{20^2+60^2}\approx63.2$.

   ```figure
   fenetre: -8 ; 76 ; -7 ; 66
   taille: grande
   description: At the top, a 20 by 60 rectangle standing on the shore. M is the top left corner, A is below M, B is the other corner on the shore. The piece above MB is blue. At the bottom, the same blue piece has turned and the triangle AMB is right-angled at M.
   ---
   polygone(point(0, 58, visible=faux), point(60, 58, visible=faux), point(60, 38, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.3, epaisseur=1)
   segment(point(-6, 38, visible=faux), point(74, 38, visible=faux), couleur="gris", epaisseur=3)
   segment(point(0, 38, visible=faux), point(0, 58, visible=faux), couleur="noir", epaisseur=3)
   segment(point(0, 58, visible=faux), point(60, 58, visible=faux), couleur="noir", epaisseur=3)
   segment(point(60, 58, visible=faux), point(60, 38, visible=faux), couleur="noir", epaisseur=3)
   segment(point(0, 58, visible=faux), point(60, 38, visible=faux), couleur="noir", epaisseur=1)
   point(0.0000, 38.0000, couleur="noir", etiquette="aucune")
   texte(0.0000, 34.0000, "A", couleur="noir")
   point(60.0000, 38.0000, couleur="noir", etiquette="aucune")
   texte(60.0000, 34.0000, "B", couleur="noir")
   point(0.0000, 58.0000, couleur="noir", etiquette="aucune")
   texte(0.0000, 62.0000, "M", couleur="noir")
   texte(-4, 48, "20", couleur="noir")
   texte(30, 61, "60", couleur="noir")
   texte(63.5, 48, "20", couleur="noir")
   polygone(point(6.0302, 19.0693, visible=faux), point(66.023, 19.9976, visible=faux), point(66.3325, 0, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.3, epaisseur=1)
   segment(point(-6, 0, visible=faux), point(74, 0, visible=faux), couleur="gris", epaisseur=3)
   segment(point(0, 0, visible=faux), point(6.0302, 19.0693, visible=faux), couleur="noir", epaisseur=3)
   segment(point(6.0302, 19.0693, visible=faux), point(66.023, 19.9976, visible=faux), couleur="noir", epaisseur=3)
   segment(point(66.023, 19.9976, visible=faux), point(66.3325, 0, visible=faux), couleur="noir", epaisseur=3)
   segment(point(6.0302, 19.0693, visible=faux), point(66.3325, 0, visible=faux), couleur="noir", epaisseur=1)
   angle(point(0, 0, visible=faux), point(6.0302, 19.0693, visible=faux), point(66.3325, 0, visible=faux), marque="carre", couleur="noir")
   point(0.0000, 0.0000, couleur="noir", etiquette="aucune")
   texte(0.0000, -4.0000, "A", couleur="noir")
   point(66.3325, 0.0000, couleur="noir", etiquette="aucune")
   texte(66.3325, -4.0000, "B", couleur="noir")
   point(6.0302, 19.0693, couleur="noir", etiquette="aucune")
   texte(6.0302, 23.0693, "M", couleur="noir")
   ```

   We slide ~B~ until the angle ~AMB~ is a right angle, as in the bottom figure. The area of the triangle becomes $\dfrac{MA\times MB}{2}$, which is about ~632~ m². The blue piece still has an area of ~600~ m². With the same rope, the new piece of land has an area of about ~1232~ m²: this is better than ~1200~ m².

   a. Consider any piece of land with no dents. For one point ~M~ of the rope, the angle ~AMB~ is not a right angle. Explain why this piece of land is not the best.
   b. We assume that a best piece of land exists. Prove that it is a half-disc.
3. In the middle of a plain. There is no shore any more. A rope ~200~ m long is closed into a loop and encloses a piece of land with no dents. We accept without proof that, with ~100~ m of rope along a straight line, the area is never greater than that of the half-disc.
   a. Let ~P~ and ~Q~ be two points that divide the rope into two halves of ~100~ m. By cutting the land along the line $(PQ)$, find an area that the land can never exceed.
   b. Which piece of land has exactly this area? Compare with a square with the same perimeter.
4. The gap in the argument. Here is an argument that looks like the one in question 2), about the positive whole numbers. "Every whole number ~n>1~ can be improved, because ~n^2~ is a whole number greater than ~n~. Only ~1~ cannot be improved in this way. So ~1~ is the greatest whole number."
   a. The conclusion is false. Where is the mistake?
   b. What did we really prove in question 2)? What else would we need to know to be sure that the half-disc is the best piece of land?
