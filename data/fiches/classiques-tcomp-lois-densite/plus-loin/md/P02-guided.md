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

1. **Reconnaître une corde longue.**
   a. Calculer la distance du centre ~O~ au côté $[BC]$, puis montrer que $BC=\sqrt{3}$. On pourra utiliser l'angle $\widehat{BOC}$ et le milieu ~H~ de $[BC]$.
   b. Soit $[MN]$ une corde à la distance ~d~ du centre, avec $0\leqslant d<1$. Montrer que :

      $$MN=2\sqrt{1-d^2}$$

   c. En déduire que la corde $[MN]$ est longue si et seulement si $d<\dfrac{1}{2}$.
2. **Premier tirage : les deux extrémités.** On choisit deux points ~M~ et ~N~ au hasard sur le cercle, de façon indépendante, puis on trace la corde $[MN]$. Le point ~M~ étant placé, on fait tourner le triangle jusqu'à ce que ~A~ soit en ~M~.
   a. Les points ~A~, ~B~ et ~C~ partagent le cercle en trois arcs. Donner leur longueur. Sur lequel ~N~ doit-il tomber pour que la corde soit longue ?
   b. En déduire la probabilité que la corde soit longue.
3. **Deuxième tirage : un rayon, puis un point.** On choisit au hasard un rayon $[OR]$ du cercle, puis un point ~I~ au hasard sur ce rayon. On trace la corde de milieu ~I~. On note ~D~ la distance du centre à la corde : ~D=OI~.
   a. Quelle est la loi de ~D~ ? En déduire la probabilité que la corde soit longue.
   b. La longueur moyenne de la corde est la valeur moyenne, sur $[0\,;1]$, de la fonction $x\mapsto2\sqrt{1-x^2}$. On ne connaît pas de primitive de cette fonction. Reconnaître la courbe d'équation $y=\sqrt{1-x^2}$, pour ~x~ dans $[0\,;1]$, et en déduire cette longueur moyenne. La comparer au côté du triangle.
4. **Troisième tirage : le milieu dans le disque.** On choisit un point ~I~ au hasard dans le disque, puis on trace la corde de milieu ~I~. On note encore ~D=OI~.
   a. Soit ~x~ un réel de $[0\,;1]$. Montrer que $P(D\leqslant x)=x^2$. En déduire la probabilité que la corde soit longue.
   b. Déterminer la densité ~f~ de ~D~ sur $[0\,;1]$, puis calculer $E(D)$. Comparer avec la distance moyenne au centre du deuxième tirage et expliquer la différence.
5. **Qui a raison ?**
   a. Les trois tirages donnent trois probabilités différentes. L'un des calculs est-il faux ? Que répondre à la question de Bertrand ?
   b. Les fonctions Python `tirage1` et `tirage3` simulent le premier et le troisième tirage. Chacune renvoie la distance du centre à la corde. Le centre est l'origine du repère ; dans `tirage1`, le point ~M~ a pour coordonnées $(1\,;0)$ et le point ~N~ a pour coordonnées $(\cos t\,;\sin t)$.

      ```python
      from random import random
      from math import pi, cos, sin, sqrt

      def tirage1():
          t = 2 * pi * random()
          x = (1 + cos(t)) / 2
          y = sin(t) / 2
          return sqrt(x**2 + y**2)

      def tirage3():
          x = 1
          y = 1
          while x**2 + y**2 > 1:
              x = 2 * random() - 1
              y = 2 * random() - 1
          return sqrt(x**2 + y**2)
      ```

      Que représentent ~x~ et ~y~ dans `tirage1` ? À quoi sert la boucle `while` dans `tirage3` ? Écrire une fonction `tirage2` qui simule le deuxième tirage. Écrire ensuite un programme qui effectue ~100000~ fois chaque tirage et affiche, pour chacun, la fréquence des cordes longues.
6. **Le même piège avec des carrés.** Une machine découpe des carrés dont le côté, en cm, est « au hasard » entre ~0~ et ~2~. On note ~X~ le côté du carré et ~Y~ son aire, en cm² : ~Y=X^2~.
   a. Première lecture : ~X~ suit la loi uniforme sur $[0\,;2]$. Calculer $P(X\leqslant1)$. Seconde lecture : ~Y~ suit la loi uniforme sur $[0\,;4]$. Calculer $P(Y\leqslant1)$. Pourquoi est-ce surprenant ?
   b. On garde la première lecture. Montrer que, pour tout réel ~s~ de $[0\,;4]$, $P(Y\leqslant s)=\dfrac{\sqrt{s}}{2}$. L'aire ~Y~ suit-elle une loi uniforme ? Conclure.
