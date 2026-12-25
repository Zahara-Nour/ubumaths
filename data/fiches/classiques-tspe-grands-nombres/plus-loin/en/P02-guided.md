In the 18th century, the naturalist Buffon asked this question, published in ~1777~: a needle is thrown at random onto a wooden floor. What is the probability that it touches a crack between two floorboards? The answer contains the number $\pi$. We will prove it in two ways, then see whether needles really allow us to find $\pi$.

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

1. **Locating the needle.**
   a. Explain why $0\leqslant x\leqslant\dfrac{d}{2}$.
   b. We move from the midpoint of the needle to one of its ends. Show that, perpendicular to the cracks, we have moved forward by $\dfrac{a}{2}\sin(\theta)$.
   c. Deduce that the needle touches a crack if, and only if, $x\leqslant\dfrac{a}{2}\sin(\theta)$.
2. **A random point in a rectangle.** Choosing a point **at random** in a rectangle means deciding that all regions with the same area have the same probability of containing it. The probability that the point falls in a part of the rectangle is then the area of this part, divided by the area of the rectangle. In particular, a line, whose area is zero, has probability ~0~.
   a. As practice, we choose a point $(u\,;w)$ at random in the square defined by $0\leqslant u\leqslant1$ and $0\leqslant w\leqslant1$. Calculate the probability that $w\leqslant u$, then the probability that $w\leqslant u^2$.
   b. Throwing the needle at random means, by assumption, choosing the point $(\theta\,;x)$ at random in the rectangle defined by $0\leqslant\theta\leqslant\pi$ and $0\leqslant x\leqslant\dfrac{d}{2}$. Calculate the area of this rectangle, then the area of the part under the curve with equation $x=\dfrac{a}{2}\sin(\theta)$.
   c. Where did we use the assumption $a\leqslant d$?
   d. Deduce that the probability ~p~ that the needle touches a crack is $p=\dfrac{2a}{\pi d}$. Give its exact value, then an approximate value to within $10^{-4}$, when ~a=d~.
3. **A proof without an integral.** The mathematician Joseph-Émile Barbier published this idea in ~1860~. A rigid wire, straight or bent, is thrown at random. It may touch the cracks at several points. Their number is a random variable, and we are interested in its expected value: the **mean number of contacts**.
   a. We join ~k~ small straight wires of the same length end to end, in line or not, to form a single rigid wire. Each small wire, looked at on its own, is thrown at random: it has a mean number of contacts ~m~, the same for all of them. We accept that a contact exactly where two small wires join has probability ~0~. Show that the mean number of contacts of the whole wire is ~km~. Do we need the small wires to behave independently?
   b. A bent wire is almost the same as a very large number of tiny straight wires joined end to end. So we accept that the mean number of contacts depends only on the length ~L~ of the wire, and not on its shape, and that it is proportional to ~L~: we write it $N(L)=cL$, where ~c~ is a constant. We bend a wire into a circle of diameter ~d~. Explain why, wherever it falls, it touches the cracks at exactly two points. Deduce that $c=\dfrac{2}{\pi d}$.
   c. We come back to the straight needle of length $a\leqslant d$. We accept that the probability that it touches the cracks at more than one point is ~0~. Find the value of ~p~ again.
4. **Estimating $\pi$.** In questions 4) and 5), ~a=d~. We throw the needle ~n~ times, independently, and let $F_n$ be the frequency of throws where it touches a crack.
   a. Why is $\dfrac{2}{F_n}$ probably close to $\pi$ when ~n~ is large?
   b. Show that $p(1-p)\leqslant\dfrac{1}{4}$. Using the concentration inequality, find a number of throws ~n~ that is enough for the probability that $F_n$ is at least ~0.01~ away from ~p~ to be less than or equal to ~0.05~.
   c. We suppose that $F_n$ is less than ~0.01~ away from ~p~. Between which values does $\dfrac{2}{F_n}$ lie (round to within $10^{-3}$)? Comment.
5. **Simulating.** We take ~a=d=1~. The call `random()` returns a random number between ~0~ and ~1~.
   a. Complete the condition so that the function simulates ~n~ throws and returns the frequency of contacts.

      ```python
      from math import pi, sin
      from random import random
      
      def frequency(n):
          contacts = 0
          for i in range(n):
              x = random() / 2
              theta = pi * random()
              if .........:
                  contacts = contacts + 1
          return contacts / n
      ```

   b. Run `frequency(50000)` twice. What approximate values of $\pi$ do we get?
   c. Does this program really allow us to discover the value of $\pi$?
6. **Too good to be true?** In ~1901~, Mario Lazzarini announced that he had thrown, ~3408~ times, a needle such that $\dfrac{a}{d}=\dfrac{5}{6}$, and that he had obtained ~1808~ contacts.
   a. In this case, show that we estimate $\pi$ by $\dfrac{5}{3}\times\dfrac{n}{S}$, where ~S~ is the number of contacts in ~n~ throws. Show that Lazzarini obtained $\dfrac{355}{113}$, and compare with $\pi$.
   b. What estimate would he have obtained with ~1807~ contacts? with ~1809~? For ~3408~ throws, how many values of ~S~ give $\pi$ to within ~0.001~?
   c. What is the distribution of ~S~? A program gives $P(S=1808)\approx0.0137$. What should we think of Lazzarini's announcement?
