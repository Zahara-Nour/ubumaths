En 1613, pour son mariage, l'astronome Johannes Kepler achète du vin. Le marchand mesure chaque tonneau en y plongeant une simple règle par le trou de bonde, l'ouverture percée en haut du tonneau. Intrigué, Kepler publie en 1615 un livre sur le volume des tonneaux.

**Premier outil : le volume par tranches.** On place un solide le long d'un axe, entre les abscisses ~a~ et ~b~. On le coupe en tranches très minces, perpendiculaires à l'axe. La coupe du solide à l'abscisse ~x~ s'appelle une **section** ; on note ~S(x)~ son aire. Une tranche d'épaisseur $\Delta x$ est presque un cylindre très plat : son volume est à peu près $S(x)\times\Delta x$.

Or $S(x)\times\Delta x$ est aussi l'aire d'un rectangle de largeur $\Delta x$ et de hauteur ~S(x)~. Additionner les tranches, c'est donc additionner des rectangles sous la courbe de la fonction ~S~. Plus les tranches sont minces, plus le total est proche d'une intégrale. On admet que, si ~S~ est continue, le volume ~V~ du solide est exactement :

$$V=\displaystyle\int_a^b S(x)\,\mathrm{d}x$$

**Second outil : la règle des trois sections.** Souvent, on ne connaît pas ~S(x)~ pour tout ~x~. On mesure alors trois sections seulement : les deux bouts, et celle du milieu, à l'abscisse $m=\dfrac{a+b}{2}$. On calcule le nombre :

$$K=\dfrac{b-a}{6}\times\left(S(a)+4S(m)+S(b)\right)$$

C'est la longueur ~b-a~ multipliée par une moyenne des trois aires, où celle du milieu compte quatre fois. Cette règle porte aujourd'hui le nom de Thomas Simpson (XVIIIe siècle). On va voir quand ~K~ est égal à ~V~, et quand il en est seulement proche.

1. **Tester le premier outil.** Un cône a pour hauteur ~H~ et pour rayon de base ~R~. On place son sommet à l'abscisse ~0~ et le centre de sa base à l'abscisse ~H~.
   a. Soit ~x~ dans $[0\,;H]$. La section à l'abscisse ~x~ est un disque. Avec le théorème de Thalès, montrer que son rayon est $\dfrac{Rx}{H}$. En déduire ~S(x)~.
   b. Calculer le volume du cône avec une intégrale. Quelle formule connue retrouve-t-on ?
2. **Pourquoi la règle marche-t-elle ?** On se place d'abord sur un intervalle centré $[-c\,;c]$, avec ~c>0~. Son milieu est ~0~ et sa longueur est ~2c~.
   a. On suppose que ~S(x)=px^2+qx+u~, où ~p~, ~q~ et ~u~ sont des réels. Calculer $V=\displaystyle\int_{-c}^{c}S(x)\,\mathrm{d}x$, puis ~K~. Montrer que ~V~ et ~K~ sont tous les deux égaux à $\dfrac{2pc^3}{3}+2uc$.
   b. On ajoute un terme de degré ~3~ : ~S(x)=kx^3+px^2+qx+u~. Montrer que ni ~V~ ni ~K~ ne changent.
   c. Soit maintenant un intervalle quelconque $[a\,;b]$, de milieu ~m~. On translate la figure pour amener ~m~ en ~0~ : la fonction devient $x\mapsto S(x+m)$. Expliquer pourquoi la règle reste exacte pour tous les polynômes de degré inférieur ou égal à ~3~.
   d. Comparer l'intégrale et le nombre ~K~ pour la fonction $x\mapsto x^4$ sur $[-1\,;1]$. Conclure.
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

   a. Quel cylindre de même longueur est contenu dans le tonneau ? Quel cylindre le contient ? En déduire un encadrement du volume, en litres, au dixième près.
   b. Calculer ~K~ avec les trois sections. Donner la valeur exacte, puis l'arrondi au dixième de litre.
   c. On suppose que le profil du tonneau est un arc de parabole : le rayon à l'abscisse ~x~ est $3-\dfrac{2x^2}{81}$. Vérifier ce rayon au milieu et aux deux bouts. Exprimer ~S(x)~ sous forme développée, puis calculer ~V~. De quel pourcentage de ~V~ la règle se trompe-t-elle ?
   d. On suppose maintenant que le profil est un arc d'ellipse. On admet que $S(x)=\pi\left(9-\dfrac{11x^2}{81}\right)$. Vérifier les trois sections. Pourquoi connaît-on le volume sans calculer d'intégrale ?
4. **De la barrique à toute intégrale.** Soit ~f~ une fonction continue sur $[a\,;b]$, et $m=\dfrac{a+b}{2}$. On remplace ~S~ par ~f~ dans la règle : ~K~ est alors une valeur approchée de $\displaystyle\int_a^b f(x)\,\mathrm{d}x$. On note $M=(b-a)\times f(m)$ la valeur donnée par le rectangle du milieu, et $T=(b-a)\times\dfrac{f(a)+f(b)}{2}$ celle donnée par le trapèze.
   a. Démontrer que $K=\dfrac{2M+T}{3}$.
   b. On prend $f(x)=\dfrac{1}{x}$ sur $[1\,;2]$. Calculer la valeur exacte de l'intégrale, puis ~T~, ~M~ et ~K~. Lequel des trois est le plus proche de l'intégrale ?
   c. Pour être plus précis, on coupe $[a\,;b]$ en ~n~ intervalles de même longueur. On calcule ~M~ et ~T~ sur chacun, et on additionne : on obtient $M_n$ et $T_n$. On pose $K_n=\dfrac{2M_n+T_n}{3}$. Compléter le programme, qui renvoie $T_n$, $M_n$ et $K_n$. L'exécuter pour ~n=2~ et ~n=10~.

      ```python
      from math import exp

      def f(x):
          return 1 / x

      def approche(a, b, n):
          pas = (b - a) / n
          M = 0
          T = 0
          for i in range(n):
              x = a + i * pas
              y = x + pas
              M = M + pas * f(.........)
              T = T + pas * (.........) / 2
          K = .........
          return T, M, K
      ```

   d. Calculer l'écart entre $T_n$ et $\ln(2)$ pour ~n=5~, puis pour ~n=10~. Faire de même avec $K_n$. Quand ~n~ double, par combien chaque écart est-il à peu près divisé ?
   e. On admet qu'aucune primitive de $x\mapsto\mathrm{e}^{-x^2}$ ne s'écrit avec les fonctions usuelles. Donner une valeur approchée de $\displaystyle\int_0^1\mathrm{e}^{-x^2}\,\mathrm{d}x$ avec $K_{10}$.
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

   a. Montrer que $w^2=\left(\dfrac{h}{2}\right)^2+(2r)^2$. En déduire que ~0<h<2w~ et que le volume est :

      $$V(h)=\dfrac{\pi}{4}\left(w^2h-\dfrac{h^3}{4}\right)$$
   b. Le nombre ~w~ est fixé. Étudier les variations de ~V~ sur $]0\,;2w[$. Montrer que le volume est maximal quand ~h~ vaut $\dfrac{2w}{\sqrt{3}}$.
   c. Montrer que, pour cette longueur idéale, $h=\sqrt{2}\times2r$. Interpréter.
   d. La longueur d'un tonneau est ~t~ fois la longueur idéale, avec $0<t<\sqrt{3}$. Montrer que son volume, divisé par le volume maximal, vaut $\dfrac{3t-t^3}{2}$. Calculer ce quotient pour ~t=0.9~ et ~t=1.1~.
   e. Que vaut la dérivée de ~V~ au maximum ? Expliquer pourquoi une seule mesure peut suffire au marchand.
