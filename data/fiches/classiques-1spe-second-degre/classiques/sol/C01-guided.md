« Même forme » se traduit par l'égalité de deux rapports, qui conduit à une équation du second degré.

1.
   a. Le rectangle restant a pour côtés ~1~ et ~x-1~. Comme ~x<2~, on a ~x-1<1~ : sa longueur est ~1~ et sa largeur est ~x-1~. Le rapport longueur sur largeur vaut $\dfrac{x}{1}$ pour le grand rectangle et $\dfrac{1}{x-1}$ pour le petit. Le grand rectangle est d'or si et seulement si ces rapports sont égaux.
   b. Comme ~x-1>0~, on peut multiplier les deux membres par ~x-1~ : l'égalité équivaut à ~x(x-1)=1~, c'est-à-dire à ~x^2-x-1=0~.
   c. Le discriminant est $\Delta=1+4=5$. Les solutions sont :

      $$\dfrac{1-\sqrt{5}}{2} \text{ et } \dfrac{1+\sqrt{5}}{2}$$

      La première est négative, car $\sqrt{5}>1$ : elle ne convient pas, puisque ~x>1~. **La seule valeur possible est** $x=\dfrac{1+\sqrt{5}}{2}\approx1.618$. On a bien ~1<x<2~ : l'hypothèse de la question a) est vérifiée.

   d. Si ~x>=2~, alors ~x-1>=1~ : la longueur du rectangle restant est ~x-1~ et sa largeur est ~1~. Son rapport est ~x-1~, qui n'est jamais égal à ~x~. Il n'y a donc pas de rectangle d'or avec ~x>=2~.

2.
   a. L'égalité $\phi^2-\phi-1=0$ donne directement $\phi^2=\phi+1$. On a aussi $\phi^2-\phi=1$, soit $\phi(\phi-1)=1$. En divisant par $\phi$, qui n'est pas nul, on obtient $\dfrac{1}{\phi}=\phi-1$.
   b. On multiplie par $\phi$, puis on remplace $\phi^2$ par $\phi+1$ :

      $$\begin{align*} \phi^3 &= \phi\times\phi^2 \\ &= \phi(\phi+1) \\ &= \phi^2+\phi \\ &= 2\phi+1 \end{align*}$$

      De même :

      $$\begin{align*} \phi^4 &= \phi\times\phi^3 \\ &= \phi(2\phi+1) \\ &= 2\phi^2+\phi \\ &= 2(\phi+1)+\phi \\ &= 3\phi+2 \end{align*}$$

3.
   a. La figure, avec le rectangle de la question c) en tirets :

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

   b. Le triangle ~MBC~ est rectangle en ~B~, avec $MB=\dfrac{1}{2}$ et ~BC=1~. D'après le théorème de Pythagore :

      $$MC^2=\left(\dfrac{1}{2}\right)^2+1^2=\dfrac{5}{4}$$

      Donc $MC=\dfrac{\sqrt{5}}{2}$.

   c. Le point ~E~ est sur le cercle, donc ~ME=MC~. Comme ~M~ est entre ~A~ et ~E~ :

      $$AE=AM+ME=\dfrac{1}{2}+\dfrac{\sqrt{5}}{2}=\dfrac{1+\sqrt{5}}{2}=\phi$$

      Il reste à placer le point ~F~ tel que ~AEFD~ soit un rectangle. Sa longueur est $\phi$ et sa largeur ~AD=1~ : **c'est un rectangle d'or.**

4.
   a. La feuille pliée a pour côtés ~1~ et $\dfrac{x}{2}$. Une feuille A4 est moins de deux fois plus longue que large, donc $\dfrac{x}{2}<1$ : la longueur de la feuille pliée est ~1~ et sa largeur est $\dfrac{x}{2}$. Les deux feuilles ont la même forme, donc les rapports longueur sur largeur sont égaux.
   b. On a $\dfrac{1}{\frac{x}{2}}=\dfrac{2}{x}$. L'égalité devient $x=\dfrac{2}{x}$, soit ~x^2=2~. Comme ~x>0~, $x=\sqrt{2}\approx1.414$. Or $\phi\approx1.618$ : **une feuille A4 n'est pas un rectangle d'or.**
