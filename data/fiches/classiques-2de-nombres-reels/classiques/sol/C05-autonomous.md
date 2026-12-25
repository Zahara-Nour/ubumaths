Le demi-cercle fait apparaître des triangles rectangles, et le théorème de Pythagore transforme la longueur ~a~ en un carré.

1. Pour ~a=3~, le segment $[BC]$ mesure ~4~ unités, soit ~8~ cm, et le point ~H~ est à ~2~ cm de ~B~. On mesure $AH\approx3.5$ cm, soit environ ~1.75~ unité, ce qui est proche de $\sqrt{3}\approx1.73$.

   **Démonstration.** On note ~h=AH~. Le point ~A~ est sur le demi-cercle de diamètre $[BC]$, et il est différent de ~B~ et de ~C~ : le triangle ~ABC~, inscrit dans ce demi-cercle, est rectangle en ~A~. Les triangles ~ABH~ et ~ACH~ sont rectangles en ~H~, car $(AH)$ est perpendiculaire à $(BC)$.

   D'après le théorème de Pythagore, ~AB^2=1+h^2~ et ~AC^2=a^2+h^2~. De plus ~AB^2+AC^2=BC^2~, donc :

   $$\begin{align*} (1+h^2)+(a^2+h^2) &= (1+a)^2 \\ 1+a^2+2h^2 &= 1+2a+a^2 \\ h^2 &= a \end{align*}$$

   Une longueur est positive, donc **$AH=\sqrt{a}$**.

   Autre preuve possible si $a\neq1$ : on applique le théorème de Pythagore dans le triangle ~IAH~, avec $IA=\dfrac{a+1}{2}$ et $IH=\dfrac{|a-1|}{2}$.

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

2. On fait la même construction avec ~BH=2~ cm et ~HC=6~ cm, donc ~BC=8~ cm. Les mêmes triangles sont rectangles, donc :

   $$\begin{align*} (2^2+AH^2)+(6^2+AH^2) &= 8^2 \\ 2AH^2 &= 64-4-36=24 \\ AH^2 &= 12 \end{align*}$$

   L'aire du rectangle est aussi $2\times6=12$ cm². **Le carré de côté $[AH]$ a donc la même aire que le rectangle.** Son côté mesure $\sqrt{12}=\sqrt{4\times3}$, c'est-à-dire **$2\sqrt{3}$ cm**, soit environ ~3.46~ cm. Pour finir le carré, on trace les perpendiculaires à $(AH)$ en ~A~ et en ~H~, puis on y reporte la longueur ~AH~ au compas.

3. **Pour $\dfrac{1+\sqrt{5}}{2}$.** On fait la construction avec ~a=5~ : on obtient un segment de longueur $\sqrt{5}$. On le prolonge d'une longueur ~1~ avec le compas : le nouveau segment mesure $1+\sqrt{5}$. On place son milieu : chaque moitié mesure $\dfrac{1+\sqrt{5}}{2}$.

   **Pour $\sqrt{\sqrt{2}}$.** On fait la construction avec ~a=2~ : on obtient un segment de longueur $\sqrt{2}$. On recommence la construction avec $a=\sqrt{2}$ : on obtient un segment de longueur $\sqrt{\sqrt{2}}$.

4. **On sait construire les trois longueurs.**

   **Pour $\sqrt{2}$**, on fait la construction avec ~a=2~. On peut aussi tracer la diagonale d'un carré de côté ~1~.

   **Pour $\dfrac{1}{3}$**, on utilise le théorème de Thalès. On trace un segment $[MN]$ de longueur ~1~ et une demi-droite d'origine ~M~ qui n'est pas portée par $(MN)$. Avec le compas, on place sur cette demi-droite trois points ~P~, ~Q~ et ~R~ tels que ~MP=PQ=QR~. On trace la droite $(RN)$, puis la parallèle à $(RN)$ passant par ~P~ : pour cela, on trace la perpendiculaire à $(RN)$ passant par ~P~, puis la perpendiculaire en ~P~ à cette nouvelle droite. Cette parallèle coupe $[MN]$ en un point ~S~. D'après le théorème de Thalès dans le triangle ~MNR~ :

   $$\dfrac{MS}{MN}=\dfrac{MP}{MR}=\dfrac{1}{3}$$

   Comme ~MN=1~, on a $MS=\dfrac{1}{3}$.

   **Pour $\sqrt{1+\sqrt{3}}$**, on fait la construction avec ~a=3~ : on obtient un segment de longueur $\sqrt{3}$. On le prolonge d'une longueur ~1~. On recommence alors la construction avec $a=1+\sqrt{3}$ : on obtient un segment de longueur $\sqrt{1+\sqrt{3}}$.
