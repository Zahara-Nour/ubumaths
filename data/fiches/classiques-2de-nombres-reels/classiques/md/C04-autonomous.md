Platon raconte que le mathématicien Théodore de Cyrène a étudié les racines carrées des nombres entiers et s'est arrêté à $\sqrt{17}$. On peut construire ces longueurs avec des triangles rectangles qui s'enroulent en spirale.

On part d'un segment $[OA_1]$ de longueur ~1~. On trace le triangle $OA_1A_2$ rectangle en $A_1$, avec $A_1A_2=1$, puis le triangle $OA_2A_3$ rectangle en $A_2$, avec $A_2A_3=1$. On recommence ainsi, en tournant toujours dans le même sens.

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

1. Démontrer que $OA_n=\sqrt{n}$ pour tout entier $n\geqslant1$.
2. Écrire un programme Python qui calcule combien de triangles on peut tracer avant que la spirale se recouvre. Quelle est la longueur du dernier segment tracé à partir de ~O~ ?

   Pour les angles, on commence le programme par la ligne suivante. Ensuite, `degrees(atan(x))` donne, en degrés, l'angle aigu dont la tangente est `x`.

   ```python
   from math import atan, degrees
   ```

3. Les spires sont de plus en plus serrées. En calculant $(\sqrt{n+1}-\sqrt{n})(\sqrt{n+1}+\sqrt{n})$, trouver tous les entiers $n\geqslant1$ tels que $OA_{n+1}-OA_n<0.01$.
4. Construire un segment de longueur $\sqrt{7}$, puis un segment de longueur $\sqrt{13}$, avec un seul triangle rectangle à chaque fois. Deux côtés de ce triangle doivent être des nombres entiers.
