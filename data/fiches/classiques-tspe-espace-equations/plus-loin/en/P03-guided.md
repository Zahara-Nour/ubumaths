How does a phone know where it is? It listens to satellites. Each one constantly sends its position and the time. The receiver measures how long the signal takes to arrive, travelling at the speed of light, about $300\,000$ km/s. It deduces its distance from the satellite.

**One sphere per satellite.** The receiver $M$ is then on a **sphere** centred at the satellite: the set of points at a given distance from this satellite. In an orthonormal coordinate system, let $S(a\,;b\,;c)$ be a point and $r$ a strictly positive number. A distance is not negative, so $SM=r$ is equivalent to $SM^2=r^2$. So the point $M(x\,;y\,;z)$ is on the sphere with centre $S$ and radius $r$ if and only if:

$$(x-a)^2+(y-b)^2+(z-c)^2=r^2$$

```figure
fenetre: -3 ; 2.9 ; -1.8 ; 2.2
taille: moyenne
description: Diagram in a plane: two circles centred at the satellites S1 and S2 meet at two points. One of them is the receiver M, the other is marked with a question mark.
---
cercle(point(-1.1, 0.3, visible=faux), rayon=1.7, couleur="bleu", epaisseur=2)
cercle(point(1.2, -0.1, visible=faux), rayon=1.5, couleur="orange", epaisseur=2)
segment(point(-1.1, 0.3, visible=faux), point(0.372, 1.151, visible=faux), couleur="bleu", trait="tirets")
segment(point(1.2, -0.1, visible=faux), point(0.372, 1.151, visible=faux), couleur="orange", trait="tirets")
Q1 = point(-1.1, 0.3, couleur="noir", etiquette="aucune")
texte(-1.394, 0.47, "S₁")
Q2 = point(1.2, -0.1, couleur="noir", etiquette="aucune")
texte(1.259, -0.435, "S₂")
M = point(0.372, 1.151, couleur="noir", etiquette="aucune")
texte(0.457, 1.469, "M")
K = point(-0.002, -0.998, couleur="noir", etiquette="aucune")
texte(-0.031, -1.326, "?")
```

**The data.** The unit is one thousand kilometres. The positions are simplified for the calculation: the receiver is on the ground, and the ground is near $z=0$. The satellites are $S_1(1\,;2\,;20)$, $S_2(17\,;2\,;12)$, $S_3(1\,;17\,;20)$ and $S_4(-14\,;2\,;20)$.

1. **Three spheres.** First suppose that the receiver's clock shows exactly the right time.
   a. The signal from $S_1$ arrives after travelling for $\dfrac{1}{15}$ s. Calculate the distance $S_1M$ in kilometres, then in the chosen unit.
   b. In the same way, we find $S_2M=20$ and $S_3M=25$. Write the three equations satisfied by the coordinates $(x\,;y\,;z)$ of $M$.
2. **Planes instead of spheres.**
   a. Subtract the second equation from the first, then the first from the third. Prove that $M$ is in the planes with equations $2x-z-2=0$ and $y=2$.
   b. Prove that these two planes intersect in a line. Give parametric equations of this line.
3. **The position.**
   a. Find the two points common to the three spheres. Which one is the position of the receiver?
   b. What about only two satellites? Let $H$ be the midpoint of $[S_1S_2]$. Prove that $H$ is the orthogonal projection of $S_1$ onto the plane with equation $2x-z-2=0$. Let $M$ be a point of this plane: prove that $M$ is on the first two spheres if and only if $HM^2=320$. What is the set of possible positions?
4. **The real problem: the time.** The satellites' clocks are extremely accurate, but the receiver's clock is not. Its error is the same for all the satellites: so all the displayed distances are wrong by the same amount $b$. The real distance is the displayed distance minus $b$. This number $b$, positive or negative, is unknown.
   a. By how many metres is a distance wrong when the receiver's clock is wrong by one millionth of a second?
   b. The receiver now displays the distances $23$, $23$, $28$ and $28$ for $S_1$, $S_2$, $S_3$ and $S_4$. Write the four equations satisfied by $x$, $y$, $z$ and $b$.
5. **Four unknowns, four satellites.**
   a. By subtracting, prove that $2x-z-2=0$, $3y=3+b$ and $3x=6-b$.
   b. Let $b=3s$. Express $x$, $y$ and $z$ in terms of $s$. What is the set of points obtained when $s$ takes all real values?
6. **The position and the time.**
   a. Prove that $3s^2-206s+203=0$, then solve this equation.
   b. One of the two solutions is impossible: which one, and why? Give the position of the receiver and the error of its clock, in seconds.
