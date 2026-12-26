Trois points suffisent pour déterminer un cercle. On vérifie ensuite que les six autres points y sont aussi, d'abord avec des nombres, puis avec des lettres.

**Partie 1 : un exemple**

1.
   a. On calcule les moyennes des coordonnées : **$A'(2\,;0)$, $B'(3\,;3)$ et $C'(-1\,;3)$**.
   b. On remplace ~x~ et ~y~ par les coordonnées des trois points :

      $$\begin{align*} 4+2m+p &= 0 \\ 18+3m+3n+p &= 0 \\ 10-m+3n+p &= 0 \end{align*}$$

      On soustrait la troisième équation de la deuxième : ~8+4m=0~, donc ~m=-2~. La première donne ~4-4+p=0~, donc ~p=0~. La deuxième donne ~18-6+3n=0~, donc ~n=-4~. Ainsi **~m=-2~, ~n=-4~, ~p=0~** : le cercle $\mathcal{E}$ a pour équation ~x^2+y^2-2x-4y=0~.

   c. On écrit les formes canoniques :

      $$\begin{align*} (x-1)^2-1+(y-2)^2-4 &= 0 \\ (x-1)^2+(y-2)^2 &= 5 \end{align*}$$

      Le cercle $\mathcal{E}$ a pour **centre $N(1\,;2)$ et pour rayon $\sqrt{5}$**.

2.
   a. La droite ~(AC)~ a pour pente $\dfrac{0-6}{6-0}=-1$ et pour ordonnée à l'origine ~6~ : ~y=-x+6~, soit **~x+y-6=0~**. Un vecteur normal à ~(AC)~ est $\begin{pmatrix}1\\1\end{pmatrix}$ : il dirige la hauteur issue de ~B~, qui a donc pour pente ~1~. Comme elle passe par $B(-2\,;0)$, son équation est **~y=x+2~**.

      Au point ~K~, ~x+(x+2)-6=0~, donc ~x=2~ et ~y=4~ : **$K(2\,;4)$**.

   b. La droite ~(AB)~ a pour pente $\dfrac{6-0}{0-(-2)}=3$ : son équation est **~y=3x+6~**. Le vecteur $\overrightarrow{AB}\begin{pmatrix}-2\\-6\end{pmatrix}$ est normal à la hauteur issue de ~C~, donc $\begin{pmatrix}1\\3\end{pmatrix}$ aussi. Cette hauteur a une équation de la forme ~x+3y+r=0~ et passe par $C(6\,;0)$, donc ~r=-6~ : **~x+3y-6=0~**.

      Au point ~L~, ~x+3(3x+6)-6=0~, soit ~10x+12=0~. Donc $x=-\dfrac{6}{5}$ et $y=-\dfrac{18}{5}+6=\dfrac{12}{5}$ : **$L\left(-\dfrac{6}{5}\,;\dfrac{12}{5}\right)$**.

   c. On calcule ~x^2+y^2-2x-4y~ en chaque point. Pour ~O~, on trouve ~0~. Pour ~K~, ~4+16-4-16=0~. Pour ~L~ :

      $$\begin{align*} &\dfrac{36}{25}+\dfrac{144}{25}+\dfrac{12}{5}-\dfrac{48}{5} \\ &= \dfrac{180}{25}-\dfrac{36}{5}=0 \end{align*}$$

      **Les trois pieds des hauteurs sont sur $\mathcal{E}$.**

3.
   a. La hauteur issue de ~A~ est perpendiculaire à $[BC]$, qui est sur l'axe des abscisses : c'est l'axe des ordonnées. Le point $(0\,;2)$ est sur cet axe. Il vérifie ~y=x+2~, car ~2=0+2~, et ~x+3y-6=0~, car ~0+6-6=0~. Il est donc sur les trois hauteurs : **c'est ~H~**.
   b. Les milieux sont **$U(0\,;4)$, $V(-1\,;1)$ et $W(3\,;1)$**. On calcule ~x^2+y^2-2x-4y~ :

      $$\begin{align*} U &: 0+16-0-16=0 \\ V &: 1+1+2-4=0 \\ W &: 9+1-6-4=0 \end{align*}$$

      **Ces trois points sont aussi sur $\mathcal{E}$.** Cela fait neuf points sur le même cercle.

4.
   a. On calcule les carrés des distances de ~J~ aux sommets :

      $$\begin{align*} JA^2 &= (0-2)^2+(6-2)^2=20 \\ JB^2 &= (-2-2)^2+(0-2)^2=20 \\ JC^2 &= (6-2)^2+(0-2)^2=20 \end{align*}$$

      Donc ~JA=JB=JC~ : ~J~ est le centre du cercle circonscrit. Son rayon est $\sqrt{20}=2\sqrt{5}$ : **c'est le double du rayon de $\mathcal{E}$**.

   b. Le milieu de $[HJ]$ a pour coordonnées $\left(\dfrac{0+2}{2}\,;\dfrac{2+2}{2}\right)$, c'est-à-dire $(1\,;2)$ : **c'est ~N~**.

La figure montre les neuf points : les milieux des côtés en bleu, les pieds des hauteurs en orange, les milieux de $[HA]$, $[HB]$ et $[HC]$ en rouge.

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

**Partie 2 : tous les triangles non rectangles**

5. Le point ~H~ a pour abscisse ~0~ : il est sur l'axe des ordonnées, qui est la hauteur issue de ~A~.

   On a $\overrightarrow{BH}\begin{pmatrix}-b\\-\frac{bc}{a}\end{pmatrix}$ et $\overrightarrow{AC}\begin{pmatrix}c\\-a\end{pmatrix}$, donc :

   $$\overrightarrow{BH}\cdot\overrightarrow{AC}=-bc+\dfrac{bc}{a}\times a=0$$

   Comme $b\neq0$, ~H~ est différent de ~B~ : la droite ~(BH)~ est perpendiculaire à ~(AC)~, c'est la hauteur issue de ~B~.

   On échange les rôles de ~b~ et ~c~ : $\overrightarrow{CH}\cdot\overrightarrow{AB}=-bc+bc=0$ et $c\neq0$, donc ~(CH)~ est la hauteur issue de ~C~. **Le point ~H~ est sur les trois hauteurs.**

6.
   a. Pour ~O~, tous les termes sont nuls. Les milieux sont $A'\left(\dfrac{b+c}{2}\,;0\right)$, $B'\left(\dfrac{c}{2}\,;\dfrac{a}{2}\right)$ et $C'\left(\dfrac{b}{2}\,;\dfrac{a}{2}\right)$.

      Pour $A'$, le premier membre de l'équation vaut :

      $$\left(\dfrac{b+c}{2}\right)^2-\dfrac{b+c}{2}\times\dfrac{b+c}{2}=0$$

      Pour $B'$, il vaut :

      $$\begin{align*} &\dfrac{c^2}{4}+\dfrac{a^2}{4}-\dfrac{(b+c)c}{4}-\dfrac{a^2-bc}{4} \\ &= \dfrac{c^2+a^2-bc-c^2-a^2+bc}{4} \\ &= 0 \end{align*}$$

      Pour $C'$, on échange ~b~ et ~c~ dans ce calcul : l'équation de $\mathcal{E}$ ne change pas, et on trouve encore ~0~. **Les quatre points sont dans $\mathcal{E}$.**

   b. On note $x_N=\dfrac{b+c}{4}$ et $y_N=\dfrac{a^2-bc}{4a}$. L'équation s'écrit $x^2-2x_Nx+y^2-2y_Ny=0$, c'est-à-dire :

      $$(x-x_N)^2+(y-y_N)^2=x_N^2+y_N^2$$

      Elle signifie que ~NM^2=NO^2~. Or ~NO~ n'est pas nul : sinon $\mathcal{E}$ ne contiendrait qu'un seul point, alors que $B'$ et $C'$ sont différents, car $b\neq c$. **$\mathcal{E}$ est donc le cercle de centre ~N~ qui passe par ~O~.**

   c. Le milieu de $[HA]$ est $U\left(0\,;\dfrac{a^2-bc}{2a}\right)$, car $\dfrac{1}{2}\left(a-\dfrac{bc}{a}\right)=\dfrac{a^2-bc}{2a}$. Le premier membre vaut :

      $$\left(\dfrac{a^2-bc}{2a}\right)^2-\dfrac{a^2-bc}{2a}\times\dfrac{a^2-bc}{2a}=0$$

      Le milieu de $[HB]$ est $V\left(\dfrac{b}{2}\,;-\dfrac{bc}{2a}\right)$. Le premier membre vaut :

      $$\begin{align*} &\dfrac{b^2}{4}+\dfrac{b^2c^2}{4a^2}-\dfrac{(b+c)b}{4}+\dfrac{(a^2-bc)bc}{4a^2} \\ &= \dfrac{b^2-b^2-bc}{4}+\dfrac{b^2c^2+a^2bc-b^2c^2}{4a^2} \\ &= -\dfrac{bc}{4}+\dfrac{bc}{4}=0 \end{align*}$$

      Pour $W\left(\dfrac{c}{2}\,;-\dfrac{bc}{2a}\right)$, on échange ~b~ et ~c~ : on trouve encore ~0~. **Les trois points sont sur $\mathcal{E}$.**

7.
   a. On a $B'\left(\dfrac{c}{2}\,;\dfrac{a}{2}\right)$ et $V\left(\dfrac{b}{2}\,;-\dfrac{bc}{2a}\right)$. Le milieu de $[B'V]$ a pour coordonnées :

      $$\begin{align*} \dfrac{1}{2}\left(\dfrac{c}{2}+\dfrac{b}{2}\right) &= \dfrac{b+c}{4} \\ \dfrac{1}{2}\left(\dfrac{a}{2}-\dfrac{bc}{2a}\right) &= \dfrac{a^2-bc}{4a} \end{align*}$$

      C'est le centre ~N~. Comme $B'$ et ~V~ sont sur $\mathcal{E}$, **$[B'V]$ est un diamètre de $\mathcal{E}$**.

   b. Le point $B'$, milieu de $[AC]$, est sur ~(AC)~, et ~K~ aussi : $\overrightarrow{KB'}$ est nul ou dirige ~(AC)~. Le point ~V~, milieu de $[HB]$, est sur la hauteur ~(BH)~, et ~K~ aussi : $\overrightarrow{KV}$ est nul ou dirige cette hauteur. Or ces deux droites sont perpendiculaires, donc **$\overrightarrow{KB'}\cdot\overrightarrow{KV}=0$**.

      L'ensemble des points ~M~ tels que $\overrightarrow{MB'}\cdot\overrightarrow{MV}=0$ est le cercle de diamètre $[B'V]$, c'est-à-dire $\mathcal{E}$. Donc **~K~ appartient à $\mathcal{E}$**.

   c. On échange les rôles de ~B~ et ~C~. Le milieu de $[C'W]$ est encore ~N~ (on échange ~b~ et ~c~ dans le calcul de la question a)), donc $[C'W]$ est un diamètre de $\mathcal{E}$. Le point $C'$ est sur ~(AB)~ et ~W~ est sur la hauteur ~(CH)~. Ces droites sont perpendiculaires et se coupent en ~L~, donc $\overrightarrow{LC'}\cdot\overrightarrow{LW}=0$ : **~L~ appartient à $\mathcal{E}$**.

      Conclusion : **dans tout triangle non rectangle, les milieux des côtés, les pieds des hauteurs et les milieux des segments joignant l'orthocentre aux sommets sont sur un même cercle.** Dans certains triangles, comme les triangles isocèles, plusieurs de ces points sont confondus.

8. On a $\dfrac{b+c}{2}=\dfrac{-2+6}{2}=2$ et $\dfrac{a^2-bc}{2a}=\dfrac{36+12}{12}=4$. L'équation devient ~x^2+y^2-2x-4y=0~ : **c'est celle de la question 1) b)**.
