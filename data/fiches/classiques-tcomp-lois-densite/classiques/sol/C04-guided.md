Deux instants au hasard, c'est un point au hasard dans un carré : la probabilité devient une aire.

1.
   a. Ils se rencontrent si leurs arrivées sont séparées d'au plus ~15~ minutes. Basile doit donc arriver **entre 12 h 05 et 12 h 35**. Cet intervalle dure ~30~ minutes, donc la probabilité est $\dfrac{30}{60}=\dfrac{1}{2}$.
   b. Le rendez-vous commence à 12 h. Basile doit donc arriver **entre 12 h et 12 h 20**, et la probabilité est $\dfrac{20}{60}=\dfrac{1}{3}$. **Arriver trop tôt diminue les chances de rencontre.**

2.
   a. Si Ada arrive la première, elle attend ~15~ minutes : ils se rencontrent si $Y\leqslant X+15$. Si Basile arrive le premier, ils se rencontrent si $X\leqslant Y+15$, c'est-à-dire $X-15\leqslant Y$. Dans le premier cas, l'inégalité $X-15\leqslant Y$ est vraie aussi, car $X\leqslant Y$. Dans le second, $Y\leqslant X+15$ est vraie aussi, car $Y\leqslant X$. **Ils se rencontrent donc si et seulement si $X-15\leqslant Y\leqslant X+15$.**

   b. On trace les droites d'équations $y=x+15$ et $y=x-15$. Le point ~M~ doit être entre les deux, dans la bande coloriée.

      ```figure
      fenetre: -9 ; 68 ; -11 ; 68
      taille: moyenne
      description: Le carré de côté 60. La bande située entre les droites d'équations y = x − 15 et y = x + 15 est coloriée en bleu. Il reste deux triangles rectangles isocèles blancs, en haut à gauche et en bas à droite, dont les côtés de l'angle droit mesurent 45.
      ---
      polygone(point(0, 0, visible=faux), point(15, 0, visible=faux), point(60, 45, visible=faux), point(60, 60, visible=faux), point(45, 60, visible=faux), point(0, 15, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.3)
      polygone(point(0, 0, visible=faux), point(60, 0, visible=faux), point(60, 60, visible=faux), point(0, 60, visible=faux), couleur="noir", epaisseur=2)
      texte(0, -3.5, "0", couleur="noir")
      texte(15, -3.5, "15", couleur="noir")
      texte(60, -3.5, "60", couleur="noir")
      texte(-4, 15, "15", couleur="noir")
      texte(-4, 60, "60", couleur="noir")
      texte(37.5, 4, "45", couleur="orange")
      texte(55.5, 22.5, "45", couleur="orange")
      texte(4.5, 37.5, "45", couleur="orange")
      texte(22.5, 56, "45", couleur="orange")
      texte(30, 30, "rencontre", couleur="bleu")
      texte(30, -8.5, "X : arrivée d'Ada", couleur="noir")
      texte(17, 64.5, "Y : arrivée de Basile", couleur="noir")
      ```

3.
   a. La partie non coloriée est formée de deux triangles rectangles isocèles. Les côtés de l'angle droit mesurent ~60-15=45~. L'aire totale est :

      $$2\times\dfrac{45\times 45}{2}=45^2=2025$$

   b. L'aire du carré est $60^2=3600$. La probabilité de ne pas se rencontrer est $\dfrac{2025}{3600}=\dfrac{9}{16}$, donc la probabilité de se rencontrer est :

      $$1-\dfrac{9}{16}=\dfrac{7}{16}=0.4375$$

      **Les deux amis se rencontrent avec la probabilité $\dfrac{7}{16}$ : c'est moins d'une chance sur deux.**

4.
   a. On refait le même raisonnement avec ~a~ à la place de ~15~. Les deux triangles à retirer sont rectangles isocèles, de côté ~60-a~, et leur aire totale est $(60-a)^2$. Donc :

      $$\begin{align*} p(a) &= 1-\dfrac{(60-a)^2}{60^2} \\ &= 1-\left(\dfrac{60-a}{60}\right)^2 \\ &= 1-\left(1-\dfrac{a}{60}\right)^2 \end{align*}$$

      **La formule est démontrée.** Pour ~a=15~, on retrouve $1-0.75^2=0.4375$.

   b. On résout $p(a)=0.5$. Comme $a\leqslant 60$, le nombre $1-\dfrac{a}{60}$ est positif :

      $$\begin{align*} \left(1-\dfrac{a}{60}\right)^2 &= 0.5 \\ 1-\dfrac{a}{60} &= \sqrt{0.5} \\ a &= 60\left(1-\sqrt{0.5}\right) \\ a &\approx 17.6 \end{align*}$$

      De même, $p(a)=0.9$ donne $\left(1-\dfrac{a}{60}\right)^2=0.1$, donc :

      $$a=60\left(1-\sqrt{0.1}\right)\approx 41.0$$

      **Ils doivent s'attendre environ ~17.6~ minutes pour avoir une chance sur deux, et environ ~41~ minutes pour ~90~ % de chances.**

5.
   a. S'ils s'attendaient ~t~ minutes, ils se rencontreraient quand leurs arrivées sont séparées d'au plus ~t~ minutes, c'est-à-dire quand $D\leqslant t$. **Donc $P(D\leqslant t)=p(t)$** pour tout ~t~ de $[0\,;60]$. On développe pour dériver plus facilement :

      $$\begin{align*} p(t) &= 1-\left(1-\dfrac{t}{30}+\dfrac{t^2}{3600}\right) \\ &= \dfrac{t}{30}-\dfrac{t^2}{3600} \end{align*}$$

      Une densité est la dérivée de la fonction de répartition :

      $$\begin{align*} f(t) &= \dfrac{1}{30}-\dfrac{2t}{3600} \\ &= \dfrac{1}{30}\left(1-\dfrac{t}{60}\right) \end{align*}$$

      **C'est la densité annoncée.** Elle est positive sur $[0\,;60]$ et décroissante : les petits écarts sont les plus probables.

   b. On intègre $t\times f(t)=\dfrac{t}{30}-\dfrac{t^2}{1800}$ :

      $$\begin{align*} E(D) &= \displaystyle\int_0^{60}\left(\dfrac{t}{30}-\dfrac{t^2}{1800}\right)\,\mathrm{d}t \\ &= \left[\dfrac{t^2}{60}-\dfrac{t^3}{5400}\right]_0^{60} \\ &= 60-40=20 \end{align*}$$

      **Les deux arrivées sont séparées de ~20~ minutes en moyenne**, soit un tiers de l'heure. C'est plus que les ~15~ minutes d'attente.

6.
   a. Quand Ada arrive à l'instant ~x~, Basile doit arriver entre ~x-15~ et ~x+15~, tout en restant entre ~0~ et ~60~. On divise la longueur de l'intervalle obtenu par ~60~.

      - Sur $[0\,;15]$, Basile arrive entre ~0~ et ~x+15~ : **$g(x)=\dfrac{x+15}{60}$**.
      - Sur $[15\,;45]$, l'intervalle entier convient, de longueur ~30~ : **$g(x)=\dfrac{1}{2}$**.
      - Sur $[45\,;60]$, Basile arrive entre ~x-15~ et ~60~, soit une longueur ~75-x~ : **$g(x)=\dfrac{75-x}{60}$**.

   b. On calcule les trois intégrales, puis on les additionne avec la relation de Chasles :

      $$\begin{align*} \displaystyle\int_0^{15}\dfrac{x+15}{60}\,\mathrm{d}x &= \left[\dfrac{x^2}{120}+\dfrac{x}{4}\right]_0^{15} \\ &= 1.875+3.75=5.625 \end{align*}$$

      $$\displaystyle\int_{15}^{45}\dfrac{1}{2}\,\mathrm{d}x=\dfrac{1}{2}\times 30=15$$

      $$\begin{align*} \displaystyle\int_{45}^{60}\dfrac{75-x}{60}\,\mathrm{d}x &= \left[\dfrac{5x}{4}-\dfrac{x^2}{120}\right]_{45}^{60} \\ &= (75-30)-(56.25-16.875) \\ &= 45-39.375=5.625 \end{align*}$$

      La première et la dernière sont égales : arriver au début ou à la fin de l'heure, c'est la même situation. La valeur moyenne de ~g~ est :

      $$\dfrac{5.625+15+5.625}{60}=\dfrac{26.25}{60}=0.4375=\dfrac{7}{16}$$

      **On retrouve la probabilité $\dfrac{7}{16}$ de la question 3) b).**
