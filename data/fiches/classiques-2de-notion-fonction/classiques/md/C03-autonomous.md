Une rampe de skate a pour profil la courbe de la fonction ~f~ définie sur $[0\,;1]$ par ~f(x)=x^2~. Le repère est orthonormé et l'unité est le mètre. La rampe va du point $A(0\,;0)$ au point $B(1\,;1)$. Pour mesurer sa longueur, on joint des points de la courbe par des segments : on obtient une **ligne brisée**. Voici celle qui passe par le point ~C~ de la courbe, d'abscisse ~0.5~.

```figure
fenetre: -0.2 ; 1.25 ; -0.18 ; 1.15
axes: oui
graduations: 0.5
taille: moyenne
description: La courbe de f, de A à B, et la ligne brisée formée des segments AC et CB. Le point C est sur la courbe, un peu au-dessus de l'axe des abscisses.
---
pour i de 0 a 30:
    P[i] = point(i/30, (i/30)^2, visible=faux)
pour i de 0 a 29:
    segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
A = point(0, 0, etiquette="haut-gauche")
C = point(0.5, 0.25, etiquette="bas-droite")
B = point(1, 1, etiquette="droite")
segment(A, C, couleur="orange", epaisseur=2)
segment(C, B, couleur="orange", epaisseur=2)
```

On admet que chaque ligne brisée est plus courte que la courbe, et que l'on s'approche autant que l'on veut de la longueur de la courbe en prenant assez de segments, tous petits.

1. Calculer, au millième, la longueur ~AB~, celle de la ligne brisée ~ACB~, puis celle de la ligne brisée à quatre segments qui joint les points d'abscisses ~0~, ~0.25~, ~0.5~, ~0.75~ et ~1~. Expliquer pourquoi la longueur ne peut pas diminuer quand on ajoute un point de la courbe entre deux points voisins.
2. Déterminer la longueur du segment qui joint les points de la courbe d'abscisses ~x~ et ~x+p~, avec ~p>0~. Écrire une fonction Python `longueur(a, b, n)` qui renvoie la longueur de la ligne brisée formée de `n` segments, entre les points d'abscisses `a` et `b`, quand les abscisses des points sont régulièrement espacées. Quelle semble être la longueur de la rampe, au millimètre près ?
3. Pour contrôler le programme, on l'applique à la fonction ~g~ définie sur $[0\,;0.5]$ par $g(x)=\sqrt{1-x^2}$. Montrer que la courbe de ~g~ est un douzième d'un cercle de rayon ~1~. Que doit-on trouver en multipliant par ~6~ le résultat du programme ? Le vérifier.
4. On relie ~A~ à ~B~ par un escalier dont toutes les marches ont la même largeur et la même hauteur. Voici l'escalier à ~4~ marches (en bleu) et l'escalier à ~8~ marches (en orange).

   ```figure
   fenetre: -0.15 ; 1.2 ; -0.12 ; 1.12
   taille: moyenne
   description: Le segment AB et deux escaliers qui vont de A à B, l'un à 4 marches, l'autre à 8 marches. Les marches sont horizontales puis verticales, sous le segment.
   ---
   pour i de 0 a 3:
       segment(point(i/4, i/4, visible=faux), point((i+1)/4, i/4, visible=faux), couleur="bleu", epaisseur=3)
       segment(point((i+1)/4, i/4, visible=faux), point((i+1)/4, (i+1)/4, visible=faux), couleur="bleu", epaisseur=3)
   pour i de 0 a 7:
       segment(point(i/8, i/8, visible=faux), point((i+1)/8, i/8, visible=faux), couleur="orange", epaisseur=2)
       segment(point((i+1)/8, i/8, visible=faux), point((i+1)/8, (i+1)/8, visible=faux), couleur="orange", epaisseur=2)
   A = point(0, 0, etiquette="gauche")
   B = point(1, 1, etiquette="droite")
   segment(A, B, couleur="noir", epaisseur=2)
   ```

   Avec un million de marches, on ne distingue plus à l'œil l'escalier du segment $[AB]$. Comparer leurs longueurs. Pourquoi la méthode qui marche avec les lignes brisées échoue-t-elle avec l'escalier ?
