En 1613, pour son mariage, l'astronome Johannes Kepler achète du vin. Le marchand mesure chaque tonneau en y plongeant une simple règle par le trou de bonde, l'ouverture percée en haut du tonneau. Intrigué, Kepler publie en 1615 un livre sur le volume des tonneaux.

**Premier outil : le volume par tranches.** On place un solide le long d'un axe, entre les abscisses ~a~ et ~b~. On le coupe en tranches très minces, perpendiculaires à l'axe. La coupe du solide à l'abscisse ~x~ s'appelle une **section** ; on note ~S(x)~ son aire. Une tranche d'épaisseur $\Delta x$ est presque un cylindre très plat : son volume est à peu près $S(x)\times\Delta x$.

Or $S(x)\times\Delta x$ est aussi l'aire d'un rectangle de largeur $\Delta x$ et de hauteur ~S(x)~. Additionner les tranches, c'est donc additionner des rectangles sous la courbe de la fonction ~S~. Plus les tranches sont minces, plus le total est proche d'une intégrale. On admet que, si ~S~ est continue, le volume ~V~ du solide est exactement :

$$V=\displaystyle\int_a^b S(x)\,\mathrm{d}x$$

**Second outil : la règle des trois sections.** Souvent, on ne connaît pas ~S(x)~ pour tout ~x~. On mesure alors trois sections seulement : les deux bouts, et celle du milieu, à l'abscisse $m=\dfrac{a+b}{2}$. On calcule le nombre :

$$K=\dfrac{b-a}{6}\times\left(S(a)+4S(m)+S(b)\right)$$

C'est la longueur ~b-a~ multipliée par une moyenne des trois aires, où celle du milieu compte quatre fois. Cette règle porte aujourd'hui le nom de Thomas Simpson (XVIIIe siècle). On va voir quand ~K~ est égal à ~V~, et quand il en est seulement proche.

1. **Tester le premier outil.** Retrouver, avec une intégrale, la formule du volume d'un cône de hauteur ~H~ et de rayon de base ~R~. On placera le sommet à l'abscisse ~0~ et le centre de la base à l'abscisse ~H~.
2. **Pourquoi la règle marche-t-elle ?**
   a. On se place sur un intervalle centré $[-c\,;c]$, avec ~c>0~. Démontrer que ~K=V~ si ~S(x)=kx^3+px^2+qx+u~, où ~k~, ~p~, ~q~ et ~u~ sont des réels.
   b. En translatant la figure, étendre ce résultat à un intervalle quelconque $[a\,;b]$. Est-il encore vrai au degré ~4~ ? On pourra étudier $x\mapsto x^4$ sur $[-1\,;1]$.
3. **Le tonneau.** Un tonneau couché mesure ~9~ dm de long. Son rayon est ~2.5~ dm aux deux bouts et ~3~ dm au milieu. On place son axe sur l'intervalle $[-4.5\,;4.5]$, en décimètres. On rappelle que 1 dm³ = 1 L.

   ```figure
   fenetre: -6.6 ; 6.6 ; -4.9 ; 3.4
   taille: grande
   description: Coupe d'un tonneau couché, dans le sens de la longueur. Il est plus large au milieu qu'aux deux bouts. L'axe est en tirets. Trois sections sont tracées, aux abscisses -4.5, 0 et 4.5. Leurs rayons sont 2.5 dm, 3 dm et 2.5 dm. La longueur du tonneau est 9 dm.
   ---
   polygone(point(-4.5, 2.5, visible=faux), point(-4, 2.605, visible=faux), point(-3.5, 2.698, visible=faux), point(-3, 2.778, visible=faux), point(-2.5, 2.846, visible=faux), point(-2, 2.901, visible=faux), point(-1.5, 2.944, visible=faux), point(-1, 2.975, visible=faux), point(-0.5, 2.994, visible=faux), point(0, 3, visible=faux), point(0.5, 2.994, visible=faux), point(1, 2.975, visible=faux), point(1.5, 2.944, visible=faux), point(2, 2.901, visible=faux), point(2.5, 2.846, visible=faux), point(3, 2.778, visible=faux), point(3.5, 2.698, visible=faux), point(4, 2.605, visible=faux), point(4.5, 2.5, visible=faux), point(4.5, -2.5, visible=faux), point(4, -2.605, visible=faux), point(3.5, -2.698, visible=faux), point(3, -2.778, visible=faux), point(2.5, -2.846, visible=faux), point(2, -2.901, visible=faux), point(1.5, -2.944, visible=faux), point(1, -2.975, visible=faux), point(0.5, -2.994, visible=faux), point(0, -3, visible=faux), point(-0.5, -2.994, visible=faux), point(-1, -2.975, visible=faux), point(-1.5, -2.944, visible=faux), point(-2, -2.901, visible=faux), point(-2.5, -2.846, visible=faux), point(-3, -2.778, visible=faux), point(-3.5, -2.698, visible=faux), point(-4, -2.605, visible=faux), point(-4.5, -2.5, visible=faux), couleur="marron", remplissage="marron", opacite_fond=0.12)
   segment(point(-6.3, 0, visible=faux), point(6.3, 0, visible=faux), couleur="gris", trait="tirets")
   segment(point(-4.5, -2.5, visible=faux), point(-4.5, 2.5, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(0, -3, visible=faux), point(0, 3, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(4.5, -2.5, visible=faux), point(4.5, 2.5, visible=faux), couleur="bleu", epaisseur=2)
   texte(-5.65, 1.3, "2.5 dm", couleur="bleu")
   texte(0.95, 1.3, "3 dm", couleur="bleu")
   texte(5.65, 1.3, "2.5 dm", couleur="bleu")
   texte(-5.35, -0.5, "−4.5", couleur="noir")
   texte(0.45, -0.5, "0", couleur="noir")
   texte(5.2, -0.5, "4.5", couleur="noir")
   vecteur(point(-4.5, -3.7, visible=faux), point(4.5, -3.7, visible=faux), couleur="gris")
   vecteur(point(4.5, -3.7, visible=faux), point(-4.5, -3.7, visible=faux), couleur="gris")
   texte(0, -4.3, "9 dm", couleur="noir")
   ```

   a. Encadrer le volume du tonneau à l'aide de deux cylindres, puis l'estimer avec la règle des trois sections. Arrondir au dixième de litre.
   b. On suppose que le profil est un arc de parabole : le rayon à l'abscisse ~x~ est $3-\dfrac{2x^2}{81}$. Calculer le volume exact. De quel pourcentage la règle se trompe-t-elle ?
   c. On suppose maintenant que le profil est un arc d'ellipse. On admet que $S(x)=\pi\left(9-\dfrac{11x^2}{81}\right)$. Quel est le volume exact ?
4. **De la barrique à toute intégrale.** Soit ~f~ une fonction continue sur $[a\,;b]$. On coupe $[a\,;b]$ en ~n~ intervalles de même longueur. Sur chacun, on approche l'intégrale de ~f~ de trois façons : par le rectangle dont la hauteur est la valeur de ~f~ au milieu, par le trapèze, et par la règle des trois sections, où ~f~ remplace ~S~. On additionne les ~n~ résultats : on obtient $M_n$, $T_n$ et $K_n$.
   a. Démontrer que $K_n=\dfrac{2M_n+T_n}{3}$.
   b. Écrire un programme Python qui renvoie $T_n$, $M_n$ et $K_n$. Le tester avec $\displaystyle\int_1^2\dfrac{1}{x}\,\mathrm{d}x$, dont on donnera la valeur exacte. Quand on passe de ~n=5~ à ~n=10~, par combien l'erreur de $T_n$ est-elle à peu près divisée ? et celle de $K_n$ ?
   c. On admet qu'aucune primitive de $x\mapsto\mathrm{e}^{-x^2}$ ne s'écrit avec les fonctions usuelles. Donner une valeur approchée de $\displaystyle\int_0^1\mathrm{e}^{-x^2}\,\mathrm{d}x$.
5. **Le marchand avait-il raison ?** Il fait une seule mesure. Il plonge sa règle dans le tonneau plein, du trou de bonde jusqu'au point le plus éloigné, en bas d'un fond. Il lit la longueur mouillée ~w~, et son prix ne dépend que de ~w~. On remplace le tonneau par un cylindre couché, de longueur ~h~ et de rayon ~r~, avec le trou au milieu.

   ```figure
   fenetre: -5.8 ; 5 ; -1.6 ; 5.8
   taille: moyenne
   description: Coupe d'un tonneau presque cylindrique, couché : un rectangle de longueur h et de hauteur 2r. La règle part du trou de bonde, au milieu du côté du haut, et va jusqu'au coin en bas à droite. Sa longueur mouillée est w.
   ---
   polygone(point(-4, 0, visible=faux), point(4, 0, visible=faux), point(4, 4.4, visible=faux), point(-4, 4.4, visible=faux), couleur="marron", remplissage="marron", opacite_fond=0.12)
   segment(point(0, 4.4, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=3)
   texte(0, 5.1, "trou de bonde", couleur="noir")
   texte(2.5, 2.6, "w", couleur="bleu")
   vecteur(point(-4, -0.6, visible=faux), point(4, -0.6, visible=faux), couleur="gris")
   vecteur(point(4, -0.6, visible=faux), point(-4, -0.6, visible=faux), couleur="gris")
   texte(0, -1.15, "h", couleur="noir")
   vecteur(point(-4.6, 0, visible=faux), point(-4.6, 4.4, visible=faux), couleur="gris")
   vecteur(point(-4.6, 4.4, visible=faux), point(-4.6, 0, visible=faux), couleur="gris")
   texte(-5.2, 2.2, "2r", couleur="noir")
   ```

   a. Le nombre ~w~ est fixé. Exprimer le volume en fonction de ~h~. Pour quelle longueur ~h~ est-il maximal ? Quel est alors le rapport entre la longueur et le diamètre du tonneau ?
   b. La longueur d'un tonneau s'écarte de ~10~ % de cette longueur idéale, en plus ou en moins, pour la même valeur de ~w~. Quel pourcentage du volume maximal perd-on ? Le marchand avait-il raison de se contenter d'une seule mesure ?
