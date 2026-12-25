L'idée est de déplier la boîte : sur un dessin à plat, le plus court chemin est un segment.

1.
   a. Le trajet mesure ~AB+BC+CG=6+4+3=13~. **Par les arêtes, la fourmi parcourt ~13~ dm.**
   b. Le triangle $ABC$ est rectangle en $B$. D'après le théorème de Pythagore, ~AC^2=6^2+4^2=52~. L'arête $[CG]$ est perpendiculaire à la face du dessous, donc le triangle $ACG$ est rectangle en $C$ :

      $$AG^2=AC^2+CG^2=52+9=61$$

      Donc **$AG=\sqrt{61}\approx7.81$ dm**. La fourmi ne peut pas suivre ce trajet : il passe à l'intérieur de la boîte. **Aucun trajet n'est plus court**, car la ligne droite est le plus court chemin entre deux points.

2.
   a. Le point $M$ est sur $[EF]$ et ~EF=6~, donc **~x~ est dans $[0\,;6]$**. Le triangle $AEM$ est rectangle en $E$, avec ~AE=3~ et ~EM=x~ :

      $$AM=\sqrt{x^2+9}$$

      Le triangle $MFG$ est rectangle en $F$, avec ~MF=6-x~ et ~FG=BC=4~ :

      $$MG=\sqrt{(6-x)^2+16}$$

      On ajoute les deux longueurs : **$f(x)=\sqrt{x^2+9}+\sqrt{(6-x)^2+16}$**.

   b. On obtient, au centième :

      | $x$ | $0$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | $f(x)$ | $10.21$ | $9.57$ | $9.26$ | $9.24$ |

      | $x$ | $4$ | $5$ | $6$ |
      | --- | --- | --- | --- |
      | $f(x)$ | $9.47$ | $9.95$ | $10.71$ |

   c. Voici la courbe de ~f~.

      ```courbe
      x: 0 ; 7
      y: 9 ; 11
      grille: 1 ; 0.5
      axes: x = x (dm) ; y = f(x) (dm)
      f(x) = sqrt(x^2+9)+sqrt((6-x)^2+16) sur [0 ; 6]   bleu
      taille: moyenne
      description: Courbe de f sur l'intervalle de 0 à 6. Elle descend de 10.2 environ jusqu'à 9.2 environ, atteint entre x = 2 et x = 3, puis remonte jusqu'à 10.7 environ.
      ```

      On lit que ~f~ semble décroissante, puis croissante. **Le minimum semble atteint entre ~2~ et ~3~.**

3.
   a. Voici le programme complété.

      ```python
      from math import sqrt

      def f(x):
          am = sqrt(x**2 + 9)
          mg = sqrt((6 - x)**2 + 16)
          return am + mg

      x_min = 0
      m = f(0)
      for k in range(601):
          x = k * 0.01
          if f(x) < m:
              m = f(x)
              x_min = x
      print(x_min, m)
      ```

      Avec `range(601)`, la variable `k` va de ~0~ à ~600~. Comme ~600*0.01=6~, `x` va de ~0~ à ~6~ : tout l'intervalle est balayé.

   b. **Le programme donne $x\approx2.57$ et un minimum d'environ ~9.2195~ dm.** Ce n'est pas une preuve : il n'a essayé que ~601~ valeurs. Entre deux de ces valeurs, ~f(x)~ pourrait être plus petit.

4.
   a. Les deux faces à plat forment un rectangle de ~6~ dm sur ~3+4=7~ dm. Un trajet quelconque est en gris tireté, le plus court est en orange.

      ```figure
      fenetre: -1.6 ; 7.2 ; -0.9 ; 7.9
      taille: moyenne
      description: Les faces ABFE et EFGH à plat, l'une au-dessus de l'autre, attachées par l'arête EF. Elles forment un rectangle de 6 dm sur 7 dm. Un trajet gris tireté va de A à un point quelconque de EF, puis à G. Le segment orange joint A à G et coupe EF en M.
      ---
      polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(6, 3, visible=faux), point(0, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12, epaisseur=2)
      polygone(point(0, 3, visible=faux), point(6, 3, visible=faux), point(6, 7, visible=faux), point(0, 7, visible=faux), couleur="bleu", remplissage="jaune", opacite_fond=0.2, epaisseur=2)
      segment(point(0, 0, visible=faux), point(4.6, 3, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
      segment(point(4.6, 3, visible=faux), point(6, 7, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
      segment(point(0, 0, visible=faux), point(6, 7, visible=faux), couleur="orange", epaisseur=2)
      A = point(0, 0, etiquette="bas-gauche")
      B = point(6, 0, etiquette="bas-droite")
      E = point(0, 3, etiquette="gauche")
      F = point(6, 3, etiquette="droite")
      G = point(6, 7, etiquette="haut-droite")
      H = point(0, 7, etiquette="haut-gauche")
      M = point(2.571, 3, etiquette="haut-gauche")
      texte(3, -0.45, "6 dm")
      texte(-0.2, 1.5, "3 dm", ancre="droite")
      texte(-0.2, 5, "4 dm", ancre="droite")
      ```

   b. Mettre les faces à plat ne change pas les longueurs $AM$ et $MG$. Sur le dessin, le trajet de la fourmi va de $A$ à $G$ en passant par $M$. Il est au moins aussi long que le segment qui joint $A$ à $G$ : **~f(x)>=d~**.

      Ce segment est une diagonale du rectangle. D'après le théorème de Pythagore, ~d^2=6^2+7^2=85~. **Donc $d=\sqrt{85}\approx9.22$ dm.**

   c. Il y a égalité quand $M$ est sur le segment qui joint $A$ à $G$. Dans le triangle $AHG$ du dessin, $E$ est sur $[AH]$, et les droites $(EM)$ et $(HG)$ sont parallèles. Le théorème de Thalès donne :

      $$\dfrac{EM}{HG}=\dfrac{AE}{AH} \text{ donc } \dfrac{x}{6}=\dfrac{3}{7}$$

      **On obtient $x=\dfrac{18}{7}\approx2.57$**, qui est bien dans $[0\,;6]$. Le minimum de ~f~ est $\sqrt{85}$, atteint pour $x=\dfrac{18}{7}$. Le programme avait trouvé des valeurs approchées de ces deux nombres.

5. Les faces à plat forment chaque fois un rectangle, et le plus court trajet est sa diagonale.

   ```figure
   fenetre: -1.7 ; 11 ; -1.1 ; 10.2
   taille: moyenne
   description: En haut, les faces ABFE et BCGF à plat, attachées par l'arête BF : un rectangle de 10 dm sur 3 dm. En bas, les faces ADHE et EFGH à plat, attachées par l'arête EH : un rectangle de 9 dm sur 4 dm. Dans chaque rectangle, un segment orange joint A à G.
   ---
   polygone(point(0, 6.2, visible=faux), point(6, 6.2, visible=faux), point(6, 9.2, visible=faux), point(0, 9.2, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12, epaisseur=2)
   polygone(point(6, 6.2, visible=faux), point(10, 6.2, visible=faux), point(10, 9.2, visible=faux), point(6, 9.2, visible=faux), couleur="bleu", remplissage="jaune", opacite_fond=0.2, epaisseur=2)
   segment(point(0, 6.2, visible=faux), point(10, 9.2, visible=faux), couleur="orange", epaisseur=2)
   polygone(point(0, 0, visible=faux), point(3, 0, visible=faux), point(3, 4, visible=faux), point(0, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12, epaisseur=2)
   polygone(point(3, 0, visible=faux), point(9, 0, visible=faux), point(9, 4, visible=faux), point(3, 4, visible=faux), couleur="bleu", remplissage="jaune", opacite_fond=0.2, epaisseur=2)
   segment(point(0, 0, visible=faux), point(9, 4, visible=faux), couleur="orange", epaisseur=2)
   texte(-0.45, 5.8, "A")
   texte(6, 5.6, "B")
   texte(10.45, 5.8, "C")
   texte(10.45, 9.6, "G")
   texte(6, 9.75, "F")
   texte(-0.45, 9.6, "E")
   texte(-0.45, -0.4, "A")
   texte(3, -0.6, "E")
   texte(9.45, -0.4, "F")
   texte(9.45, 4.4, "G")
   texte(3, 4.55, "H")
   texte(-0.45, 4.4, "D")
   texte(3, 5.6, "6 dm")
   texte(8, 5.6, "4 dm")
   texte(-0.95, 7.7, "3 dm")
   texte(1.5, -0.6, "3 dm")
   texte(6, -0.6, "6 dm")
   texte(-0.95, 2, "4 dm")
   ```

   a. Les faces avant et droite sont attachées par l'arête $[BF]$. Elles forment un rectangle de ~6+4=10~ dm sur ~3~ dm. **Le plus court trajet mesure $\sqrt{10^2+3^2}=\sqrt{109}\approx10.44$ dm.**
   b. Les faces de gauche et du dessus sont attachées par l'arête $[EH]$. Elles forment un rectangle de ~3+6=9~ dm sur ~4~ dm. **Le plus court trajet mesure $\sqrt{9^2+4^2}=\sqrt{97}\approx9.85$ dm.**
   c. Un côté du rectangle est l'arête traversée. L'autre côté est la somme des deux autres longueurs de la boîte. Deux arêtes de même longueur donnent donc le même rectangle.

      - Dessous puis arrière : on traverse $[CD]$, de longueur ~6~, comme $[EF]$. Le plus court trajet mesure $\sqrt{85}$ dm.
      - Dessous puis droite : on traverse $[BC]$, de longueur ~4~, comme $[EH]$. Le plus court trajet mesure $\sqrt{97}$ dm.
      - Gauche puis arrière : on traverse $[DH]$, de longueur ~3~, comme $[BF]$. Le plus court trajet mesure $\sqrt{109}$ dm.

      Comme ~85<97<109~, **le plus court chemin de $A$ à $G$ mesure $\sqrt{85}\approx9.22$ dm.** Il traverse l'arête $[EF]$ ou l'arête $[CD]$.

6.
   a. À plat, les deux faces forment un rectangle de côtés ~a~ et ~b+c~. Le plus court trajet est sa diagonale. Le carré de sa longueur est :

      $$\begin{align*} &a^2+(b+c)^2 \\ &= a^2+b^2+2bc+c^2 \\ &= a^2+b^2+c^2+2bc \end{align*}$$

   b. Autour d'une arête de longueur ~b~, on trouve de même ~a^2+b^2+c^2+2ac~, et autour d'une arête de longueur ~c~, on trouve ~a^2+b^2+c^2+2ab~. Seul le dernier terme change. Il est le plus petit quand on multiplie les deux plus petites longueurs. **Règle : on ajoute les deux plus petites arêtes, et on traverse une arête de la plus grande longueur.**

      Pour la boîte, ~6^2+4^2+3^2=61~. On calcule selon la longueur de l'arête traversée.

      - Arête de ~6~ : ~61+2*4*3=61+24=85~.
      - Arête de ~4~ : ~61+2*6*3=61+36=97~.
      - Arête de ~3~ : ~61+2*6*4=61+48=109~.

      On retrouve les trois longueurs, et la plus petite vient des arêtes ~4~ et ~3~.

   c. Le rectangle mesure ~10~ cm sur ~20~ cm. **Le plus court chemin mesure $\sqrt{10^2+20^2}=\sqrt{500}=10\sqrt{5}\approx22.4$ cm.** D'après le théorème de Thalès, la distance ~x~ entre une extrémité de l'arête et le point de passage vérifie $\dfrac{x}{10}=\dfrac{10}{20}$, donc ~x=5~. **Le chemin passe par le milieu de l'arête.** Le long des arêtes, la fourmi ferait ~10+10+10=30~ cm.
