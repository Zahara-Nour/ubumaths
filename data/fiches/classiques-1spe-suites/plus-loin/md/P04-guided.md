Un cercle de rayon ~1~ a pour demi-périmètre $\pi$. Archimède a eu l'idée de coincer ce cercle entre deux polygones réguliers : l'un **inscrit** (ses sommets sont sur le cercle), l'autre **circonscrit** (ses côtés touchent le cercle). Il part de deux hexagones, puis double le nombre de côtés.

Source : Archimède, De la mesure du cercle.

```figure
fenetre: -1.3 ; 1.3 ; -1.15 ; 1.15
description: Un cercle de rayon 1, un hexagone régulier inscrit dans ce cercle et un hexagone régulier circonscrit, dont les côtés touchent le cercle.
---
O = point(0, 0, etiquette="bas")
c = cercle(O, rayon=1, couleur="noir")
p = polygone_regulier(O, 1, 6)
style(p, couleur="bleu")
q = polygone_regulier(O, 1.1547, 6)
style(q, couleur="orange", trait="tirets")
```

Pour tout entier naturel ~n~, on note ~b_n~ le demi-périmètre du polygone inscrit à $6\times2^n$ côtés, et ~a_n~ celui du polygone circonscrit au même nombre de côtés. On **admet** que $b_n<\pi<a_n$ et que :

$$a_{n+1}=\dfrac{2a_nb_n}{a_n+b_n}$$

$$b_{n+1}=\sqrt{a_{n+1}b_n}$$

1. Les hexagones. En joignant le centre du cercle aux sommets, on partage chaque hexagone en six triangles équilatéraux.
   a. Justifier que ~b_0=3~.
   b. Dans l'hexagone circonscrit, la hauteur de chaque triangle équilatéral est un rayon du cercle. En déduire que ~a_0=2sqrt(3)~.
2. Sens de variation.
   a. Exprimer ~a_{n+1}-a_n~ en fonction de ~a_n~ et ~b_n~, et en déduire que la suite ~(a_n)~ est décroissante.
   b. Démontrer que :

      $$a_{n+1}-b_n=\dfrac{b_n(a_n-b_n)}{a_n+b_n}$$

      En déduire que la suite ~(b_n)~ est croissante.
3. L'écart entre les deux suites.
   a. Démontrer que, pour tout entier naturel ~n~ :

      $$a_{n+1}-b_{n+1}<\dfrac{a_n-b_n}{2}$$

   b. En déduire que, pour tout entier ~n>=1~ :

      $$a_n-b_n<\dfrac{2\sqrt{3}-3}{2^n}$$

      Trouver un entier ~n~ pour lequel cette inégalité garantit un écart inférieur à ~0.01~.
4. Deux suites, l'une croissante et l'autre décroissante, dont l'écart se rapproche de ~0~ sont dites **adjacentes**. On **admet** qu'elles se rapprochent alors d'un même nombre.
   a. Justifier que les suites ~(a_n)~ et ~(b_n)~ sont adjacentes. De quel nombre se rapprochent-elles ?
   b. Compléter la fonction Python `archimede(n)`, qui renvoie des valeurs approchées de ~b_n~ et ~a_n~. L'utiliser pour encadrer $\pi$ avec les polygones à ~96~ côtés.

      ```python
      from math import sqrt

      def archimede(n):
          a = 2 * sqrt(3)
          b = 3
          for k in range(n):
              a = ............
              b = ............
          return b, a
      ```
