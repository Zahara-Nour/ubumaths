The physicist George Gamow told this problem in a book from 1947. An old parchment says where to find a treasure, on an island:

> Start from the well. Walk to the oak, counting your steps. At the oak, make a right-angle turn to the right, take the same number of steps, then plant a stake. Go back to the well. Walk to the pine, counting your steps. At the pine, make a right-angle turn to the left, take the same number of steps, then plant a second stake. The treasure is halfway between the two stakes.

On the island, the oak and the pine are still there, but the well has disappeared. Can the treasure still be found?

We choose an orthonormal coordinate system where one unit represents ~10~ steps. The oak is at $A(0\,;0)$ and the pine at $B(10\,;0)$. Let $G$ be the well, $M$ the stake planted near the oak, $N$ the stake planted near the pine and $T$ the treasure. The figure shows one possible position of the well.

```figure
fenetre: -2 ; 12 ; -5 ; 2
taille: moyenne
axes: oui
grille: 1
graduations: 2
description: An orthonormal coordinate system. The oak is at the point A(0 ; 0), the pine at the point B(10 ; 0). The well G is drawn at (2 ; -4).
---
A = point(0, 0, couleur="noir", etiquette="haut-gauche")
B = point(10, 0, couleur="noir", etiquette="haut-droite")
G = point(2, -4, couleur="bleu", etiquette="droite")
texte(0.4, 0.9, "oak", ancre="gauche")
texte(9.6, 0.9, "pine", ancre="droite")
texte(3, -4, "(well)", ancre="gauche", couleur="bleu")
```

**A tool: turning a vector through a right angle.** The vector $\vec{u}(3\,;1)$ moves ~3~ to the right and ~1~ up. We give it a right-angle turn to the left: the ~3~ units to the right become ~3~ units up, and the unit up becomes one unit to the left. We get the vector with coordinates $(-1\,;3)$. To the right, we get the opposite vector, $(1\,;-3)$.

```figure
fenetre: -2 ; 6 ; -3.5 ; 4
taille: moyenne
grille: 1
description: Three vectors from the same origin: u with coordinates (3 ; 1), in blue; u turned through a right angle to the left (-1 ; 3), in orange; and to the right (1 ; -3), in red. Two right angles are marked.
---
segment(point(0, 0, visible=faux), point(3, 0, visible=faux), couleur="bleu", trait="tirets")
segment(point(3, 0, visible=faux), point(3, 1, visible=faux), couleur="bleu", trait="tirets")
segment(point(0, 0, visible=faux), point(0, 3, visible=faux), couleur="orange", trait="tirets")
segment(point(0, 3, visible=faux), point(-1, 3, visible=faux), couleur="orange", trait="tirets")
angle(point(3, 1, visible=faux), point(0, 0, visible=faux), point(-1, 3, visible=faux), marque="carre", couleur="gris")
angle(point(3, 1, visible=faux), point(0, 0, visible=faux), point(1, -3, visible=faux), marque="carre", couleur="gris")
vecteur(point(0, 0, visible=faux), point(3, 1, visible=faux), couleur="bleu", epaisseur=2)
vecteur(point(0, 0, visible=faux), point(-1, 3, visible=faux), couleur="orange", epaisseur=2)
vecteur(point(0, 0, visible=faux), point(1, -3, visible=faux), couleur="rouge", epaisseur=2)
texte(3.25, 1.05, "u⃗ (3 ; 1)", ancre="gauche", couleur="bleu")
texte(-1.15, 3.3, "to the left: (-1 ; 3)", ancre="gauche", couleur="orange")
texte(1.25, -2.9, "to the right: (1 ; -3)", ancre="gauche", couleur="rouge")
texte(1.6, -0.3, "3", couleur="bleu")
texte(3.25, 0.4, "1", couleur="bleu")
texte(0.25, 2.2, "3", couleur="orange")
texte(-0.5, 2.68, "1", couleur="orange")
```

More generally, starting from a vector with coordinates $(a\,;b)$:

- a right-angle turn to the **left** gives $(-b\,;a)$;
- a right-angle turn to the **right** gives $(b\,;-a)$.

The magnitude does not change: it is still $\sqrt{a^2+b^2}$.

1. A trial. Suppose that the well is at $G(2\,;-4)$.
   a. Work out the coordinates of $\overrightarrow{GA}$. The vector $\overrightarrow{AM}$ is $\overrightarrow{GA}$ after a right-angle turn to the right. Deduce the coordinates of $\overrightarrow{AM}$, then those of $M$.
   b. Work out the coordinates of $\overrightarrow{GB}$. The vector $\overrightarrow{BN}$ is $\overrightarrow{GB}$ after a right-angle turn to the left. Deduce the coordinates of $\overrightarrow{BN}$, then those of $N$.
   c. Work out the coordinates of $T$. Draw a figure.
2. Another trial. Suppose that the well is at $G(6\,;2)$. Work out the coordinates of $M$, of $N$, then of $T$. What do you notice?
3. The general case. The well is at $G(x\,;y)$.
   a. Show that $M$ has coordinates $(-y\,;x)$.
   b. Show that $N$ has coordinates $(10+y\,;10-x)$.
   c. Work out the coordinates of $T$. Can the treasure be found without knowing where the well was? Describe a route that starts at the oak and leads to the treasure.
4. The triangle $ATB$.
   a. Work out $AT^2$, $BT^2$ and $AB^2$. What type of triangle is $ATB$?
   b. How many steps from the oak is the treasure? Round to the nearest unit.
5. Reading mistakes. The well is still at $G(x\,;y)$.
   a. Right and left are swapped: a right-angle turn to the left at the oak, to the right at the pine. Work out the coordinates of $M$, of $N$, then of the midpoint $T'$ of $[MN]$. Does this point depend on the well?
   b. Both turns are made to the right, at the oak and at the pine. Work out the coordinates of the midpoint of $[MN]$. Can this point still be found without knowing where the well was?
   c. We no longer know whether right and left were swapped. In how many places must we dig, at most?
