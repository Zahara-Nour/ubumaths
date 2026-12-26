In the 18th century, the naturalist Buffon asked this question, published in ~1777~: a needle is thrown at random onto a wooden floor. What is the probability that it touches a crack between two floorboards? The answer contains the number $\pi$. Do needles really allow us to find $\pi$?

**The situation.** The cracks in the floor are parallel lines; two neighbouring cracks are a distance ~d~ apart. The needle is a line segment of length ~a~, with $0<a\leqslant d$. Let ~x~ be the distance from the midpoint of the needle to the nearest crack, and $\theta$ the angle, between ~0~ and $\pi$, that the needle makes with the direction of the cracks.

```figure
fenetre: -0.7 ; 6.3 ; -0.5 ; 3.5
taille: moyenne
description: Two horizontal cracks, a distance d apart. A needle of length a lies between them. A segment perpendicular to the cracks, of length x, joins the midpoint of the needle to the nearest crack. The angle between the needle and the direction of the cracks is called θ.
---
M = point(3.2, 1.2, visible=faux)
H = point(3.2, 0, visible=faux)
K = point(5.4, 1.2, visible=faux)
I = point(2.217, 0.512, visible=faux)
J = point(4.183, 1.888, visible=faux)
segment(point(-0.7, 0, visible=faux), point(6.3, 0, visible=faux), couleur="marron", epaisseur=3)
segment(point(-0.7, 3, visible=faux), point(6.3, 3, visible=faux), couleur="marron", epaisseur=3)
segment(point(0, 0, visible=faux), point(0, 3, visible=faux), couleur="gris", trait="tirets")
segment(M, K, couleur="gris", trait="tirets")
segment(H, M, couleur="orange", epaisseur=2)
segment(I, J, couleur="bleu", epaisseur=3)
angle(K, M, J, couleur="noir", arcRadiusPx=22)
texte(-0.3, 1.5, "d")
texte(3.5, 0.55, "x", couleur="orange")
texte(4.25, 1.45, "θ")
texte(2.95, 1.5, "a", couleur="bleu")
```

**A random point in a rectangle.** Choosing a point **at random** in a rectangle means deciding that all regions with the same area have the same probability of containing it. The probability that the point falls in a part of the rectangle is then the area of this part, divided by the area of the rectangle. For example, a diagonal divides a square into two triangles with the same area: the point has one chance in two of falling in each of them. Throwing the needle at random means, by assumption, choosing the point $(\theta\,;x)$ at random in the rectangle defined by $0\leqslant\theta\leqslant\pi$ and $0\leqslant x\leqslant\dfrac{d}{2}$.

1. **The probability.** Under what condition on ~x~ and $\theta$ does the needle touch a crack? Deduce that the probability that it touches one is $p=\dfrac{2a}{\pi d}$. State where the assumption $a\leqslant d$ is used.
2. **Estimating $\pi$.** We take ~a=d~. We throw the needle ~n~ times, independently, and let $F_n$ be the frequency of throws where it touches a crack. Explain how $F_n$ allows us to estimate $\pi$. Find a number of throws that is enough for the probability that $F_n$ is at least ~0.01~ away from ~p~ to be less than or equal to ~0.05~. When this distance is less than ~0.01~, how precisely do we know $\pi$?

   Write a Python function `frequency(n)` that simulates ~n~ throws and returns the frequency of contacts. Does it really allow us to discover the value of $\pi$?
3. **Too good to be true?** In ~1901~, Mario Lazzarini announced that he had thrown, ~3408~ times, a needle such that $\dfrac{a}{d}=\dfrac{5}{6}$, and that he had obtained ~1808~ contacts. What approximate value of $\pi$ did he get from this? What would he have found with one contact more, or one contact fewer? A program gives the probability of getting exactly ~1808~ contacts: about ~0.0137~. What should we think of this announcement?
