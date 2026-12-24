On écrit que les deux rectangles ont le même rapport longueur sur largeur ; l'équation obtenue suffit pour toute la suite.

1. Les côtés du rectangle restant sont ~1~ et ~x-1~. On distingue deux cas.

   - Si ~x>=2~, sa longueur est ~x-1~ et sa largeur est ~1~. Son rapport est ~x-1~, qui n'est jamais égal à ~x~ : le rectangle n'est pas d'or.
   - Si ~1<x<2~, sa longueur est ~1~ et sa largeur est ~x-1~. Le rectangle est d'or si et seulement si $x=\dfrac{1}{x-1}$. Comme ~x-1>0~, cela équivaut à ~x(x-1)=1~, soit à ~x^2-x-1=0~.

   Le discriminant est $\Delta=1+4=5$, et les solutions sont $\dfrac{1-\sqrt{5}}{2}$, qui est négative, et $\dfrac{1+\sqrt{5}}{2}\approx1.618$, qui est bien comprise entre ~1~ et ~2~. **Il y a donc une seule valeur possible :** $\phi=\dfrac{1+\sqrt{5}}{2}\approx1.618$.

2. On sait que $\phi^2=\phi+1$. On a aussi $\phi(\phi-1)=1$, donc $\dfrac{1}{\phi}=\phi-1$. Ensuite :

   $$\begin{align*} \phi^3 &= \phi(\phi+1)=\phi^2+\phi \\ &= 2\phi+1 \end{align*}$$

   $$\begin{align*} \phi^4 &= \phi(2\phi+1)=2\phi^2+\phi \\ &= 3\phi+2 \end{align*}$$

3. Le triangle ~MBC~ est rectangle en ~B~, avec $MB=\dfrac{1}{2}$ et ~BC=1~. D'après le théorème de Pythagore, $MC^2=\dfrac{1}{4}+1=\dfrac{5}{4}$, donc $ME=MC=\dfrac{\sqrt{5}}{2}$. Ainsi :

   $$AE=AM+ME=\dfrac{1}{2}+\dfrac{\sqrt{5}}{2}=\phi$$

   Il suffit de placer le point ~F~ tel que ~AEFD~ soit un rectangle : sa longueur est $\phi$ et sa largeur ~AD=1~. **C'est un rectangle d'or.**

   ```figure
   fenetre: -0.2 ; 1.85 ; -0.25 ; 1.25
   taille: moyenne
   description: Le carré ABCD, le milieu M du côté AB, l'arc de centre M qui va de C à E sur la demi-droite MB, et le rectangle AEFD.
   ---
   A = point(0, 0, etiquette="bas")
   B = point(1, 0, etiquette="bas")
   C = point(1, 1, etiquette="haut")
   D = point(0, 1, etiquette="haut")
   M = point(0.5, 0, etiquette="bas")
   E = point(1.618, 0, etiquette="bas")
   F = point(1.618, 1, etiquette="haut")
   polygone(A, B, C, D, couleur="bleu", remplissage="bleu", opacite_fond=0.2)
   segment(M, C, couleur="orange")
   arc(E, M, C, couleur="orange")
   segment(B, E, couleur="noir", trait="tirets")
   segment(E, F, couleur="noir", trait="tirets")
   segment(F, C, couleur="noir", trait="tirets")
   ```

4. On prend la largeur de la feuille pour unité et on note ~x~ sa longueur. Une feuille A4 est moins de deux fois plus longue que large, donc la feuille pliée a pour longueur ~1~ et pour largeur $\dfrac{x}{2}$. L'égalité des rapports s'écrit :

   $$x=\dfrac{1}{\frac{x}{2}}=\dfrac{2}{x}$$

   Donc ~x^2=2~ et, comme ~x>0~, $x=\sqrt{2}\approx1.414$. Ce n'est pas $\phi$ : **une feuille A4 n'est pas un rectangle d'or.**
