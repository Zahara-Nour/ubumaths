En 1889, le mathématicien Joseph Bertrand pose cette question. On trace une corde « au hasard » dans un cercle. Quelle est la probabilité qu'elle soit plus longue que le côté du triangle équilatéral inscrit dans ce cercle ? On prend un cercle de centre ~O~ et de rayon ~1~, et un triangle équilatéral ~ABC~ dont les sommets sont sur ce cercle.

```figure
fenetre: -1.35 ; 1.35 ; -1.25 ; 1.3
taille: petite
description: Un cercle de centre O et un triangle équilatéral ABC, en bleu, dont les sommets sont sur le cercle. Deux autres cordes sont tracées en tirets orange : une plus longue que le côté du triangle, une plus courte.
---
O = point(0, 0, etiquette="bas")
A = point(0, 1, etiquette="haut")
B = point(-0.866, -0.5, etiquette="bas-gauche")
C = point(0.866, -0.5, etiquette="bas-droite")
cercle(O, rayon=1, couleur="noir")
polygone(A, B, C, couleur="bleu", epaisseur=2)
segment(point(-0.966, 0.259, visible=faux), point(0.5, -0.866, visible=faux), couleur="orange", trait="tirets")
segment(point(0.985, 0.174, visible=faux), point(0.5, 0.866, visible=faux), couleur="orange", trait="tirets")
```

On dira qu'une corde est **longue** si elle est strictement plus longue que le côté du triangle ~ABC~.

**Un point au hasard sur un cercle.** Aucun endroit du cercle n'est favorisé : la probabilité que le point tombe sur un arc est égale à la longueur de cet arc, divisée par la longueur du cercle entier. Par exemple, il tombe sur un quart de cercle donné avec la probabilité $\dfrac{1}{4}$.

**Un point au hasard dans un disque.** Aucun endroit du disque n'est favorisé : la probabilité que le point tombe dans une partie du disque est égale à l'aire de cette partie, divisée par l'aire du disque entier. Par exemple, il tombe dans un demi-disque donné avec la probabilité $\dfrac{1}{2}$.

**Un point au hasard sur un segment.** C'est la même idée avec des longueurs : si le segment a pour longueur ~1~, la distance entre une extrémité et le point suit la loi uniforme sur $[0\,;1]$.

**Une corde et son milieu.** Soit $[MN]$ une corde qui n'est pas un diamètre, et ~I~ son milieu. Le triangle ~OMN~ est isocèle en ~O~, donc la droite $(OI)$ est perpendiculaire à la corde : ~OI~ est la distance du centre à la corde. Dans l'autre sens, si l'on choisit un point ~I~ à l'intérieur du cercle, différent de ~O~, une seule corde a pour milieu ~I~ : elle est perpendiculaire à $(OI)$. Le cas ~I=O~ a une probabilité nulle dans les tirages de cet exercice.

```figure
fenetre: -1.35 ; 1.35 ; -1.25 ; 1.3
taille: petite
description: Un cercle de centre O et une corde MN, en bleu. I est le milieu de la corde. Le segment OI, en orange, est perpendiculaire à la corde.
---
O = point(0, 0, etiquette="bas")
M = point(-0.9165, 0.4, etiquette="gauche")
N = point(0.9165, 0.4, etiquette="droite")
I = point(0, 0.4, etiquette="haut")
cercle(O, rayon=1, couleur="noir")
segment(M, N, couleur="bleu", epaisseur=2)
segment(O, I, couleur="orange", epaisseur=2)
angle(O, I, N, marque="carre", couleur="orange")
```

1. **Reconnaître une corde longue.** Montrer que le côté du triangle ~ABC~ mesure $\sqrt{3}$. Exprimer la longueur d'une corde en fonction de sa distance ~d~ au centre, puis montrer qu'une corde est longue si et seulement si $d<\dfrac{1}{2}$.
2. **Trois tirages.** Calculer la probabilité que la corde soit longue dans chacun des cas suivants.
   a. **Les deux extrémités.** On choisit deux points ~M~ et ~N~ au hasard sur le cercle, de façon indépendante, puis on trace la corde $[MN]$. On pourra faire tourner le triangle jusqu'à ce que ~A~ soit en ~M~.
   b. **Un rayon, puis un point.** On choisit au hasard un rayon du cercle, puis un point ~I~ au hasard sur ce rayon, et on trace la corde de milieu ~I~.
   c. **Le milieu dans le disque.** On choisit un point ~I~ au hasard dans le disque, puis on trace la corde de milieu ~I~.
3. **Qui a raison ?** On note ~D~ la distance du centre à la corde.
   a. L'un des trois calculs est-il faux ? Que répondre à la question de Bertrand ?
   b. Déterminer la densité de ~D~, puis son espérance, dans le deuxième tirage et dans le troisième. Comparer et expliquer la différence.
   c. Dans le deuxième tirage, la longueur moyenne de la corde est la valeur moyenne, sur $[0\,;1]$, de la fonction $x\mapsto2\sqrt{1-x^2}$. On ne connaît pas de primitive de cette fonction : calculer cette longueur moyenne en reconnaissant une aire.
4. **Le même piège avec des carrés.** Une machine découpe des carrés dont le côté, en cm, est « au hasard » entre ~0~ et ~2~. On note ~X~ le côté du carré et ~Y~ son aire, en cm². Une personne suppose que ~X~ suit la loi uniforme sur $[0\,;2]$ ; une autre, que ~Y~ suit la loi uniforme sur $[0\,;4]$. Calculer, dans chaque cas, la probabilité que le côté mesure au plus ~1~ cm. Si ~X~ suit la loi uniforme sur $[0\,;2]$, quelle est la fonction de répartition de ~Y~ ? Conclure.
