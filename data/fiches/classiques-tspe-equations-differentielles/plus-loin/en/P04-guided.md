An owner is walking in a straight line. Their dog sees them and runs towards them, heading at every moment for the place where they are. What path does the dog follow? In 1732, Pierre Bouguer studied a problem of the same kind: the path of a ship pursuing another one.

**The coordinate system.** The unit is ~100~ m. At time ~0~, the owner is at $O(0\,;0)$ and the dog is at $A(1\,;0)$. The owner moves up the ~y~-axis at constant speed ~v~. The dog runs at constant speed ~w~. So, at time ~t~, the owner is at $M(0\,;vt)$; let $D\left(x(t)\,;y(t)\right)$ be the position of the dog. The functions ~x~ and ~y~ are differentiable. We study the pursuit as long as $0<x(t)\leqslant1$.

```figure
fenetre: -0.3 ; 1.3 ; -0.2 ; 1.15
taille: moyenne
description: The owner M is on the y-axis, above O. The dog D is further to the right and lower than M. An arrow goes from D towards M: this is the direction in which the dog runs. An arrow goes up from M. The starting point A of the dog is on the x-axis.
---
segment(point(-0.1000, 0.0000, visible=faux), point(1.2000, 0.0000, visible=faux), couleur="gris")
segment(point(1.1640, -0.0174, visible=faux), point(1.2000, 0.0000, visible=faux), couleur="gris")
segment(point(1.1640, 0.0174, visible=faux), point(1.2000, 0.0000, visible=faux), couleur="gris")
segment(point(0.0000, -0.1000, visible=faux), point(0.0000, 1.1000, visible=faux), couleur="gris")
segment(point(0.0174, 1.0640, visible=faux), point(0.0000, 1.1000, visible=faux), couleur="gris")
segment(point(-0.0174, 1.0640, visible=faux), point(0.0000, 1.1000, visible=faux), couleur="gris")
O = point(0, 0, couleur="noir", etiquette="bas-gauche")
A = point(1, 0, couleur="noir", etiquette="bas")
M = point(0, 0.7443, couleur="orange", etiquette="gauche")
D = point(0.35, 0.3055, couleur="bleu", etiquette="droite")
segment(D, M, couleur="noir", trait="tirets")
segment(point(0.3500, 0.3055, visible=faux), point(0.1750, 0.5249, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0.2201, 0.5033, visible=faux), point(0.1750, 0.5249, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0.1861, 0.4762, visible=faux), point(0.1750, 0.5249, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0.0000, 0.7443, visible=faux), point(0.0000, 0.9443, visible=faux), couleur="orange", epaisseur=2)
segment(point(0.0217, 0.8993, visible=faux), point(0.0000, 0.9443, visible=faux), couleur="orange", epaisseur=2)
segment(point(-0.0217, 0.8993, visible=faux), point(0.0000, 0.9443, visible=faux), couleur="orange", epaisseur=2)
```

**The velocity of a point in the plane.** Between times ~t~ and ~t+h~, the point ~D~ moves by a vector with coordinates $x(t+h)-x(t)$ and $y(t+h)-y(t)$. Divide by the time taken ~h~, then let ~h~ tend to ~0~: this gives the **velocity vector**, with coordinates $x'(t)$ and $y'(t)$. It shows the direction in which the point is moving, and its magnitude $\sqrt{\left(x'(t)\right)^2+\left(y'(t)\right)^2}$ is the speed that a speedometer would show.

**The rules of the pursuit.** Let $p(t)$ be the gradient of the line ~(DM)~.

- The dog runs towards its owner: its velocity vector is a direction vector of the line ~(DM)~, so $y'(t)=p(t)\,x'(t)$. It is getting closer to the ~y~-axis, so $x'(t)<0$.
- Its speed is ~w~, so $\left(x'(t)\right)^2+\left(y'(t)\right)^2=w^2$.

1. **Writing equations for the pursuit.**
   a. Justify that $p(t)=\dfrac{y(t)-vt}{x(t)}$. Calculate $p(0)$.
   b. Using the two rules, prove that:

      $$x'(t)=-\dfrac{w}{\sqrt{1+\left(p(t)\right)^2}}$$

   c. By differentiating the equality $p(t)\,x(t)=y(t)-vt$, prove that $p'(t)\,x(t)=-v$.
2. **An auxiliary function.** Let $q(t)=p(t)+\sqrt{1+\left(p(t)\right)^2}$.
   a. Prove that $q(t)>0$. Calculate $q(0)$.
   b. Prove that $\dfrac{q'(t)}{q(t)}=\dfrac{p'(t)}{\sqrt{1+\left(p(t)\right)^2}}$.
   c. Let $k=\dfrac{v}{w}$. Deduce from the previous questions that:

      $$\dfrac{q'(t)}{q(t)}=k\,\dfrac{x'(t)}{x(t)}$$

   d. Deduce that $\ln(q(t))=k\ln(x(t))$.
3. **Back to the path of the dog.** In this question, we write ~p~, ~q~, ~x~ for $p(t)$, $q(t)$, $x(t)$.
   a. Prove that $\dfrac{1}{q}=\sqrt{1+p^2}-p$. Deduce that:

      $$p=\dfrac{1}{2}\left(q-\dfrac{1}{q}\right)$$

      $$\sqrt{1+p^2}=\dfrac{1}{2}\left(q+\dfrac{1}{q}\right)$$

   b. Prove that the distance between the dog and its owner is $DM=x\sqrt{1+p^2}$.
   c. Since ~x~ only decreases, the dog passes each ~x~-coordinate only once. So its path is the curve of a function ~f~, which we assume to be differentiable on $]0\,;1]$: for every ~t~, $y(t)=f(x(t))$. What is ~f(1)~? By differentiating this equality, prove that $f'(x(t))=p(t)$.

   From now on, we assume without proof that the ~x~-coordinate of the dog takes all the values in $]0\,;1]$: it ends up as close to ~0~ as we like.
4. **A dog twice as fast.** Suppose that ~w=2v~, so $k=\dfrac{1}{2}$.
   a. Prove that $q=\sqrt{x}$, then that, for every ~x~ in $]0\,;1]$:

      $$f'(x)=\dfrac{1}{2}\left(\sqrt{x}-\dfrac{1}{\sqrt{x}}\right)$$

   b. Check that $f(x)=\dfrac{x\sqrt{x}}{3}-\sqrt{x}+\dfrac{2}{3}$ for every ~x~ in $]0\,;1]$.
   c. Express the distance ~DM~ in terms of ~x~. Find the limits of ~DM~ and of ~f(x)~ as ~x~ tends to ~0~. At what point does the dog catch up with its owner? What distances have the owner and the dog travelled, in metres?
   d. A cleverer dog runs in a straight line to the point $(0\,;d)$, where it arrives at the same time as its owner. Calculate ~d~ and compare.
5. **A dog as fast as its owner.** Suppose that ~w=v~, so ~k=1~.
   a. Prove that $f'(x)=\dfrac{1}{2}\left(x-\dfrac{1}{x}\right)$, then find ~f(x)~.
   b. Find the limit of ~f~ at ~0~. Interpret it graphically.
   c. Express the distance ~DM~ in terms of ~x~. Does the dog catch up with its owner? How far behind does it end up running?
