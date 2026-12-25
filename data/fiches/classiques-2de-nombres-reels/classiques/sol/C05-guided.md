Le demi-cercle fait apparaître des triangles rectangles, et le théorème de Pythagore transforme la longueur ~a~ en un carré.

1. Le segment $[BC]$ mesure ~4~ unités, soit ~8~ cm. On place ~H~ à ~2~ cm de ~B~. On mesure $AH\approx3.5$ cm. Dans l'unité choisie, cela fait **environ ~1.75~**, car $\dfrac{3.5}{2}=1.75$. Une mesure n'est jamais exacte, et $\sqrt{3}\approx1.73$ : on conjecture que **$AH=\sqrt{3}$**.
2.
   a. Le point ~A~ est sur le demi-cercle de diamètre $[BC]$, et il est différent de ~B~ et de ~C~. Or un triangle inscrit dans un demi-cercle, dont un côté est le diamètre, est rectangle. **Donc ~ABC~ est rectangle en ~A~.**
   b. Les droites $(AH)$ et $(BC)$ sont perpendiculaires. Les triangles ~ABH~ et ~ACH~ sont donc rectangles en ~H~. D'après le théorème de Pythagore, **~AB^2=1+h^2~ et ~AC^2=a^2+h^2~**.
   c. Dans le triangle ~ABC~ rectangle en ~A~, on a ~AB^2+AC^2=BC^2~. Donc :

      $$\begin{align*} (1+h^2)+(a^2+h^2) &= (1+a)^2 \\ 1+a^2+2h^2 &= 1+2a+a^2 \\ 2h^2 &= 2a \\ h^2 &= a \end{align*}$$

      Comme ~h~ est une longueur, ~h~ est positif. Donc **$AH=h=\sqrt{a}$**.

3.
   a. Le segment $[IA]$ est un rayon du demi-cercle, dont le diamètre est ~1+a~. Donc **$IA=\dfrac{a+1}{2}$**.

      On gradue la droite $(BC)$ avec ~B~ pour origine : ~H~ a pour abscisse ~1~ et ~I~ a pour abscisse $\dfrac{1+a}{2}$. La distance entre ces deux points est :

      $$IH=\left|\dfrac{1+a}{2}-1\right|=\left|\dfrac{a-1}{2}\right|=\dfrac{|a-1|}{2}$$

   b. Si $a\neq1$, les points ~I~ et ~H~ sont différents et le triangle ~IAH~ est rectangle en ~H~. D'après le théorème de Pythagore, ~IA^2=IH^2+h^2~, donc :

      $$\begin{align*} h^2 &= \left(\dfrac{a+1}{2}\right)^2-\left(\dfrac{a-1}{2}\right)^2 \\ &= \dfrac{a^2+2a+1-(a^2-2a+1)}{4} \\ &= \dfrac{4a}{4}=a \end{align*}$$

      **On retrouve ~h^2=a~.**

      Si ~a=1~, alors ~H~ est le milieu ~I~ : le triangle ~IAH~ est aplati. Dans ce cas, ~AH=IA=1~, et c'est bien $\sqrt{1}$.

      Sur la figure, le triangle ~ABC~ sert à la première preuve et le rayon $[IA]$ à la seconde.

      ```figure
      fenetre: -0.5 ; 3.9 ; -0.5 ; 2.1
      taille: moyenne
      description: La même construction avec le triangle ABC, rectangle en A, et le rayon IA en pointillé.
      ---
      B = point(0, 0, etiquette="bas-gauche")
      C = point(3.4, 0, etiquette="bas-droite")
      H = point(1, 0, etiquette="bas")
      I = point(1.7, 0, etiquette="bas")
      A = point(1, 1.549, etiquette="haut")
      segment(B, C, couleur="noir", epaisseur=2)
      arc(I, rayon=1.7, debut=0, fin=180, couleur="bleu", epaisseur=2)
      segment(A, H, couleur="orange", epaisseur=2)
      angle(C, H, A, marque="carre", couleur="orange")

      segment(A, B, couleur="noir")
      segment(A, C, couleur="noir")
      angle(B, A, C, marque="carre", couleur="noir")
      segment(I, A, couleur="bleu", trait="tirets")
      ```

4.
   a. On obtient $AH=\sqrt{\dfrac{1}{4}}=\dfrac{1}{2}$. **Cette longueur est plus grande que $a=\dfrac{1}{4}$.**
   b. On suppose que ~0<a<1~. Si l'on avait $\sqrt{a}\geqslant1$, alors on aurait $a=\sqrt{a}\times\sqrt{a}\geqslant1$, ce qui est faux. Donc $\sqrt{a}<1$. On multiplie les deux membres par $\sqrt{a}$, qui est strictement positif :

      $$\sqrt{a}\times\sqrt{a}<1\times\sqrt{a}$$

      C'est-à-dire **$a<\sqrt{a}$**.

5.
   a. Le triangle ~ABC~ est encore rectangle en ~A~, et ~BC=p+q~. Avec le théorème de Pythagore dans ~ABH~, ~ACH~ et ~ABC~ :

      $$\begin{align*} (p^2+AH^2)+(q^2+AH^2) &= (p+q)^2 \\ p^2+q^2+2AH^2 &= p^2+2pq+q^2 \\ AH^2 &= pq \end{align*}$$

      L'aire du carré de côté $[AH]$ est ~AH^2~ et celle du rectangle est ~pq~ : **ces deux aires sont égales**.

   b. Pour le rectangle de ~2~ sur ~8~, le côté du carré est $\sqrt{2\times8}=\sqrt{16}$, c'est-à-dire **~4~**. Pour celui de ~3~ sur ~5~, le côté du carré est **$\sqrt{15}$**.

6.
   a. On fait la construction avec ~a=2~ : on obtient un segment de longueur $\sqrt{2}$. On recommence la construction avec $a=\sqrt{2}$ : on obtient un segment de longueur $x=\sqrt{\sqrt{2}}$. On vérifie :

      $$x^4=(x^2)^2=(\sqrt{2})^2=2$$

      **La longueur construite convient, et $x\approx1.19$.**

   b. On fait la construction avec ~a=5~ : on obtient un segment de longueur $\sqrt{5}$. On le prolonge d'une longueur ~1~ avec le compas : on obtient un segment de longueur $1+\sqrt{5}$. On place son milieu : **chaque moitié mesure $\dfrac{1+\sqrt{5}}{2}$**.
