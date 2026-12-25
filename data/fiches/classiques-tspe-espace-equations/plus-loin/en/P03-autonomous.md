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

1. **Three satellites.** First suppose that the receiver's clock shows exactly the right time. The signals from $S_1$, $S_2$ and $S_3$ arrive after travelling for $\dfrac{1}{15}$ s, $\dfrac{1}{15}$ s and $\dfrac{1}{12}$ s. Write the equations of the three spheres. By subtracting them in pairs, prove that the receiver is on a line, and give parametric equations of this line. Deduce the position of the receiver.
2. **A clock that is wrong.** The satellites' clocks are extremely accurate, but the receiver's clock is not. Its error is the same for all the satellites: so all the displayed distances are wrong by the same amount $b$. The real distance is the displayed distance minus $b$. This number $b$, positive or negative, is unknown. By how many metres is a distance wrong when the receiver's clock is wrong by one millionth of a second? The receiver now displays the distances $23$, $23$, $28$ and $28$ for $S_1$, $S_2$, $S_3$ and $S_4$. Write four equations, then express $x$, $y$ and $z$ in terms of $b$.
3. **The position and the time.** Find the position of the receiver and the error of its clock, in seconds. You may let $b=3s$. Why is a fourth satellite needed?
