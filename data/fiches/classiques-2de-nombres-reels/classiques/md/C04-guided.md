Platon raconte que le mathématicien Théodore de Cyrène a étudié les racines carrées des nombres entiers et s'est arrêté à $\sqrt{17}$. On peut construire ces longueurs avec des triangles rectangles qui s'enroulent en spirale.

On part d'un segment $[OA_1]$ de longueur ~1~. On trace le triangle $OA_1A_2$ rectangle en $A_1$, avec $A_1A_2=1$. On trace ensuite le triangle $OA_2A_3$ rectangle en $A_2$, avec $A_2A_3=1$. On recommence ainsi, en tournant toujours dans le même sens.

```figure
fenetre: -2.2 ; 1.6 ; -0.45 ; 2.2
taille: moyenne
description: Les quatre premiers triangles de la spirale : ils ont tous le sommet O, et les côtés qui forment le bord extérieur mesurent 1.
---
O = point(0, 0, etiquette="bas")
A1 = point(1, 0, etiquette="aucune")
A2 = point(1, 1, etiquette="aucune")
A3 = point(0.293, 1.707, etiquette="aucune")
A4 = point(-0.693, 1.876, etiquette="aucune")
A5 = point(-1.631, 1.53, etiquette="aucune")
segment(O, A1, couleur="bleu", epaisseur=2)
segment(O, A2, couleur="bleu", epaisseur=2)
segment(O, A3, couleur="bleu", epaisseur=2)
segment(O, A4, couleur="bleu", epaisseur=2)
segment(O, A5, couleur="bleu", epaisseur=2)
segment(A1, A2, couleur="orange", epaisseur=2)
angle(O, A1, A2, marque="carre", couleur="orange")
segment(A2, A3, couleur="orange", epaisseur=2)
angle(O, A2, A3, marque="carre", couleur="orange")
segment(A3, A4, couleur="orange", epaisseur=2)
angle(O, A3, A4, marque="carre", couleur="orange")
segment(A4, A5, couleur="orange", epaisseur=2)
angle(O, A4, A5, marque="carre", couleur="orange")
texte(1.23, 0, "A₁")
texte(1.163, 1.163, "A₂")
texte(0.332, 1.934, "A₃")
texte(-0.772, 2.092, "A₄")
texte(-1.799, 1.687, "A₅")
texte(0.5, -0.17, "1")
texte(1.161, 0.58, "1")
texte(0.724, 1.516, "1")
texte(-0.22, 1.971, "1")
texte(-1.263, 1.852, "1")
```

1. Les longueurs.
   a. Calculer les valeurs exactes de $OA_2$, $OA_3$ et $OA_4$.
   b. Soit ~n~ un entier strictement positif. Montrer que si $OA_n=\sqrt{n}$, alors $OA_{n+1}=\sqrt{n+1}$. Expliquer pourquoi on a donc $OA_n=\sqrt{n}$ pour tout entier $n\geqslant1$.
   c. Parmi les longueurs $OA_1$, $OA_2$, …, $OA_{17}$, lesquelles sont des nombres entiers ?
2. Écrire $OA_8$, $OA_{12}$ et $OA_{18}$ sous la forme $a\sqrt{b}$, où ~a~ et ~b~ sont des entiers et où ~b~ est le plus petit possible. Lesquelles de ces longueurs sont des multiples entiers de $OA_2$ ? de $OA_3$ ?
3. Les angles. On note ~t_n~ la mesure en degrés de l'angle de sommet ~O~ du triangle $OA_nA_{n+1}$.
   a. Montrer que $\tan(t_n)=\dfrac{1}{\sqrt{n}}$.
   b. Calculer ~t_1~, ~t_2~ et ~t_3~. Arrondir au dixième si nécessaire.
4. Combien de triangles peut-on tracer avant que la spirale se recouvre ? En Python, `degrees(atan(x))` donne, en degrés, l'angle aigu dont la tangente est `x`. La fonction `angle(n)` doit renvoyer ~t_n~.

   ```python
   from math import atan, degrees
   from math import sqrt

   def angle(n):
       return degrees(atan(.....))

   n = 0
   total = 0
   while total + angle(n + 1) <= 360:
       n = n + 1
       total = .....
   print(n, total)
   ```

   a. Compléter les pointillés. Que représentent `n` et `total` à la fin du programme ?
   b. Exécuter le programme et répondre à la question. Quelle est la longueur du dernier segment tracé à partir de ~O~ ?
5. Des spires de plus en plus serrées. Soit ~n~ un entier strictement positif.
   a. Développer $(\sqrt{n+1}-\sqrt{n})(\sqrt{n+1}+\sqrt{n})$. En déduire que :

      $$\sqrt{n+1}-\sqrt{n}=\dfrac{1}{\sqrt{n+1}+\sqrt{n}}$$

   b. Montrer que si $n\geqslant2500$, alors $OA_{n+1}-OA_n<0.01$.
6. Un raccourci. On peut construire $\sqrt{7}$ avec un seul triangle rectangle, dont l'hypoténuse mesure ~4~ et dont un côté de l'angle droit mesure $\sqrt{7}$. Combien mesure le troisième côté ? Construire de même $\sqrt{13}$ avec un seul triangle rectangle, dont les côtés de l'angle droit sont des nombres entiers.
