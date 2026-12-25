L'idée est d'écrire tous les vecteurs avec $\overrightarrow{AB}$ et $\overrightarrow{AC}$, qui ne sont pas colinéaires.

1.
   a. Comme $\overrightarrow{MA}=-\overrightarrow{AM}$, on a :

      $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{MA}+\overrightarrow{AN} \\ &= -\dfrac{2}{3}\overrightarrow{AB}+\dfrac{2}{3}\overrightarrow{AC} \\ &= \dfrac{2}{3}\left(\overrightarrow{BA}+\overrightarrow{AC}\right) \\ &= \dfrac{2}{3}\overrightarrow{BC} \end{align*}$$

   b. Les vecteurs $\overrightarrow{MN}$ et $\overrightarrow{BC}$ sont colinéaires : **$(MN)$ et $(BC)$ sont parallèles**. En prenant les longueurs des trois égalités de vecteurs, **$\dfrac{AM}{AB}=\dfrac{AN}{AC}=\dfrac{MN}{BC}=\dfrac{2}{3}$**.

2.
   a. Si ~p~ n'est pas nul, on peut diviser par ~p~ : $\vec{u}=\dfrac{q}{p}\,\vec{v}$. Les vecteurs $\vec{u}$ et $\vec{v}$ seraient donc colinéaires. **C'est impossible**, car on a supposé le contraire.
   b. On a ~p=0~, donc $q\,\vec{v}=\vec{0}$. Le vecteur $\vec{v}$ n'est pas nul, car le vecteur nul est colinéaire à tous les autres. **Donc ~q=0~.**
   c. D'après l'outil, ~a-3=0~ et ~b+1=0~. **On trouve ~a=3~ et ~b=-1~.**

3.
   a. Les droites $(MN)$ et $(BC)$ sont parallèles, donc $\overrightarrow{MN}$ et $\overrightarrow{BC}$ sont colinéaires. Comme $\overrightarrow{BC}$ n'est pas nul, **il existe un nombre ~k~ tel que $\overrightarrow{MN}=k\overrightarrow{BC}$**. On écrit chaque membre en passant par $A$ :

      $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{AN}-\overrightarrow{AM}=y\overrightarrow{AC}-x\overrightarrow{AB} \\ k\overrightarrow{BC} &= k\left(\overrightarrow{AC}-\overrightarrow{AB}\right) \\ &= k\overrightarrow{AC}-k\overrightarrow{AB} \end{align*}$$

      **Donc $y\overrightarrow{AC}-x\overrightarrow{AB}=k\overrightarrow{AC}-k\overrightarrow{AB}$.**

   b. On met $\overrightarrow{AC}$ d'un côté et $\overrightarrow{AB}$ de l'autre : **$(y-k)\overrightarrow{AC}=(x-k)\overrightarrow{AB}$**. Le triangle n'est pas aplati, donc $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires. D'après l'outil, ~y-k=0~ et ~x-k=0~. **Donc ~x=y=k~.**

   c. On a $\overrightarrow{AM}=x\overrightarrow{AB}$, $\overrightarrow{AN}=x\overrightarrow{AC}$ et $\overrightarrow{MN}=x\overrightarrow{BC}$. Pour les longueurs, $AM=|x|\,AB$, $AN=|x|\,AC$ et $MN=|x|\,BC$. Les trois rapports sont égaux à $|x|$ : **$\dfrac{AM}{AB}=\dfrac{AN}{AC}=\dfrac{MN}{BC}$. C'est le théorème de Thalès.**

4.
   a. On refait le calcul de la question 1) avec ~x~ :

      $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{AN}-\overrightarrow{AM} \\ &= x\overrightarrow{AC}-x\overrightarrow{AB} \\ &= x\overrightarrow{BC} \end{align*}$$

      Les vecteurs $\overrightarrow{MN}$ et $\overrightarrow{BC}$ sont colinéaires. **Si ~x=y~, alors $(MN)$ est parallèle à $(BC)$ : c'est la réciproque.**

   b. Ici, $\overrightarrow{AM}=-\dfrac{1}{2}\overrightarrow{AB}$ et $\overrightarrow{MN}=-\dfrac{1}{2}\overrightarrow{BC}$. **Le point $A$ est entre $M$ et $B$.** Les deux triangles forment un « papillon ».

      ```figure
      fenetre: -1 ; 9 ; -1 ; 7
      taille: moyenne
      description: Le « papillon » : les droites BM et CN se coupent en A. Le point A est entre B et M, et entre C et N. Les segments BC et MN sont parallèles, et MN est deux fois plus petit.
      ---
      polygone(point(3, 4, visible=faux), point(0, 0, visible=faux), point(8, 0, visible=faux), couleur="bleu", epaisseur=2, opacite_fond=0)
      segment(point(3, 4, visible=faux), point(4.5, 6, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(3, 4, visible=faux), point(0.5, 6, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(4.5, 6, visible=faux), point(0.5, 6, visible=faux), couleur="orange", epaisseur=2)
      A = point(3, 4, couleur="noir", etiquette="droite")
      B = point(0, 0, couleur="noir", etiquette="bas-gauche")
      C = point(8, 0, couleur="noir", etiquette="bas-droite")
      M = point(4.5, 6, couleur="orange", etiquette="haut-droite")
      N = point(0.5, 6, couleur="orange", etiquette="haut-gauche")
      ```

      **Si ~x~ est positif, $M$ et $B$ sont du même côté de $A$ : les triangles sont emboîtés. Si ~x~ est négatif, $A$ est entre $M$ et $B$ : c'est le papillon.**

5.
   a. On a $\overrightarrow{AM}=\dfrac{1}{2}\overrightarrow{AB}$ et $\overrightarrow{AN}=-\dfrac{1}{2}\overrightarrow{AC}$. Pour les longueurs, $AM=\dfrac{1}{2}AB$ et $AN=\dfrac{1}{2}AC$. **Les deux rapports sont égaux à $\dfrac{1}{2}$.**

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

      **Sur la figure, $(MN)$ et $(BC)$ ne semblent pas parallèles.**

   b. On a $\overrightarrow{MN}=\overrightarrow{AN}-\overrightarrow{AM}=-\dfrac{1}{2}\overrightarrow{AC}-\dfrac{1}{2}\overrightarrow{AB}$. L'égalité $\overrightarrow{MN}=k\overrightarrow{BC}$ devient :

      $$-\dfrac{1}{2}\overrightarrow{AC}-\dfrac{1}{2}\overrightarrow{AB}=k\overrightarrow{AC}-k\overrightarrow{AB}$$

      Donc $\left(-\dfrac{1}{2}-k\right)\overrightarrow{AC}=\left(\dfrac{1}{2}-k\right)\overrightarrow{AB}$. D'après l'outil, on aurait à la fois $k=-\dfrac{1}{2}$ et $k=\dfrac{1}{2}$ : c'est impossible. **Les droites $(MN)$ et $(BC)$ ne sont pas parallèles.** L'égalité des longueurs ne suffit pas.

   c. L'égalité des rapports de longueurs dit seulement que $|x|=|y|$. « Dans le même ordre » dit que $M$ et $N$ sont tous deux du même côté de $A$ que $B$ et $C$, ou tous deux de l'autre côté. **La condition devient : ~x~ et ~y~ ont le même signe.** Alors ~x=y~, et la réciproque s'applique.

6.
   a. Voici la construction.

      ```figure
      fenetre: -1 ; 10 ; -1 ; 6
      taille: moyenne
      description: Le segment AB, en bleu, et une demi-droite d'origine A qui porte E, F et G, régulièrement espacés. La droite GB est orange. Ses parallèles passant par E et F, en tirets, coupent AB en R et T.
      ---
      segment(point(0, 0, visible=faux), point(6.9, 5.175, visible=faux), couleur="gris")
      segment(point(0, 0, visible=faux), point(9, 0, visible=faux), couleur="bleu", epaisseur=3)
      segment(point(6, 4.5, visible=faux), point(9, 0, visible=faux), couleur="orange", epaisseur=2)
      segment(point(2, 1.5, visible=faux), point(3, 0, visible=faux), couleur="orange", trait="tirets", epaisseur=2)
      segment(point(4, 3, visible=faux), point(6, 0, visible=faux), couleur="orange", trait="tirets", epaisseur=2)
      A = point(0, 0, couleur="noir", etiquette="bas-gauche")
      B = point(9, 0, couleur="noir", etiquette="bas-droite")
      E = point(2, 1.5, couleur="noir", etiquette="haut-gauche")
      F = point(4, 3, couleur="noir", etiquette="haut-gauche")
      G = point(6, 4.5, couleur="noir", etiquette="haut-gauche")
      R = point(3, 0, couleur="orange", etiquette="bas")
      T = point(6, 0, couleur="orange", etiquette="bas")
      ```

   b. On a $\overrightarrow{AG}=3\overrightarrow{AE}$, donc $\overrightarrow{AE}=\dfrac{1}{3}\overrightarrow{AG}$. De même, $\overrightarrow{AF}=\dfrac{2}{3}\overrightarrow{AG}$.

      On applique la question 3) au triangle $ABG$ : $R$ est sur $(AB)$, $E$ est sur $(AG)$, et $(RE)$ est parallèle à $(BG)$. Les deux nombres sont égaux, donc **$\overrightarrow{AR}=\dfrac{1}{3}\overrightarrow{AB}$**. De même, avec $T$ et $F$, **$\overrightarrow{AT}=\dfrac{2}{3}\overrightarrow{AB}$**.

      Donc $\overrightarrow{RT}=\overrightarrow{AT}-\overrightarrow{AR}=\dfrac{1}{3}\overrightarrow{AB}$ et $\overrightarrow{TB}=\overrightarrow{AB}-\overrightarrow{AT}=\dfrac{1}{3}\overrightarrow{AB}$. **Les points $R$ et $T$ partagent $[AB]$ en trois parties égales.**
