Trois points suffisent pour déterminer un cercle. On vérifie ensuite que les six autres points y sont aussi, d'abord avec des nombres, puis avec des lettres.

1. Les milieux sont $A'(2\,;0)$, $B'(3\,;3)$ et $C'(-1\,;3)$. On remplace ~x~ et ~y~ par leurs coordonnées dans l'équation :

   $$\begin{align*} 4+2m+p &= 0 \\ 18+3m+3n+p &= 0 \\ 10-m+3n+p &= 0 \end{align*}$$

   On soustrait la troisième équation de la deuxième : ~8+4m=0~, donc ~m=-2~. La première donne ~p=0~, puis la deuxième donne ~n=-4~. Le cercle $\mathcal{E}$ a pour équation **~x^2+y^2-2x-4y=0~**, soit ~(x-1)^2+(y-2)^2=5~. Son **centre est $N(1\,;2)$ et son rayon $\sqrt{5}$**.

2. La droite ~(AC)~ a pour équation ~x+y-6=0~. La hauteur issue de ~B~ est dirigée par le vecteur normal $\begin{pmatrix}1\\1\end{pmatrix}$ : son équation est ~y=x+2~. Au point ~K~, ~2x-4=0~, donc **$K(2\,;4)$**.

   La droite ~(AB)~ a pour équation ~y=3x+6~, soit ~3x-y+6=0~. La hauteur issue de ~C~ est dirigée par $\begin{pmatrix}3\\-1\end{pmatrix}$ : son équation est ~x+3y-6=0~. Au point ~L~, ~x+3(3x+6)-6=0~, soit ~10x+12=0~. Donc **$L\left(-\dfrac{6}{5}\,;\dfrac{12}{5}\right)$**.

   La hauteur issue de ~A~ est l'axe des ordonnées. Elle coupe la hauteur d'équation ~y=x+2~ en **$H(0\,;2)$**. On a bien ~0+6-6=0~ : ~H~ est aussi sur la troisième hauteur.

   On en déduit les milieux $U(0\,;4)$, $V(-1\,;1)$ et $W(3\,;1)$. Les points $A'$, $B'$ et $C'$ sont sur $\mathcal{E}$ par construction. On calcule ~x^2+y^2-2x-4y~ pour les six autres :

   $$\begin{align*} O &: 0 \\ K &: 4+16-4-16=0 \\ L &: \dfrac{36}{25}+\dfrac{144}{25}+\dfrac{12}{5}-\dfrac{48}{5}=0 \\ U &: 0+16-0-16=0 \\ V &: 1+1+2-4=0 \\ W &: 9+1-6-4=0 \end{align*}$$

   **Les neuf points sont sur $\mathcal{E}$.** Sur la figure, les milieux des côtés sont en bleu, les pieds des hauteurs en orange, les milieux de $[HA]$, $[HB]$ et $[HC]$ en rouge.

   ```figure
   fenetre: -3 ; 7 ; -1 ; 7
   axes: oui
   graduations: non
   taille: grande
   description: Le triangle ABC, ses hauteurs et le cercle de centre N qui passe par les trois milieux des côtés, les trois pieds des hauteurs O, K, L et les milieux U, V, W.
   ---
   A = point(0, 6, etiquette="haut-droite")
   B = point(-2, 0, etiquette="bas")
   C = point(6, 0, etiquette="bas")
   polygone(A, B, C, couleur="gris", epaisseur=2)
   O = point(0, 0, etiquette="bas-gauche", couleur="orange")
   K = point(2, 4, etiquette="haut-droite", couleur="orange")
   L = point(-1.2, 2.4, etiquette="gauche", couleur="orange")
   segment(A, O, couleur="gris", trait="tirets")
   segment(B, K, couleur="gris", trait="tirets")
   segment(C, L, couleur="gris", trait="tirets")
   N = point(1, 2, etiquette="droite")
   cercle(N, passant=O, couleur="noir", epaisseur=2)
   H = point(0, 2, etiquette="aucune")
   texte(0.32, 1.45, "H")
   A' = point(2, 0, etiquette="bas", couleur="bleu")
   B' = point(3, 3, etiquette="haut-droite", couleur="bleu")
   C' = point(-1, 3, etiquette="haut-gauche", couleur="bleu")
   U = point(0, 4, etiquette="haut-gauche", couleur="rouge")
   V = point(-1, 1, etiquette="gauche", couleur="rouge")
   W = point(3, 1, etiquette="aucune", couleur="rouge")
   texte(3.3, 0.5, "W")
   ```

3. On calcule les carrés des distances de ~J~ aux sommets :

   $$\begin{align*} JA^2 &= (0-2)^2+(6-2)^2=20 \\ JB^2 &= (-2-2)^2+(0-2)^2=20 \\ JC^2 &= (6-2)^2+(0-2)^2=20 \end{align*}$$

   Donc ~JA=JB=JC~ : **~J~ est le centre du cercle circonscrit**. Son rayon est $\sqrt{20}=2\sqrt{5}$, **le double de celui de $\mathcal{E}$**. Le milieu de $[HJ]$ a pour coordonnées $\left(\dfrac{0+2}{2}\,;\dfrac{2+2}{2}\right)$, c'est-à-dire $(1\,;2)$ : **c'est ~N~**.

4.
   a. Le point $\left(0\,;-\dfrac{bc}{a}\right)$ est sur l'axe des ordonnées, qui est la hauteur issue de ~A~. En l'appelant ~H~, on a $\overrightarrow{BH}\begin{pmatrix}-b\\-\frac{bc}{a}\end{pmatrix}$ et $\overrightarrow{AC}\begin{pmatrix}c\\-a\end{pmatrix}$, donc :

      $$\overrightarrow{BH}\cdot\overrightarrow{AC}=-bc+\dfrac{bc}{a}\times a=0$$

      Comme $b\neq0$, ~H~ est différent de ~B~ : ~(BH)~ est la hauteur issue de ~B~. En échangeant ~b~ et ~c~, on montre de même que ~(CH)~ est la hauteur issue de ~C~. **Le point ~H~ est sur les trois hauteurs : c'est l'orthocentre.**

   b. On remplace ~x~ et ~y~ par les coordonnées de chaque point dans le premier membre de l'équation. Pour ~O~, on trouve ~0~. Pour $A'\left(\dfrac{b+c}{2}\,;0\right)$ :

      $$\left(\dfrac{b+c}{2}\right)^2-\dfrac{b+c}{2}\times\dfrac{b+c}{2}=0$$

      Pour $B'\left(\dfrac{c}{2}\,;\dfrac{a}{2}\right)$ :

      $$\begin{align*} &\dfrac{c^2}{4}+\dfrac{a^2}{4}-\dfrac{(b+c)c}{4}-\dfrac{a^2-bc}{4} \\ &= \dfrac{c^2+a^2-bc-c^2-a^2+bc}{4} \\ &= 0 \end{align*}$$

      Pour $U\left(0\,;\dfrac{a^2-bc}{2a}\right)$ :

      $$\left(\dfrac{a^2-bc}{2a}\right)^2-\dfrac{a^2-bc}{2a}\times\dfrac{a^2-bc}{2a}=0$$

      Pour $V\left(\dfrac{b}{2}\,;-\dfrac{bc}{2a}\right)$ :

      $$\begin{align*} &\dfrac{b^2}{4}+\dfrac{b^2c^2}{4a^2}-\dfrac{(b+c)b}{4}+\dfrac{(a^2-bc)bc}{4a^2} \\ &= \dfrac{b^2-b^2-bc}{4}+\dfrac{b^2c^2+a^2bc-b^2c^2}{4a^2} \\ &= -\dfrac{bc}{4}+\dfrac{bc}{4}=0 \end{align*}$$

      L'équation ne change pas quand on échange ~b~ et ~c~ : les calculs pour $C'\left(\dfrac{b}{2}\,;\dfrac{a}{2}\right)$ et $W\left(\dfrac{c}{2}\,;-\dfrac{bc}{2a}\right)$ sont les mêmes que pour $B'$ et ~V~.

      On note maintenant ~N~ le point de coordonnées $x_N=\dfrac{b+c}{4}$ et $y_N=\dfrac{a^2-bc}{4a}$. L'équation équivaut à :

      $$(x-x_N)^2+(y-y_N)^2=x_N^2+y_N^2$$

      Elle signifie que ~NM^2=NO^2~. Or ~NO~ n'est pas nul : sinon $\mathcal{E}$ ne contiendrait qu'un seul point, alors que $B'$ et $C'$ sont différents, car $b\neq c$. **$\mathcal{E}$ est donc le cercle de centre ~N~ qui passe par ~O~, et il contient les six autres points.**

   c. Le milieu de $[B'V]$ a pour coordonnées :

      $$\begin{align*} \dfrac{1}{2}\left(\dfrac{c}{2}+\dfrac{b}{2}\right) &= \dfrac{b+c}{4} \\ \dfrac{1}{2}\left(\dfrac{a}{2}-\dfrac{bc}{2a}\right) &= \dfrac{a^2-bc}{4a} \end{align*}$$

      C'est le centre ~N~, et $B'$ et ~V~ sont sur $\mathcal{E}$ : **$[B'V]$ est un diamètre de $\mathcal{E}$**. En échangeant ~b~ et ~c~, on voit que **$[C'W]$ en est un aussi**.

      Les points ~K~ et $B'$ sont sur ~(AC)~, les points ~K~ et ~V~ sont sur la hauteur ~(BH)~. Ces deux droites sont perpendiculaires, donc $\overrightarrow{KB'}\cdot\overrightarrow{KV}=0$ (l'un des vecteurs peut être nul). Donc ~K~ est sur le cercle de diamètre $[B'V]$ : **~K~ appartient à $\mathcal{E}$**.

      De même, ~L~ et $C'$ sont sur ~(AB)~, ~L~ et ~W~ sont sur la hauteur ~(CH)~, donc $\overrightarrow{LC'}\cdot\overrightarrow{LW}=0$ et **~L~ appartient à $\mathcal{E}$**.
