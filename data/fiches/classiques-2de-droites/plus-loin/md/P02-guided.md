Peut-on calculer une aire en comptant des points ? En 1899, le mathématicien autrichien Georg Pick publie une formule étonnante. On va l'utiliser, puis comprendre pourquoi elle est vraie.

**Les mots.** Sur un quadrillage, un **nœud** est un point dont les deux coordonnées sont entières. L'unité de longueur est le côté d'un carreau, et l'unité d'aire est un carreau. On étudie les polygones dont tous les sommets sont des nœuds, qui n'ont pas de trou et dont le bord ne se recoupe pas. On note ~I~ le nombre de nœuds strictement à l'intérieur du polygone, et ~B~ le nombre de nœuds sur son bord, sommets compris.

**Le théorème de Pick.** L'aire $\mathcal{A}$ d'un tel polygone est donnée par la formule :

$$\mathcal{A}=I+\dfrac{B}{2}-1$$

*Exemple.* Voici le triangle de sommets $(0\,;0)$, $(4\,;0)$ et $(2\,;3)$.

```figure
fenetre: -1 ; 5 ; -1 ; 4
taille: moyenne
axes: non
grille: 1
description: Sur un quadrillage, le triangle de sommets (0 ; 0), (4 ; 0) et (2 ; 3). Les nœuds intérieurs sont orange, les nœuds du bord sont bleus, les autres sont gris.
---
polygone(point(0, 0, visible=faux), point(4, 0, visible=faux), point(2, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
pour i de 0 a 4:
    pour j de 0 a 3:
        point(i, j, couleur="gris", etiquette="aucune")
pour i de 0 a 4:
    point(i, 0, couleur="bleu", etiquette="aucune")
point(2, 3, couleur="bleu", etiquette="aucune")
pour i de 1 a 3:
    point(i, 1, couleur="orange", etiquette="aucune")
point(2, 2, couleur="orange", etiquette="aucune")
```

À l'intérieur, en orange, il y a ~3~ nœuds sur la première ligne et ~1~ sur la deuxième : ~I=4~. Sur le bord, en bleu, il y a les ~5~ nœuds de la base et le sommet du haut ; les deux autres côtés ne passent par aucun autre nœud. Donc ~B=6~. La formule donne $\mathcal{A}=4+\dfrac{6}{2}-1=6$. C'est bien l'aire du triangle : sa base mesure ~4~ et sa hauteur ~3~, donc $\dfrac{4\times3}{2}=6$.

On appelle **nombre de Pick** d'un polygone le nombre $I+\dfrac{B}{2}-1$. Le théorème dit qu'il est toujours égal à l'aire.

1. Compter des nœuds.
   a. Vérifier la formule pour le rectangle de sommets $(0\,;0)$, $(4\,;0)$, $(4\,;3)$ et $(0\,;3)$, puis pour le triangle rectangle de sommets $(0\,;0)$, $(4\,;0)$ et $(0\,;3)$.
   b. Voici un polygone. Compter ~I~ et ~B~, puis calculer son aire avec la formule de Pick.

      ```figure
      fenetre: -1.4 ; 9.6 ; -1 ; 6
      taille: grande
      axes: non
      grille: 1
      description: Sur un quadrillage dont les nœuds sont marqués, le polygone de sommets (0 ; 0), (6 ; 0), (8 ; 4), (4 ; 3) et (1 ; 5).
      ---
      polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(8, 4, visible=faux), point(4, 3, visible=faux), point(1, 5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
      pour i de 0 a 8:
          pour j de 0 a 5:
              point(i, j, couleur="gris", etiquette="aucune")
      texte(-0.5, -0.45, "(0 ; 0)")
      texte(6, -0.45, "(6 ; 0)")
      texte(8.7, 4.4, "(8 ; 4)")
      texte(4, 2.5, "(4 ; 3)")
      texte(1, 5.45, "(1 ; 5)")
      ```

   c. Retrouver cette aire sans la formule. On placera le polygone dans un rectangle de ~8~ sur ~5~, et on retirera des triangles rectangles et un petit rectangle.
2. Démontrer la formule pour un rectangle. Ses côtés suivent le quadrillage et mesurent ~m~ et ~n~, deux entiers strictement positifs.
   a. Montrer que $I=(m-1)(n-1)$.
   b. Montrer que $B=2(m+n)$.
   c. Calculer le nombre de Pick de ce rectangle. Conclure.
3. Démontrer la formule pour un triangle rectangle. Les côtés de l'angle droit suivent le quadrillage.
   a. On commence par le triangle de sommets $(0\,;0)$, $(12\,;0)$ et $(12\,;8)$. Donner l'équation réduite de la droite qui porte l'hypoténuse. Trouver les nœuds de l'hypoténuse situés entre ses extrémités. En déduire ~B~.
   b. Le rectangle de ~12~ sur ~8~ est formé de deux triangles comme celui-ci. Ils sont symétriques par rapport au centre du rectangle. Combien ce rectangle a-t-il de nœuds intérieurs ? En déduire ~I~ pour le triangle, puis vérifier la formule de Pick.
   c. Cas général. Les côtés de l'angle droit mesurent ~m~ et ~n~, et l'hypoténuse porte ~k~ nœuds entre ses extrémités. Montrer que $I=\dfrac{(m-1)(n-1)-k}{2}$ et ~B=m+n+1+k~. Calculer le nombre de Pick. Conclure.
4. Passer aux autres polygones.

   **Un outil : coller deux polygones.** On prend deux polygones qui ont un côté commun, et aucun autre point commun. On les **colle** : on efface le côté commun, sauf ses extrémités, et on obtient un seul polygone.

   *Exemple.* On colle le rectangle bleu et le triangle orange. Le côté commun va de $(2\,;0)$ à $(2\,;3)$. Entre ses extrémités, il porte ~2~ nœuds.

   ```figure
   fenetre: -1 ; 5 ; -1 ; 4
   taille: moyenne
   axes: non
   grille: 1
   description: Sur un quadrillage, un rectangle bleu de 2 sur 3 et un triangle rectangle orange. Ils ont un côté commun vertical, de longueur 3.
   ---
   polygone(point(0, 0, visible=faux), point(2, 0, visible=faux), point(2, 3, visible=faux), point(0, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.2, epaisseur=2)
   polygone(point(2, 0, visible=faux), point(4, 0, visible=faux), point(2, 3, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.2, epaisseur=2)
   pour i de 0 a 4:
       pour j de 0 a 3:
           point(i, j, couleur="gris", etiquette="aucune")
   ```

   | polygone | $I$ | $B$ | nombre de Pick |
   | --- | --- | --- | --- |
   | rectangle | $2$ | $10$ | $6$ |
   | triangle | $1$ | $6$ | $3$ |
   | après collage | $5$ | $10$ | $9$ |

   Les ~2~ nœuds situés entre les extrémités du côté commun étaient sur le bord des deux polygones : après collage, ils sont à l'intérieur. Les deux extrémités étaient aussi sur les deux bords : elles restent sur le bord du nouveau polygone.

   **Retirer** un morceau est l'opération inverse : si on retire le triangle, on retrouve le rectangle.

   a. On colle deux polygones le long d'un côté qui porte ~k~ nœuds entre ses extrémités. On note $I_1$ et $B_1$ les nombres du premier polygone, $I_2$ et $B_2$ ceux du second. Expliquer pourquoi, après collage, on a $I=I_1+I_2+k$ et $B=B_1+B_2-2k-2$.
   b. Montrer que le nombre de Pick du polygone obtenu est la somme des deux nombres de Pick. En déduire que, si la formule de Pick est vraie pour deux des trois polygones, elle est vraie aussi pour le troisième.
   c. Placer le triangle de sommets $(0\,;0)$, $(6\,;2)$ et $(2\,;5)$ dans un rectangle de ~6~ sur ~5~. Expliquer, sans compter de nœuds, pourquoi la formule de Pick est vraie pour ce triangle. Calculer son aire, puis contrôler en comptant ~I~ et ~B~.
   d. **On admet** que tout polygone dont les sommets sont des nœuds s'obtient à partir de rectangles et de triangles rectangles, dont les côtés de l'angle droit suivent le quadrillage, en collant ou en retirant des morceaux. Le côté commun est parfois remplacé par plusieurs côtés qui se suivent : le calcul de la question a) est le même. Que peut-on conclure ? Dans ce raisonnement, qu'a-t-on démontré, et qu'a-t-on admis ?
5. Le plus petit triangle.
   a. Avec la formule de Pick, montrer que l'aire d'un triangle dont les sommets sont des nœuds est au moins $\dfrac{1}{2}$. Dans quel cas est-elle égale à $\dfrac{1}{2}$ ?
   b. On considère le triangle de sommets $(0\,;0)$, $(5\,;2)$ et $(13\,;5)$. Montrer que le point $(5\,;2)$ est au-dessus de la droite qui passe par les deux autres sommets. Calculer l'aire de ce triangle. On utilisera les points $H(5\,;0)$, $K(13\,;0)$ et $L(13\,;2)$.
   c. Le plus long côté de ce triangle mesure presque ~14~. Combien le triangle a-t-il pourtant de nœuds, à l'intérieur et sur son bord ?
6. Pas de triangle équilatéral. On suppose qu'il existe un triangle équilatéral dont les trois sommets sont des nœuds. On note ~c~ la longueur de son côté. **On admet** que $\sqrt{3}$ est un nombre irrationnel.
   a. Expliquer pourquoi ~c^2~ est un nombre entier.
   b. Montrer que l'aire du triangle est $\dfrac{c^2\sqrt{3}}{4}$.
   c. D'après la formule de Pick, pourquoi le double de l'aire est-il un nombre entier ? Trouver une contradiction, puis conclure.
