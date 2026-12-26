L'idée est de déplier la boîte : sur un dessin à plat, le plus court chemin est un segment.

1. Le point $M$ est sur $[EF]$, donc ~x~ est dans $[0\,;6]$. Le triangle $AEM$ est rectangle en $E$, avec ~AE=3~. Le triangle $MFG$ est rectangle en $F$, avec ~MF=6-x~ et ~FG=BC=4~. D'après le théorème de Pythagore :

   $$AM=\sqrt{x^2+9} \text{ et } MG=\sqrt{(6-x)^2+16}$$

   **Donc $f(x)=\sqrt{x^2+9}+\sqrt{(6-x)^2+16}$.** Voici la courbe de ~f~.

   ```courbe
   x: 0 ; 7
   y: 9 ; 11
   grille: 1 ; 0.5
   axes: x = x (dm) ; y = f(x) (dm)
   f(x) = sqrt(x^2+9)+sqrt((6-x)^2+16) sur [0 ; 6]   bleu
   taille: moyenne
   description: Courbe de f sur l'intervalle de 0 à 6. Elle descend de 10.2 environ jusqu'à 9.2 environ, atteint entre x = 2 et x = 3, puis remonte jusqu'à 10.7 environ.
   ```

   On lit que ~f~ semble décroissante, puis croissante, avec un minimum entre ~2~ et ~3~. Ce programme balaie l'intervalle $[0\,;6]$ avec un pas de ~0.01~.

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

   **Le minimum semble être environ ~9.22~ dm, atteint pour $x\approx2.57$.** Ce n'est pas une preuve : le programme n'a essayé que ~601~ valeurs.

2. Les deux faces à plat forment un rectangle de ~6~ dm sur ~3+4=7~ dm. Un trajet quelconque est en gris tireté, le plus court est en orange.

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

   Mettre les faces à plat ne change pas les longueurs $AM$ et $MG$. Le trajet de la fourmi est donc au moins aussi long que le segment qui joint $A$ à $G$ sur le dessin. On note ~d~ la longueur de ce segment, en dm : c'est une diagonale du rectangle, donc ~d^2=6^2+7^2=85~. Ainsi $f(x)\geqslant\sqrt{85}$.

   Il y a égalité quand $M$ est sur ce segment. Dans le triangle $AHG$ du dessin, $E$ est sur $[AH]$, et les droites $(EM)$ et $(HG)$ sont parallèles. Le théorème de Thalès donne :

   $$\dfrac{EM}{HG}=\dfrac{AE}{AH} \text{ donc } \dfrac{x}{6}=\dfrac{3}{7}$$

   On trouve $x=\dfrac{18}{7}$, qui est bien dans $[0\,;6]$. **Le minimum de ~f~ est $\sqrt{85}\approx9.22$ dm, atteint pour $x=\dfrac{18}{7}\approx2.57$.**

3. Trois faces contiennent $A$ : avant, gauche et dessous. Trois faces contiennent $G$ : dessus, droite et arrière. Il faut deux faces qui ont une arête commune : cela fait six passages.

   Les deux faces à plat forment toujours un rectangle. Un côté est l'arête traversée, l'autre est la somme des deux autres longueurs de la boîte. Le plus court trajet est la diagonale de ce rectangle.

   - Arête traversée de ~6~ dm : avant puis dessus par $[EF]$, ou dessous puis arrière par $[CD]$. La longueur est $\sqrt{6^2+7^2}=\sqrt{85}\approx9.22$ dm.
   - Arête traversée de ~4~ dm : gauche puis dessus par $[EH]$, ou dessous puis droite par $[BC]$. La longueur est $\sqrt{4^2+9^2}=\sqrt{97}\approx9.85$ dm.
   - Arête traversée de ~3~ dm : avant puis droite par $[BF]$, ou gauche puis arrière par $[DH]$. La longueur est $\sqrt{3^2+10^2}=\sqrt{109}\approx10.44$ dm.

   Voici deux de ces dessins à plat.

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

   **Le plus court chemin de $A$ à $G$ mesure $\sqrt{85}\approx9.22$ dm.** Il traverse l'arête $[EF]$ ou l'arête $[CD]$.

4. On déplie deux faces autour d'une arête de longueur ~a~. On obtient un rectangle de côtés ~a~ et ~b+c~. Le carré de la longueur du plus court trajet est :

   $$\begin{align*} &a^2+(b+c)^2 \\ &= a^2+b^2+2bc+c^2 \\ &= a^2+b^2+c^2+2bc \end{align*}$$

   Autour d'une arête de longueur ~b~, on trouve de même ~a^2+b^2+c^2+2ac~, et autour d'une arête de longueur ~c~, on trouve ~a^2+b^2+c^2+2ab~. Seul le dernier terme change. Il est le plus petit quand on multiplie les deux plus petites longueurs.

   **Règle : on ajoute les deux plus petites arêtes, et on traverse une arête de la plus grande longueur.** Le plus court chemin est la diagonale du rectangle obtenu.

   Pour le cube, le rectangle mesure ~10~ cm sur ~20~ cm. **Le plus court chemin mesure $\sqrt{10^2+20^2}=\sqrt{500}=10\sqrt{5}\approx22.4$ cm.** Il passe par le milieu d'une arête.
