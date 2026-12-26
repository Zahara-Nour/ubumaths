L'idée est d'exprimer l'aire avec une seule variable, la hauteur du rectangle, puis d'étudier les variations de cette fonction.

1. Le segment $[AH]$ coupe $[MN]$ en un point $K$. La droite $(MN)$ est parallèle à $(BC)$, donc $MKHQ$ est un rectangle : ~KH=MQ=x~ et ~AK=8-x~.

   On applique le théorème de Thalès dans le triangle $ABH$, puis dans le triangle $ABC$ :

   $$\dfrac{AK}{AH}=\dfrac{AM}{AB} \text{ et } \dfrac{AM}{AB}=\dfrac{MN}{BC}$$

   Donc $\dfrac{MN}{12}=\dfrac{8-x}{8}$, et ~MN=1.5(8-x)=12-1.5x~. L'aire est ~f(x)=x(12-1.5x)~. **On obtient ~f(x)=12x-1.5x^2~, avec ~x~ dans $[0\,;8]$.**

   | $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | $f(x)$ | $0$ | $10.5$ | $18$ | $22.5$ | $24$ |

   | $x$ | $5$ | $6$ | $7$ | $8$ |
   | --- | --- | --- | --- | --- |
   | $f(x)$ | $22.5$ | $18$ | $10.5$ | $0$ |

   ```courbe
   x: 0 ; 10
   y: 0 ; 26
   grille: 1 ; 2
   axes: x = x (dm) ; y = f(x) (dm²)
   f(x) = 12*x-1.5*x^2 sur [0 ; 8]   bleu
   taille: moyenne
   description: Courbe de f sur l'intervalle de 0 à 8. Elle part du point (0 ; 0), monte jusqu'au point (4 ; 24), puis redescend jusqu'au point (8 ; 0).
   ```

   On lit que ~f~ semble croissante sur $[0\,;4]$, puis décroissante sur $[4\,;8]$. **Le maximum semble être ~24~, atteint pour ~x=4~.**

2. Soit ~a~ et ~b~ deux nombres de $[0\,;8]$, avec ~a<b~. On utilise ~b^2-a^2=(b-a)(b+a)~ :

   $$\begin{align*} &f(b)-f(a) \\ &= 12b-1.5b^2-12a+1.5a^2 \\ &= 12(b-a)-1.5(b^2-a^2) \\ &= (b-a)(12-1.5(a+b)) \end{align*}$$

   Le facteur ~b-a~ est strictement positif. On cherche le signe de l'autre facteur.

   - Si ~a<b<=4~, alors ~a+b<8~, donc ~12-1.5(a+b)>0~ et ~f(a)<f(b)~ : ~f~ est strictement croissante sur $[0\,;4]$.
   - Si ~4<=a<b~, alors ~a+b>8~, donc ~12-1.5(a+b)<0~ et ~f(a)>f(b)~ : ~f~ est strictement décroissante sur $[4\,;8]$.

   ```variation
   variable: x
   domain: 0, 4, 8

   variation: f(x)
     0: 0, bottom
     4: 24, top
     8: 0, bottom
   ```

   Le maximum est ~24~, atteint pour ~x=4~, et alors ~MN=12-1.5*4=6~. **Le plus grand rectangle mesure ~6~ dm sur ~4~ dm.**

   On a ~f(2)=24-6=18~ et ~f(6)=72-54=18~. D'après le tableau de variations, l'aire est inférieure à ~18~ avant ~2~ et après ~6~, et au moins égale à ~18~ entre les deux. **Les hauteurs possibles sont les nombres de $[2\,;6]$.**

3.
   a. L'aire de la première plaque est $\dfrac{12\times8}{2}=48$ dm², et ~24~ est la moitié de ~48~, à mi-hauteur. **Résultat : le plus grand rectangle occupe la moitié du triangle, et sa hauteur est la moitié de celle du triangle.**

      Démonstration. Comme à la question 1), $\dfrac{MN}{L}=\dfrac{h-x}{h}$. Donc, pour ~x~ dans $[0\,;h]$ :

      $$f(x)=\dfrac{Lx(h-x)}{h}=Lx-\dfrac{Lx^2}{h}$$

      L'aire du triangle est $S=\dfrac{Lh}{2}$, donc $\dfrac{S}{2}=\dfrac{Lh}{4}$. On calcule la différence :

      $$\begin{align*} \dfrac{S}{2}-f(x) &= \dfrac{Lh}{4}-Lx+\dfrac{Lx^2}{h} \\ &= \dfrac{L}{h}\left(\dfrac{h^2}{4}-hx+x^2\right) \\ &= \dfrac{L}{h}\left(x-\dfrac{h}{2}\right)^2 \end{align*}$$

      Le nombre $\dfrac{L}{h}$ est positif et un carré est positif ou nul. Donc $f(x)\leqslant\dfrac{S}{2}$, avec égalité seulement pour $x=\dfrac{h}{2}$. **C'est le résultat annoncé.** Le rectangle mesure alors $\dfrac{L}{2}$ sur $\dfrac{h}{2}$.

   b. L'aire de cette plaque est $\dfrac{6\times8}{2}=24$ dm². D'après la question a), le plus grand rectangle a une aire de ~12~ dm², quel que soit le côté choisi. **Pour l'aire, les deux choix se valent.** Seule la forme change.

      - Sur l'hypoténuse : la hauteur ~h~ vérifie $\dfrac{10h}{2}=24$, donc ~h=4.8~. Le rectangle mesure ~5~ dm sur ~2.4~ dm. Son périmètre est ~2*(5+2.4)=14.8~ dm.
      - Sur le côté de ~8~ dm : la hauteur est ~6~ dm. Le rectangle mesure ~4~ dm sur ~3~ dm. Son périmètre est ~2*(4+3)=14~ dm.

4. Pour ~x=4~, on a ~KH=4~ et ~AK=8-4=4~ : $K$ est le milieu de $[AH]$. Le pli $(MN)$ est perpendiculaire à $(AH)$ et passe par son milieu : $A$ arrive en $H$.

   On a $\dfrac{AM}{AB}=\dfrac{AK}{AH}=\dfrac{1}{2}$, donc $M$ est le milieu de $[AB]$. Les droites $(MQ)$ et $(AH)$ sont parallèles. D'après le théorème de Thalès dans le triangle $ABH$, $Q$ est le milieu de $[BH]$. Le pli $(MQ)$ est perpendiculaire à $(BH)$ et passe par son milieu : $B$ arrive en $H$. De même, $P$ est le milieu de $[HC]$ et $C$ arrive en $H$. **Les trois points arrivent en $H$.**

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

   Les coins sont venus sur les triangles $HMN$, $HMQ$ et $HNP$. Comme $H$ est sur $[QP]$, ces trois triangles forment exactement le rectangle, sans trou ni superposition. Les trois coins ont donc ensemble la même aire que le rectangle. **Le rectangle occupe la moitié du triangle.**
