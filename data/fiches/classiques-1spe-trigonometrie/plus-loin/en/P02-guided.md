We know the cosine of $\dfrac{\pi}{3}$ and that of $\dfrac{\pi}{4}$. Can we deduce the cosine of their sum, $\dfrac{7\pi}{12}$? The formulae proved here, studied in later years, answer this question.

Let ~a~ and ~b~ be two real numbers, and let $M$ and $N$ be the corresponding points of the unit circle with centre $O$. Let $I(1\,;0)$.

```figure
fenetre: -1.45 ; 4.9 ; -1.35 ; 1.4
taille: grande
description: Two unit circles side by side. On the left, the points M and N, corresponding to a and b, and the chord [MN]. On the right, the same chord after the rotation: it joins I and the point M', corresponding to a − b.
---
O = point(0, 0, etiquette="bas-gauche")
I = point(1, 0, etiquette="bas-droite")
M = point(-0.5885, 0.8085, etiquette="haut-gauche")
N = point(0.6967, 0.7174, etiquette="haut-droite")
cercle(O, 1, couleur="noir")
segment(point(-1.3, 0, visible=faux), point(1.4, 0, visible=faux), couleur="gris")
segment(point(0, -1.25, visible=faux), point(0, 1.25, visible=faux), couleur="gris")
segment(O, M, couleur="noir")
segment(O, N, couleur="noir")
segment(M, N, couleur="orange", epaisseur=2)
arc(O, rayon=0.5, debut=0, fin=45.837, couleur="bleu")
arc(O, rayon=0.25, debut=0, fin=126.051, couleur="vert")
texte(0.62, 0.24, "b", couleur="bleu")
texte(0.17, 0.46, "a", couleur="vert")
O2 = point(3.3, 0, visible=faux)
I2 = point(4.3, 0, etiquette="aucune")
M2 = point(3.47, 0.9854, etiquette="aucune")
cercle(O2, 1, couleur="noir")
segment(point(2, 0, visible=faux), point(4.7, 0, visible=faux), couleur="gris")
segment(point(3.3, -1.25, visible=faux), point(3.3, 1.25, visible=faux), couleur="gris")
segment(O2, M2, couleur="noir")
segment(M2, I2, couleur="orange", epaisseur=2)
arc(O2, rayon=1, debut=0, fin=80.214, couleur="violet", epaisseur=2)
texte(4.5, 0.74, "a − b", couleur="violet")
texte(4.43, -0.17, "I", couleur="noir")
texte(3.62, 1.16, "M′", couleur="noir")
texte(3.15, -0.17, "O", couleur="noir")
```

**The idea: turn the figure.** We turn the circle about $O$ so that $N$ moves to $I$. The point corresponding to a real number ~t~ then moves to the point corresponding to ~t-b~: the point $N$ does move to the point corresponding to ~b-b=0~, which is $I$, and the point $M$ moves to the point $M'$ corresponding to ~a-b~ (right-hand figure). *Example.* If $b=\dfrac{\pi}{2}$, we make a quarter turn clockwise: the point corresponding to $\pi$ moves to the point corresponding to $\dfrac{\pi}{2}$. A rotation preserves distances, so $IM'=NM$.

1. A trap. Give two real numbers ~a~ and ~b~ such that $\cos(a+b)\neq\cos a+\cos b$.
2. The basic formula.
   a. Give the coordinates of $M$ and $N$. Prove that:

      $$MN^2=2-2(\cos a\cos b+\sin a\sin b)$$

   b. Give the coordinates of $M'$. Prove that $IM'^2=2-2\cos(a-b)$.
   c. Deduce that, for all real numbers ~a~ and ~b~:

      $$\cos(a-b)=\cos a\cos b+\sin a\sin b$$

3. The other formulae.
   a. By replacing ~b~ with ~-b~, express $\cos(a+b)$.
   b. Recall that $\sin t=\cos\left(\dfrac{\pi}{2}-t\right)$ and $\cos t=\sin\left(\dfrac{\pi}{2}-t\right)$ for every real number ~t~. By writing $\dfrac{\pi}{2}-(a+b)=\left(\dfrac{\pi}{2}-a\right)-b$, prove that:

      $$\sin(a+b)=\sin a\cos b+\cos a\sin b$$

   c. Deduce $\sin(a-b)$.
   d. Check that $\dfrac{7\pi}{12}=\dfrac{\pi}{3}+\dfrac{\pi}{4}$, then calculate the exact values of $\cos\dfrac{7\pi}{12}$ and $\sin\dfrac{7\pi}{12}$.
4. The **double-angle** formulae, and a sum.
   a. By taking ~b=a~, prove that $\sin(2a)=2\sin a\cos a$ and that:

      $$\cos(2a)=2\cos^2a-1=1-2\sin^2a$$

   b. Prove that $\cos x+\sin x=\sqrt{2}\cos\left(x-\dfrac{\pi}{4}\right)$ for every real number ~x~. Deduce the maximum of $\cos x+\sin x$ and a value of ~x~ at which it is reached.
5. The ball. A ball lying on horizontal ground is kicked at speed ~v~ (in m/s), in a direction making an angle $\alpha$ with the ground, where $0<\alpha<\dfrac{\pi}{2}$. Without friction, it lands at a distance, in metres, of:

   $$d(\alpha)=\dfrac{2v^2\sin\alpha\cos\alpha}{g}\text{, where }g=9.81$$

   a. Express $d(\alpha)$ in terms of $\sin(2\alpha)$. For which angle does the ball travel furthest?
   b. Prove that the angles $\alpha$ and $\dfrac{\pi}{2}-\alpha$ give the same distance.
   c. For ~v=20~, calculate the distance, to one decimal place, for angles of $45^\circ$, $30^\circ$ and $60^\circ$.
6. Dividing an angle into three.
   a. By writing ~3a=2a+a~, prove that $\cos(3a)=4\cos^3a-3\cos a$.
   b. Deduce that $c=\cos\dfrac{\pi}{9}$ is a solution of the equation ~8x^3-6x-1=0~.

      Dividing an angle of $60^\circ$ into three equal angles amounts to constructing a segment of length ~c~. By studying this equation, it is proved at university that this is impossible with an unmarked ruler and a pair of compasses (result assumed).
