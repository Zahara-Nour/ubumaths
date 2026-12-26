L'idée est de montrer que $O$, $I$ et $J$ sont alignés, puis que $P$, $I$ et $J$ le sont aussi.

1.
   a. On écrit $\overrightarrow{DC}$ de deux façons, en passant par $O$ :

      $$\begin{align*} \overrightarrow{DC} &= \overrightarrow{OC}-\overrightarrow{OD}=n\overrightarrow{OB}-m\overrightarrow{OA} \\ \overrightarrow{DC} &= k\overrightarrow{AB}=k\overrightarrow{OB}-k\overrightarrow{OA} \end{align*}$$

      Donc $(n-k)\overrightarrow{OB}=(m-k)\overrightarrow{OA}$. Le point $O$ n'est pas sur $(AB)$, donc $\overrightarrow{OA}$ et $\overrightarrow{OB}$ ne sont pas colinéaires. D'après l'outil, ~n-k=0~ et ~m-k=0~, donc ~m=n=k~. **On a bien $\overrightarrow{OD}=k\overrightarrow{OA}$ et $\overrightarrow{OC}=k\overrightarrow{OB}$.**

   b. Comme $I$ est le milieu de $[AB]$, on a $\overrightarrow{IA}+\overrightarrow{IB}=\vec{0}$ :

      $$\begin{align*} \overrightarrow{OA}+\overrightarrow{OB} &= \overrightarrow{OI}+\overrightarrow{IA}+\overrightarrow{OI}+\overrightarrow{IB} \\ &= 2\overrightarrow{OI} \end{align*}$$

      De même, $\overrightarrow{OC}+\overrightarrow{OD}=2\overrightarrow{OJ}$, car $J$ est le milieu de $[CD]$. Donc :

      $$\begin{align*} 2\overrightarrow{OJ} &= k\overrightarrow{OB}+k\overrightarrow{OA} \\ &= 2k\overrightarrow{OI} \end{align*}$$

      On obtient $\overrightarrow{OJ}=k\overrightarrow{OI}$. **Les points $O$, $I$ et $J$ sont alignés.**

2. On pose $\overrightarrow{PC}=r\overrightarrow{PA}$ et $\overrightarrow{PD}=s\overrightarrow{PB}$, car $P$ est sur les deux diagonales. Alors :

   $$\begin{align*} \overrightarrow{DC} &= \overrightarrow{PC}-\overrightarrow{PD}=r\overrightarrow{PA}-s\overrightarrow{PB} \\ \overrightarrow{DC} &= k\overrightarrow{AB}=k\overrightarrow{PB}-k\overrightarrow{PA} \end{align*}$$

   Donc $(r+k)\overrightarrow{PA}=(s+k)\overrightarrow{PB}$. Le point $P$ n'est pas sur $(AB)$, donc $\overrightarrow{PA}$ et $\overrightarrow{PB}$ ne sont pas colinéaires. D'après l'outil, ~r=-k~ et ~s=-k~.

   Comme à la question 1), $\overrightarrow{PA}+\overrightarrow{PB}=2\overrightarrow{PI}$ et $\overrightarrow{PC}+\overrightarrow{PD}=2\overrightarrow{PJ}$. On en déduit $2\overrightarrow{PJ}=-2k\overrightarrow{PI}$, donc $\overrightarrow{PJ}=-k\overrightarrow{PI}$. **Les points $P$, $I$ et $J$ sont alignés.**

   Les points $I$ et $J$ sont distincts, car ils sont sur deux droites parallèles et distinctes. Donc $O$ et $P$ sont tous les deux sur la droite $(IJ)$. **Les quatre points $O$, $I$, $P$ et $J$ sont alignés.**

3. Dans un parallélogramme, $\overrightarrow{DC}=\overrightarrow{AB}$, donc ~k=1~. Les droites $(AD)$ et $(BC)$ sont parallèles : **le point $O$ n'existe plus**. La question 2) reste valable et donne $\overrightarrow{PJ}=-\overrightarrow{PI}$. **Le point $P$ est le milieu de $[IJ]$.**

4. **Construction.** On choisit un point $O$ tel que $d$ passe entre $O$ et la droite $(AB)$. Les droites $(OA)$ et $(OB)$ coupent $d$ en $D$ et $C$. Les droites $(AC)$ et $(BD)$ se coupent en $P$. **La droite $(OP)$ coupe $[AB]$ en son milieu $I$.**

   ```figure
   fenetre: -1 ; 11 ; -1 ; 9
   taille: moyenne
   description: Le segment AB et la droite d, en gris. Les droites OA et OB, en bleu, coupent d en D et C. Les droites AC et BD, en orange, se coupent en P. La droite OP, en rouge, coupe AB en son milieu I.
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

   **Justification.** Les points $C$ et $D$ sont sur $d$, donc $(CD)$ est parallèle à $(AB)$. Comme $d$ passe entre $O$ et $(AB)$, la longueur $CD$ est plus petite que $AB$ : $ABCD$ est un trapèze. Ses côtés $(AD)$ et $(BC)$ se coupent en $O$, et ses diagonales en $P$. D'après le théorème, le milieu de $[AB]$ est sur $(OP)$. **C'est donc le point où $(OP)$ coupe $[AB]$.** On a tracé seulement des droites passant par deux points : la règle suffit.
