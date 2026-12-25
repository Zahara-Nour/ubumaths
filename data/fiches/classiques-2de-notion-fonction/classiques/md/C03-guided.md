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

1. Premières mesures.
   a. Calculer ~AB~. Donner la valeur exacte, puis l'arrondi au millième.
   b. Calculer la longueur de la ligne brisée ~ACB~, au millième.
   c. On prend maintenant quatre segments, qui joignent les points de la courbe d'abscisses ~0~, ~0.25~, ~0.5~, ~0.75~ et ~1~. Calculer les ordonnées de ces points, puis la longueur de la ligne brisée, au millième.
2. Pourquoi ajouter des points ?
   a. On ajoute un point de la courbe entre deux points voisins d'une ligne brisée. Expliquer pourquoi la longueur totale ne peut pas diminuer.
   b. On admet que chaque ligne brisée est plus courte que la courbe, et que l'on s'approche autant que l'on veut de la longueur de la courbe en prenant assez de segments, tous petits. Que peut-on dire de la longueur de la rampe après la question 1) ?
3. Le cas général. On joint par un segment deux points de la courbe, d'abscisses ~x~ et ~x+p~, avec ~p>0~.
   a. Montrer que la longueur de ce segment est $\sqrt{p^2+(f(x+p)-f(x))^2}$.
   b. Cette formule est-elle encore vraie si la courbe descend entre ces deux points ?
4. Un programme. La fonction `longueur(a, b, n)` doit renvoyer la longueur de la ligne brisée formée de `n` segments, entre les points d'abscisses `a` et `b`. Les abscisses des points sont régulièrement espacées.

   ```python
   from math import sqrt

   def f(x):
       return x**2

   def longueur(a, b, n):
       p = (b - a) / n
       total = 0
       for k in range(n):
           x = a + k * p
           d = ......
           total = total + ......
       return total
   ```

   a. Que représente la variable `p` ? Que vaut `x` au premier tour de boucle ? Au dernier ?
   b. Compléter les pointillés.
   c. Exécuter `longueur(0, 1, n)` pour `n` égal à ~1~, ~10~, ~100~, ~1000~ et ~10000~. Quelle semble être la longueur de la rampe, au millimètre près ?
5. Un contrôle sur une courbe connue. On note ~g~ la fonction définie sur $[0\,;0.5]$ par $g(x)=\sqrt{1-x^2}$, et ~O~ l'origine du repère.
   a. Soit ~M~ le point de la courbe de ~g~ d'abscisse ~x~. Montrer que ~OM=1~. Sur quelle ligne connue se trouve la courbe de ~g~ ?
   b. On note ~J~ et ~K~ les points de la courbe d'abscisses ~0~ et ~0.5~. Montrer que l'angle $\widehat{JOK}$ mesure ~30~°. En déduire que la courbe de ~g~ a pour longueur $\dfrac{\pi}{6}$.
   c. Dans le programme, on remplace ~f~ par ~g~. Multiplier `longueur(0, 0.5, n)` par ~6~, pour `n` égal à ~1~, ~10~, ~100~ et ~1000~. Le programme semble-t-il juste ?
6. Le piège de l'escalier. On relie ~A~ à ~B~ par un escalier dont toutes les marches ont la même largeur et la même hauteur. Voici l'escalier à ~4~ marches (en bleu) et l'escalier à ~8~ marches (en orange).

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

   a. Calculer la longueur totale de l'escalier à ~4~ marches, puis celle d'un escalier à ~n~ marches.
   b. Avec un million de marches, on ne distingue plus à l'œil l'escalier du segment $[AB]$. Ont-ils presque la même longueur ?
   c. Quelle différence y a-t-il entre l'escalier et les lignes brisées des questions 1) à 5) ?
