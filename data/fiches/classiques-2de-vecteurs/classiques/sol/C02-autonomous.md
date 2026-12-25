L'idée est d'écrire tous les vecteurs avec $\overrightarrow{AB}$ et $\overrightarrow{AC}$, qui ne sont pas colinéaires.

1. Supposons que ~p~ n'est pas nul. On peut diviser par ~p~ : $\vec{u}=\dfrac{q}{p}\,\vec{v}$. Les vecteurs $\vec{u}$ et $\vec{v}$ seraient colinéaires, ce qui est faux. **Donc ~p=0~.**

   Il reste $q\,\vec{v}=\vec{0}$. Le vecteur $\vec{v}$ n'est pas nul, car le vecteur nul est colinéaire à tous les autres. **Donc ~q=0~.**

2.
   a. On écrit $\overrightarrow{MN}$ et $k\overrightarrow{BC}$ en passant par $A$ :

      $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{AN}-\overrightarrow{AM}=y\overrightarrow{AC}-x\overrightarrow{AB} \\ k\overrightarrow{BC} &= k\overrightarrow{AC}-k\overrightarrow{AB} \end{align*}$$

      Ces vecteurs sont égaux, donc $(y-k)\overrightarrow{AC}=(x-k)\overrightarrow{AB}$. Le triangle n'est pas aplati : $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires. D'après l'outil, ~y-k=0~ et ~x-k=0~. **Donc ~x=y=k~.**

      On a alors $\overrightarrow{AM}=x\overrightarrow{AB}$, $\overrightarrow{AN}=x\overrightarrow{AC}$ et $\overrightarrow{MN}=x\overrightarrow{BC}$. Pour les longueurs, $AM=|x|\,AB$, $AN=|x|\,AC$ et $MN=|x|\,BC$. **Les trois rapports sont égaux à $|x|$ : c'est le théorème de Thalès.**

   b. Si ~x=y~, alors :

      $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{AN}-\overrightarrow{AM} \\ &= x\overrightarrow{AC}-x\overrightarrow{AB} \\ &= x\overrightarrow{BC} \end{align*}$$

      Les vecteurs $\overrightarrow{MN}$ et $\overrightarrow{BC}$ sont colinéaires. **Donc $(MN)$ est parallèle à $(BC)$.**

3. L'égalité $AM=\dfrac{1}{2}AB$ donne $|x|=\dfrac{1}{2}$, donc $x=\dfrac{1}{2}$ ou $x=-\dfrac{1}{2}$. De même pour ~y~.

   - Si ~x~ et ~y~ ont le même signe, alors ~x=y~. D'après la question 2) b), les droites sont parallèles. Pour $x=\dfrac{1}{2}$, les triangles sont emboîtés. Pour $x=-\dfrac{1}{2}$, le point $A$ est entre $M$ et $B$ : c'est le « papillon ».
   - Si ~x~ et ~y~ sont de signes contraires, alors ~x~ et ~y~ sont différents. D'après la question 2) a), les droites ne peuvent pas être parallèles, car on aurait ~x=y~.

   **Non, elles ne sont pas forcément parallèles.** Voici le cas $x=\dfrac{1}{2}$ et $y=-\dfrac{1}{2}$.

   ```figure
   fenetre: -1 ; 9 ; -1 ; 7
   taille: moyenne
   description: Le triangle ABC, en bleu. M est le milieu de AB. N est sur la droite AC, de l'autre côté de A. La droite MN, en orange, n'est pas parallèle à BC.
   ---
   polygone(point(3, 4, visible=faux), point(0, 0, visible=faux), point(8, 0, visible=faux), couleur="bleu", epaisseur=2, opacite_fond=0)
   segment(point(3, 4, visible=faux), point(0.5, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(1.5, 2, visible=faux), point(0.5, 6, visible=faux), couleur="orange", epaisseur=2)
   A = point(3, 4, couleur="noir", etiquette="haut-droite")
   B = point(0, 0, couleur="noir", etiquette="bas-gauche")
   C = point(8, 0, couleur="noir", etiquette="bas-droite")
   M = point(1.5, 2, couleur="orange", etiquette="droite")
   N = point(0.5, 6, couleur="orange", etiquette="haut-gauche")
   ```

   C'est pourquoi la réciproque du collège demande que les points soient « dans le même ordre » : ~x~ et ~y~ doivent avoir le même signe.

4. **Construction.** On trace une demi-droite d'origine $A$ qui ne passe pas par $B$. Avec un compas, on y reporte cinq fois la même longueur à partir de $A$. On note $E$ le premier point et $H$ le cinquième. On trace $(HB)$, puis sa parallèle passant par $E$, avec la règle et l'équerre. **Elle coupe $[AB]$ en $R$.**

   ```figure
   fenetre: -1 ; 11 ; -1 ; 6.2
   taille: moyenne
   description: Le segment AB, en bleu, et une demi-droite d'origine A qui porte cinq points régulièrement espacés ; le premier est E, le cinquième est H. La droite HB est orange. Sa parallèle passant par E, en tirets, coupe AB en R.
   ---
   segment(point(0, 0, visible=faux), point(8.05, 5.75, visible=faux), couleur="gris")
   segment(point(0, 0, visible=faux), point(10, 0, visible=faux), couleur="bleu", epaisseur=3)
   segment(point(7, 5, visible=faux), point(10, 0, visible=faux), couleur="orange", epaisseur=2)
   segment(point(1.4, 1, visible=faux), point(2, 0, visible=faux), couleur="orange", trait="tirets", epaisseur=2)
   A = point(0, 0, couleur="noir", etiquette="bas-gauche")
   B = point(10, 0, couleur="noir", etiquette="bas-droite")
   E = point(1.4, 1, couleur="noir", etiquette="haut-gauche")
   point(2.8, 2, couleur="noir")
   point(4.2, 3, couleur="noir")
   point(5.6, 4, couleur="noir")
   H = point(7, 5, couleur="noir", etiquette="haut-gauche")
   R = point(2, 0, couleur="orange", etiquette="bas")
   ```

   **Justification.** Par construction, $\overrightarrow{AH}=5\overrightarrow{AE}$, donc $\overrightarrow{AE}=\dfrac{1}{5}\overrightarrow{AH}$. On applique la question 2) a) au triangle $ABH$ : $R$ est sur $(AB)$, $E$ est sur $(AH)$, et $(RE)$ est parallèle à $(BH)$. Les deux nombres sont égaux. **Donc $\overrightarrow{AR}=\dfrac{1}{5}\overrightarrow{AB}$.**

   En reportant ensuite la longueur $AR$ au compas sur $[AB]$, on partage le segment en cinq parties égales.
