L'idée est d'exprimer l'aire avec une seule variable, la hauteur du rectangle, puis d'étudier les variations de cette fonction.

1. La droite $(MN)$ est parallèle à $(BC)$, et $[AH]$ est perpendiculaire à ces deux droites. Le quadrilatère $MKHQ$ est donc un rectangle, et ~KH=MQ=x~.
   a. Pour ~x=2~, on a ~AK=8-2=6~. Dans le triangle $ABH$, $(MK)$ est parallèle à $(BH)$. Dans le triangle $ABC$, $(MN)$ est parallèle à $(BC)$. Le théorème de Thalès donne :

      $$\dfrac{AK}{AH}=\dfrac{AM}{AB} \text{ et } \dfrac{AM}{AB}=\dfrac{MN}{BC}$$

      Donc $\dfrac{MN}{12}=\dfrac{6}{8}$, et $MN=12\times\dfrac{6}{8}=9$. L'aire est ~f(2)=9*2=18~. **Pour ~x=2~, le rectangle a une aire de ~18~ dm².**

   b. La hauteur du rectangle va de ~0~ à ~8~ dm : **~x~ est dans $[0\,;8]$**. Cette fois ~AK=8-x~, donc :

      $$\begin{align*} MN &= 12\times\dfrac{8-x}{8} \\ &= 1.5(8-x) \\ &= 12-1.5x \end{align*}$$

      L'aire est ~f(x)=x(12-1.5x)~, soit **~f(x)=12x-1.5x^2~**.

   c. On trouve ~f(0)=0~ et ~f(8)=96-96=0~. **Le rectangle est aplati** : pour ~x=0~, il est réduit au segment $[BC]$ ; pour ~x=8~, il est réduit au segment $[AH]$.

2.
   a. On remplace ~x~ par chaque valeur.

      | $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $f(x)$ | $0$ | $10.5$ | $18$ | $22.5$ | $24$ |

      | $x$ | $5$ | $6$ | $7$ | $8$ |
      | --- | --- | --- | --- | --- |
      | $f(x)$ | $22.5$ | $18$ | $10.5$ | $0$ |

   b. Voici la courbe de ~f~.

      ```courbe
      x: 0 ; 10
      y: 0 ; 26
      grille: 1 ; 2
      axes: x = x (dm) ; y = f(x) (dm²)
      f(x) = 12*x-1.5*x^2 sur [0 ; 8]   bleu
      taille: moyenne
      description: Courbe de f sur l'intervalle de 0 à 8. Elle part du point (0 ; 0), monte jusqu'au point (4 ; 24), puis redescend jusqu'au point (8 ; 0).
      ```

      On lit que ~f~ semble croissante sur $[0\,;4]$, puis décroissante sur $[4\,;8]$. **L'aire semble la plus grande pour ~x=4~**, où elle vaut ~24~ dm².

3.
   a. On regroupe, puis on utilise ~b^2-a^2=(b-a)(b+a)~ :

      $$\begin{align*} &f(b)-f(a) \\ &= 12b-1.5b^2-12a+1.5a^2 \\ &= 12(b-a)-1.5(b^2-a^2) \\ &= 12(b-a)-1.5(b-a)(b+a) \\ &= (b-a)(12-1.5(a+b)) \end{align*}$$

   b. Comme ~a<b~, le facteur ~b-a~ est strictement positif. Le signe de ~f(b)-f(a)~ est donc celui de ~12-1.5(a+b)~.

      - Si ~a<b<=4~, alors ~a+b<8~, donc ~1.5(a+b)<12~. Le second facteur est positif et ~f(a)<f(b)~ : **~f~ est strictement croissante sur $[0\,;4]$.**
      - Si ~4<=a<b~, alors ~a+b>8~, donc ~1.5(a+b)>12~. Le second facteur est négatif et ~f(a)>f(b)~ : **~f~ est strictement décroissante sur $[4\,;8]$.**

   c. Voici le tableau de variations.

      ```variation
      variable: x
      domain: 0, 4, 8

      variation: f(x)
        0: 0, bottom
        4: 24, top
        8: 0, bottom
      ```

      Le maximum de ~f~ est ~24~, atteint pour ~x=4~. Alors ~MN=12-1.5*4=6~. **Le plus grand rectangle mesure ~6~ dm sur ~4~ dm, et son aire est ~24~ dm².**

      L'aire du triangle est $\dfrac{12\times8}{2}=48$ dm². **Le plus grand rectangle occupe la moitié du triangle.**

   d. On développe :

      $$\begin{align*} &24-1.5(x-4)^2 \\ &= 24-1.5(x^2-8x+16) \\ &= 24-1.5x^2+12x-24 \\ &= 12x-1.5x^2 \end{align*}$$

      Donc ~f(x)=24-1.5(x-4)^2~. Un carré est toujours positif ou nul : on retire à ~24~ un nombre positif ou nul, donc ~f(x)<=24~. On ne retire rien quand ~x-4=0~. **On retrouve le maximum ~24~, atteint pour ~x=4~ seulement.**

4.
   a. On a ~f(6)=72-54=18~, et on sait que ~f(2)=18~.

      - Sur $[0\,;4]$, ~f~ est strictement croissante et ~f(2)=18~ : l'aire est d'au moins ~18~ quand ~2<=x<=4~.
      - Sur $[4\,;8]$, ~f~ est strictement décroissante et ~f(6)=18~ : l'aire est d'au moins ~18~ quand ~4<=x<=6~.

      **Les hauteurs possibles sont les nombres de $[2\,;6]$.**

   b. Le rectangle est un carré quand ~MN=MQ~, c'est-à-dire ~12-1.5x=x~. On obtient ~2.5x=12~, donc ~x=4.8~. **Le carré a pour hauteur ~4.8~ dm et pour aire ~4.8^2=23.04~ dm².**

      Comme ~23.04<24~, **ce n'est pas le plus grand rectangle**. Mais ~23.04/24=0.96~ : le carré atteint ~96~ % de l'aire maximale.

5.
   a. Le raisonnement de la question 1) reste valable, avec ~AK=h-x~. On a $\dfrac{MN}{L}=\dfrac{h-x}{h}$, donc $MN=\dfrac{L(h-x)}{h}$. On multiplie par la hauteur ~x~ : **$f(x)=\dfrac{Lx(h-x)}{h}$**.
   b. On développe l'expression proposée :

      $$\begin{align*} &\dfrac{Lh}{4}-\dfrac{L}{h}\left(x-\dfrac{h}{2}\right)^2 \\ &= \dfrac{Lh}{4}-\dfrac{L}{h}\left(x^2-hx+\dfrac{h^2}{4}\right) \\ &= \dfrac{Lh}{4}-\dfrac{Lx^2}{h}+Lx-\dfrac{Lh}{4} \\ &= Lx-\dfrac{Lx^2}{h} \\ &= \dfrac{Lx(h-x)}{h} \end{align*}$$

      C'est bien ~f(x)~. Le nombre $\dfrac{L}{h}$ est positif, et un carré est positif ou nul. Donc $f(x)\leqslant\dfrac{Lh}{4}$, avec égalité seulement pour $x=\dfrac{h}{2}$.

      Or $S=\dfrac{Lh}{2}$. **L'aire maximale est $\dfrac{S}{2}$, la moitié de l'aire du triangle. Elle est atteinte à mi-hauteur.** Le rectangle mesure alors $\dfrac{L}{2}$ sur $\dfrac{h}{2}$.

   c. L'aire de cette plaque est $\dfrac{6\times8}{2}=24$ dm².

      - Sur l'hypoténuse : la base est ~10~ dm. La hauteur ~h~ vérifie $\dfrac{10h}{2}=24$, donc ~h=4.8~. Le plus grand rectangle mesure **~5~ dm sur ~2.4~ dm**. Son aire est ~5*2.4=12~ dm² et son périmètre ~2*(5+2.4)=14.8~ dm.
      - Sur le côté de ~8~ dm : la hauteur est l'autre côté de l'angle droit, ~6~ dm. Le plus grand rectangle mesure **~4~ dm sur ~3~ dm**. Son aire est ~4*3=12~ dm² et son périmètre ~2*(4+3)=14~ dm.

      **Les deux rectangles ont la même aire, la moitié de celle du triangle, mais pas le même périmètre.**

6.
   a. Pour ~x=4~, on a ~KH=4~ et ~AK=8-4=4~. Comme $K$ est sur $[AH]$, **$K$ est le milieu de $[AH]$**.

      Plier le long de $[MN]$, c'est faire une symétrie d'axe $(MN)$. La droite $(AH)$ est perpendiculaire à $(MN)$, et $K$ est le milieu de $[AH]$. **Le point $A$ arrive donc en $H$.**

   b. D'après la question 1), $\dfrac{AM}{AB}=\dfrac{AK}{AH}=\dfrac{1}{2}$ : le point $M$ est le milieu de $[AB]$. Dans le triangle $ABH$, les droites $(MQ)$ et $(AH)$ sont parallèles. Le théorème de Thalès donne $\dfrac{BQ}{BH}=\dfrac{BM}{BA}=\dfrac{1}{2}$ : **$Q$ est le milieu de $[BH]$**.

      Le pli $(MQ)$ est perpendiculaire à $(BH)$ et passe par son milieu : **$B$ arrive en $H$**. De même, $P$ est le milieu de $[HC]$, donc **$C$ arrive aussi en $H$**.

   c. Après le pliage, les coins $AMN$, $BMQ$ et $CNP$ sont venus sur les triangles $HMN$, $HMQ$ et $HNP$.

      ```figure
      fenetre: -1 ; 13 ; -1 ; 9
      taille: moyenne
      description: Le triangle ABC, en tirets, et le rectangle MNPQ de hauteur 4. Les trois coins sont repliés dans le rectangle. Le coin A est venu sur le triangle HMN, en bleu ; le coin B sur le triangle HMQ, en orange ; le coin C sur le triangle HNP, en jaune. Ces trois triangles forment le rectangle. K est le milieu de AH, Q celui de BH, P celui de HC.
      ---
      polygone(point(5, 0, visible=faux), point(2.5, 4, visible=faux), point(8.5, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.3)
      polygone(point(5, 0, visible=faux), point(2.5, 4, visible=faux), point(2.5, 0, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.35)
      polygone(point(5, 0, visible=faux), point(8.5, 4, visible=faux), point(8.5, 0, visible=faux), couleur="jaune", remplissage="jaune", opacite_fond=0.35)
      polygone(point(2.5, 4, visible=faux), point(8.5, 4, visible=faux), point(8.5, 0, visible=faux), point(2.5, 0, visible=faux), couleur="noir", epaisseur=2, opacite_fond=0)
      segment(point(5, 8, visible=faux), point(2.5, 4, visible=faux), couleur="bleu", trait="tirets")
      segment(point(5, 8, visible=faux), point(8.5, 4, visible=faux), couleur="bleu", trait="tirets")
      segment(point(0, 0, visible=faux), point(2.5, 4, visible=faux), couleur="orange", trait="tirets")
      segment(point(0, 0, visible=faux), point(2.5, 0, visible=faux), couleur="orange", trait="tirets")
      segment(point(12, 0, visible=faux), point(8.5, 4, visible=faux), couleur="jaune", trait="tirets")
      segment(point(12, 0, visible=faux), point(8.5, 0, visible=faux), couleur="jaune", trait="tirets")
      segment(point(5, 8, visible=faux), point(5, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(5, 0, visible=faux), point(2.5, 4, visible=faux), couleur="noir")
      segment(point(5, 0, visible=faux), point(8.5, 4, visible=faux), couleur="noir")
      A = point(5, 8, etiquette="haut")
      B = point(0, 0, etiquette="bas-gauche")
      C = point(12, 0, etiquette="bas-droite")
      H = point(5, 0, etiquette="bas")
      K = point(5, 4, etiquette="haut-droite")
      M = point(2.5, 4, etiquette="haut-gauche")
      N = point(8.5, 4, etiquette="haut-droite")
      P = point(8.5, 0, etiquette="bas")
      Q = point(2.5, 0, etiquette="bas")
      ```

      Le point $H$ est sur le côté $[QP]$ du rectangle. Les segments $[HM]$ et $[HN]$ partagent donc le rectangle en ces trois triangles : **les coins le recouvrent exactement, sans trou ni superposition.**

      Le triangle $ABC$ est formé du rectangle et des trois coins, qui ont ensemble la même aire que le rectangle. **On retrouve que le rectangle occupe la moitié du triangle.**

      Remarque : pour ~x=2~, l'aire du rectangle est ~18~ dm² et celle des coins est ~48-18=30~ dm². Les coins recouvrent encore le rectangle, mais ils débordent.
