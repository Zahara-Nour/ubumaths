Deux instants au hasard, c'est un point au hasard dans un carré : la probabilité devient une aire.

1. Ils se rencontrent si leurs arrivées sont séparées d'au plus ~15~ minutes. Si Ada arrive la première, cela s'écrit $Y\leqslant X+15$ ; si Basile arrive le premier, $Y\geqslant X-15$. **La condition est donc $X-15\leqslant Y\leqslant X+15$.** Le point ~M~ doit être dans la bande située entre les droites d'équations $y=x-15$ et $y=x+15$.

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

   Il reste deux triangles rectangles isocèles. Les côtés de l'angle droit mesurent ~60-15=45~, donc l'aire totale des triangles est :

   $$2\times\dfrac{45\times 45}{2}=45^2=2025$$

   L'aire du carré est $60^2=3600$. La probabilité de rencontre est :

   $$1-\dfrac{2025}{3600}=1-\dfrac{9}{16}=\dfrac{7}{16}=0.4375$$

   **Les deux amis se rencontrent avec la probabilité $\dfrac{7}{16}$ : c'est moins d'une chance sur deux.**

2. On refait le même raisonnement avec ~a~ à la place de ~15~. Les deux triangles ont pour côté ~60-a~, et pour aire totale $(60-a)^2$. On note $p(a)$ la probabilité de rencontre :

   $$\begin{align*} p(a) &= 1-\dfrac{(60-a)^2}{60^2} \\ &= 1-\left(1-\dfrac{a}{60}\right)^2 \end{align*}$$

   On résout $p(a)=0.5$. Comme $a\leqslant 60$, le nombre $1-\dfrac{a}{60}$ est positif :

   $$\begin{align*} \left(1-\dfrac{a}{60}\right)^2 &= 0.5 \\ 1-\dfrac{a}{60} &= \sqrt{0.5} \\ a &= 60\left(1-\sqrt{0.5}\right) \\ a &\approx 17.6 \end{align*}$$

   De même, $p(a)=0.9$ donne $\left(1-\dfrac{a}{60}\right)^2=0.1$, donc :

   $$a=60\left(1-\sqrt{0.1}\right)\approx 41.0$$

   **Ils doivent s'attendre environ ~17.6~ minutes pour avoir une chance sur deux, et environ ~41~ minutes pour ~90~ % de chances.**

3. L'évènement $\{D\leqslant t\}$ signifie que les arrivées sont séparées d'au plus ~t~ minutes. C'est la rencontre de la question 2), avec une attente de ~t~ minutes. La fonction de répartition de ~D~ est donc, pour tout ~t~ de $[0\,;60]$ :

   $$\begin{align*} P(D\leqslant t) &= 1-\left(1-\dfrac{t}{60}\right)^2 \\ &= \dfrac{t}{30}-\dfrac{t^2}{3600} \end{align*}$$

   On dérive pour obtenir une densité ~f~ sur $[0\,;60]$ :

   $$\begin{align*} f(t) &= \dfrac{1}{30}-\dfrac{t}{1800} \\ &= \dfrac{1}{30}\left(1-\dfrac{t}{60}\right) \end{align*}$$

   Elle est positive et décroissante : les petits écarts sont les plus probables. L'espérance est l'intégrale de $t\times f(t)$ :

   $$\begin{align*} E(D) &= \displaystyle\int_0^{60}\left(\dfrac{t}{30}-\dfrac{t^2}{1800}\right)\,\mathrm{d}t \\ &= \left[\dfrac{t^2}{60}-\dfrac{t^3}{5400}\right]_0^{60} \\ &= 60-40=20 \end{align*}$$

   **Les deux arrivées sont séparées de ~20~ minutes en moyenne**, soit un tiers de l'heure.

4. Quand Ada arrive à l'instant ~x~, Basile doit arriver entre ~x-15~ et ~x+15~, tout en restant entre ~0~ et ~60~. On divise la longueur de l'intervalle obtenu par ~60~.

   - Sur $[0\,;15]$, Basile arrive entre ~0~ et ~x+15~ : **$g(x)=\dfrac{x+15}{60}$**.
   - Sur $[15\,;45]$, l'intervalle entier convient, de longueur ~30~ : **$g(x)=\dfrac{1}{2}$**.
   - Sur $[45\,;60]$, Basile arrive entre ~x-15~ et ~60~, soit une longueur ~75-x~ : **$g(x)=\dfrac{75-x}{60}$**.

   On calcule les trois intégrales :

   $$\begin{align*} \displaystyle\int_0^{15}\dfrac{x+15}{60}\,\mathrm{d}x &= \left[\dfrac{x^2}{120}+\dfrac{x}{4}\right]_0^{15} \\ &= 1.875+3.75=5.625 \end{align*}$$

   $$\displaystyle\int_{15}^{45}\dfrac{1}{2}\,\mathrm{d}x=\dfrac{1}{2}\times 30=15$$

   $$\begin{align*} \displaystyle\int_{45}^{60}\dfrac{75-x}{60}\,\mathrm{d}x &= \left[\dfrac{5x}{4}-\dfrac{x^2}{120}\right]_{45}^{60} \\ &= 45-39.375=5.625 \end{align*}$$

   On les additionne avec la relation de Chasles. La valeur moyenne de ~g~ est :

   $$\dfrac{5.625+15+5.625}{60}=\dfrac{26.25}{60}=0.4375=\dfrac{7}{16}$$

   **On retrouve la probabilité $\dfrac{7}{16}$ de la question 1).**
