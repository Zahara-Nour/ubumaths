À quelle distance un point se trouve-t-il d'une droite ? On établit une formule qui donne la réponse, puis on l'utilise pour trouver des tangentes et des points à égale distance de deux droites. Le repère est orthonormé, d'origine ~O~.

On commence par la droite ~d~ d'équation ~3x+4y-10=0~ et le point $A(5\,;5)$. On note ~H~ le projeté orthogonal de ~A~ sur ~d~.

```figure
fenetre: -2.6 ; 7.4 ; -2.4 ; 5.8
taille: moyenne
description: Une droite d, un point A hors de cette droite, son projeté orthogonal H sur d et un autre point M de d.
---
A = point(5, 5, etiquette="haut-droite")
H = point(2, 1, etiquette="bas-gauche")
M = point(5.2, -1.4, etiquette="bas-gauche")
droite(H, M, couleur="bleu", epaisseur=2)
segment(A, H, couleur="orange", epaisseur=2)
segment(A, M, couleur="noir", trait="tirets")
angle(A, H, M, marque="carre", couleur="orange")
texte(-1.6, 4.4, "d")
```

1. Un exemple.
   a. Donner un vecteur normal $\vec{n}$ à la droite ~d~. Expliquer pourquoi il existe un nombre réel ~k~ tel que $H(5-3k\,;5-4k)$.
   b. Le point ~H~ appartient à ~d~. En déduire la valeur de ~k~, puis les coordonnées de ~H~.
   c. Calculer ~AH~.
2. Le plus court chemin. Soit ~M~ un point de ~d~.
   a. Montrer que ~AM^2=AH^2+HM^2~.
   b. En déduire que ~H~ est le point de ~d~ le plus proche de ~A~.

   La longueur ~AH~ est appelée **distance du point ~A~ à la droite ~d~**.

3. Le cas général. Soit ~d~ la droite d'équation ~ax+by+c=0~, où ~a~ et ~b~ ne sont pas tous les deux nuls, et ~A~ le point de coordonnées $(x_0\,;y_0)$.
   a. On écrit $H(x_0-ka\,;y_0-kb)$. Montrer que $k=\dfrac{ax_0+by_0+c}{a^2+b^2}$.
   b. Montrer que ~AH^2=k^2 (a^2+b^2)~. En déduire que :

      $$AH=\dfrac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}$$

   c. Retrouver avec cette formule le résultat de la question 1) c).
4. Droite et cercle. Soit $\mathcal{C}$ un cercle de centre $\Omega$ et de rayon ~R~. On note ~h~ la distance de $\Omega$ à une droite ~d~, et ~H~ le projeté orthogonal de $\Omega$ sur ~d~.
   a. Soit ~M~ un point de ~d~. Montrer que ~M~ est sur $\mathcal{C}$ si et seulement si ~HM^2=R^2-h^2~.
   b. En déduire le nombre de points communs à ~d~ et $\mathcal{C}$ lorsque ~h>R~, lorsque ~h=R~ et lorsque ~h<R~. Dans quel cas la droite ~d~ est-elle tangente au cercle ?
5. Les tangentes issues d'un point. On considère le cercle de centre ~O~ et de rayon ~3~, et le point $P(0\,;5)$.
   a. La droite d'équation ~x=0~ passe par ~P~. Est-elle tangente au cercle ?
   b. Soit ~m~ un nombre réel. Calculer la distance de ~O~ à la droite d'équation ~y=mx+5~.
   c. Déterminer les équations des tangentes au cercle qui passent par ~P~.
6. À égale distance de deux droites. On reprend la droite ~d~ d'équation ~3x+4y-10=0~. On cherche les points $M(x\,;y)$ situés à la même distance de ~d~ et de l'axe des abscisses.
   a. Montrer que ~M~ convient si et seulement si $|3x+4y-10|=5|y|$.
   b. On rappelle que $|u|=|v|$ équivaut à ~u=v~ ou ~u=-v~. En déduire que l'ensemble cherché est formé de deux droites et donner une équation de chacune.
   c. Montrer que ces deux droites sont perpendiculaires et déterminer leur point d'intersection ~I~. Vérifier que ~I~ est aussi le point d'intersection de ~d~ et de l'axe des abscisses.
