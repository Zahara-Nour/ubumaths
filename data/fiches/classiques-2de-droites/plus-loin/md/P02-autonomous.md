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

1. Utiliser la formule.
   a. Voici un polygone. Calculer son aire avec la formule de Pick.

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

   b. Retrouver cette aire sans la formule, en découpant.
2. Démontrer la formule pour des polygones simples.
   a. Un rectangle a ses côtés le long du quadrillage. Ils mesurent ~m~ et ~n~, deux entiers strictement positifs. Exprimer ~I~ et ~B~ en fonction de ~m~ et ~n~, puis démontrer la formule de Pick pour ce rectangle.
   b. On considère le triangle rectangle de sommets $(0\,;0)$, $(12\,;0)$ et $(12\,;8)$. Trouver par le calcul les nœuds de son hypoténuse. En déduire ~B~, puis ~I~, sans compter les nœuds intérieurs un par un. Vérifier la formule. *Indication.* Compléter le triangle pour former un rectangle.
   c. Démontrer la formule de Pick pour tout triangle rectangle dont les côtés de l'angle droit suivent le quadrillage. On notera ~m~ et ~n~ leurs longueurs, et ~k~ le nombre de nœuds de l'hypoténuse situés entre ses extrémités.
3. Passer aux autres polygones.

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

   a. On colle deux polygones le long d'un côté qui porte ~k~ nœuds entre ses extrémités. On note $I_1$ et $B_1$ les nombres du premier polygone, $I_2$ et $B_2$ ceux du second. Démontrer que les nombres de Pick s'ajoutent. En déduire que, si la formule de Pick est vraie pour deux des trois polygones, elle est vraie aussi pour le troisième.
   b. Placer le triangle de sommets $(0\,;0)$, $(6\,;2)$ et $(2\,;5)$ dans un rectangle de ~6~ sur ~5~. Expliquer, sans compter de nœuds, pourquoi la formule de Pick est vraie pour ce triangle. Calculer son aire, puis contrôler en comptant ~I~ et ~B~.
   c. **On admet** que tout polygone dont les sommets sont des nœuds s'obtient à partir de rectangles et de triangles rectangles, dont les côtés de l'angle droit suivent le quadrillage, en collant ou en retirant des morceaux. Le côté commun est parfois remplacé par plusieurs côtés qui se suivent : le calcul de la question a) est le même. Que peut-on conclure ? Dans ce raisonnement, qu'a-t-on démontré, et qu'a-t-on admis ?
4. Pas de triangle équilatéral. On suppose qu'il existe un triangle équilatéral dont les trois sommets sont des nœuds. On note ~c~ la longueur de son côté. **On admet** que $\sqrt{3}$ est un nombre irrationnel.
   a. Montrer que ~c^2~ est un nombre entier, puis exprimer l'aire du triangle en fonction de ~c~.
   b. À l'aide de la formule de Pick, trouver une contradiction. Conclure.
