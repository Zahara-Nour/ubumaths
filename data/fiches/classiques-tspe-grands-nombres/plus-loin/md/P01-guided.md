L'inégalité de Bienaymé-Tchebychev majore, pour toutes les lois, la probabilité de s'écarter de l'espérance. Peut-on faire mieux, et dire presque exactement ce que vaut cette probabilité ? Oui, quand on additionne beaucoup de variables aléatoires indépendantes de même loi : une courbe apparaît, toujours la même.

1. **Centrer et réduire.** Soit ~S~ une variable aléatoire d'espérance $\mu$ et d'écart type $\sigma$, avec $\sigma>0$. **Centrer** ~S~, c'est lui retrancher $\mu$ : on obtient l'écart à la moyenne. **Réduire**, c'est ensuite diviser par $\sigma$ : on compte cet écart en nombre d'écarts types. On pose donc :

   $$Z=\dfrac{S-\mu}{\sigma}$$

   Par exemple, si $\mu=10$ et $\sigma=2$, la valeur ~13~ de ~S~ donne la valeur ~1.5~ de ~Z~ : elle dépasse la moyenne d'un écart type et demi.

   a. Démontrer que $E(Z)=0$ et que $V(Z)=1$.
   b. Soit ~t~ un réel strictement positif. Avec l'inégalité de Bienaymé-Tchebychev, montrer que $P(|Z|\geqslant t)\leqslant\dfrac{1}{t^2}$.
   c. En déduire un minorant de $P(|Z|<t)$ pour ~t=1~, ~t=2~ et ~t=3~.
2. **Un dessin pour une pièce.** Soit ~m~ un entier, $m\geqslant1$. On lance ~2m~ fois une pièce équilibrée, de façon indépendante, et ~S~ est le nombre de piles. On note encore $\mu$ son espérance, $\sigma$ son écart type et ~Z~ la variable centrée réduite de la question 1).

   On dessine la loi de ~Z~. Quand ~S~ prend la valeur ~k~, ~Z~ prend la valeur $\dfrac{k-\mu}{\sigma}$. Pour chaque entier ~k~ de ~0~ à ~2m~, on trace un rectangle posé sur l'axe des abscisses, centré sur l'abscisse $\dfrac{k-\mu}{\sigma}$, de largeur $\dfrac{1}{\sigma}$ et d'aire $P(S=k)$. **Sur ce dessin, une probabilité est une aire** : la probabilité que ~Z~ prenne l'une de plusieurs valeurs est la somme des aires des rectangles correspondants.

   Par exemple, pour ~4~ lancers, l'écart type vaut ~1~. Voici le dessin ; chaque rectangle porte son aire, et les abscisses sont les valeurs de ~Z~.

   ```figure
   fenetre: -3.2 ; 3.2 ; -0.6 ; 2.9
   taille: moyenne
   description: Cinq rectangles côte à côte, de largeur 1, centrés sur les abscisses -2, -1, 0, 1 et 2. Leurs aires sont 1/16, 1/4, 3/8, 1/4 et 1/16.
   ---
   segment(point(-3.1, 0, visible=faux), point(3.1, 0, visible=faux), couleur="noir")
   polygone(point(-2.5, 0, visible=faux), point(-1.5, 0, visible=faux), point(-1.5, 0.375, visible=faux), point(-2.5, 0.375, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
   polygone(point(-1.5, 0, visible=faux), point(-0.5, 0, visible=faux), point(-0.5, 1.5, visible=faux), point(-1.5, 1.5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
   polygone(point(-0.5, 0, visible=faux), point(0.5, 0, visible=faux), point(0.5, 2.25, visible=faux), point(-0.5, 2.25, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
   polygone(point(0.5, 0, visible=faux), point(1.5, 0, visible=faux), point(1.5, 1.5, visible=faux), point(0.5, 1.5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
   polygone(point(1.5, 0, visible=faux), point(2.5, 0, visible=faux), point(2.5, 0.375, visible=faux), point(1.5, 0.375, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
   texte(-2, 0.675, "1/16", couleur="bleu")
   texte(-2, -0.3, "-2")
   texte(-1, 1.8, "1/4", couleur="bleu")
   texte(-1, -0.3, "-1")
   texte(0, 2.55, "3/8", couleur="bleu")
   texte(0, -0.3, "0")
   texte(1, 1.8, "1/4", couleur="bleu")
   texte(1, -0.3, "1")
   texte(2, 0.675, "1/16", couleur="bleu")
   texte(2, -0.3, "2")
   ```

   a. Donner la loi de ~S~. Montrer que $\mu=m$ et que $m=2\sigma^2$.
   b. Expliquer pourquoi deux rectangles voisins se touchent sans se chevaucher, pourquoi la hauteur du rectangle numéro ~k~ est $\sigma P(S=k)$, et pourquoi l'aire totale des rectangles vaut ~1~.
   c. On lance la pièce ~100~ fois. Calculer $\sigma$. Pour ~k=50~, ~k=55~ et ~k=60~, donner l'abscisse du centre du rectangle et, avec la calculatrice, sa hauteur (arrondir à $10^{-4}$ près).
3. **D'un rectangle au suivant.** Soit ~j~ un entier tel que $-m\leqslant j\leqslant m-1$.
   a. Montrer que :

      $$\dfrac{P(S=m+j+1)}{P(S=m+j)}=\dfrac{m-j}{m+j+1}$$

   b. Quand une hauteur passe de $y_1$ à $y_2$, sa **variation relative** est $\dfrac{y_2-y_1}{y_1}$. Montrer qu'entre le rectangle de la valeur ~m+j~ et le suivant, la variation relative de la hauteur est $-\dfrac{2j+1}{m+j+1}$.
   c. On note $z=\dfrac{j}{\sigma}$ l'abscisse du centre du rectangle de la valeur ~m+j~. Le **pas**, c'est-à-dire l'écart entre deux centres voisins, est $\dfrac{1}{\sigma}$. Montrer que la variation relative, divisée par le pas, est égale à :

      $$-\dfrac{\sigma(2z\sigma+1)}{2\sigma^2+z\sigma+1}$$

   d. On fixe le réel ~z~. Déterminer la limite de cette expression quand $\sigma$ tend vers $+\infty$.
4. **L'équation de la courbe.** Quand le nombre de lancers augmente, les rectangles deviennent très étroits. On admet que leurs sommets se rapprochent de la courbe d'une fonction ~f~, dérivable et strictement positive sur $\mathbb{R}$. Une variation de hauteur divisée par le pas est un taux de variation : elle se rapproche de $f'(z)$. D'après la question 3) d), le quotient $\dfrac{f'(z)}{f(z)}$ doit donc être égal à $-z$. On admet ainsi que, pour tout réel ~z~ :

   $$f'(z)=-zf(z)$$

   a. Pour tout réel ~z~, on pose $g(z)=f(z)e^{\frac{z^2}{2}}$. Montrer que la fonction ~g~ est constante.
   b. En déduire qu'il existe un réel ~C>0~ tel que, pour tout réel ~z~, $f(z)=Ce^{-\frac{z^2}{2}}$.
   c. Les rectangles ont une aire totale égale à ~1~. On admet que l'aire totale sous la courbe de ~f~ vaut aussi ~1~, et que cela impose $C=\dfrac{1}{\sqrt{2\pi}}$. Calculer $f(0)$, $f(1)$ et $f(2)$ à $10^{-4}$ près, et comparer avec la question 2) c).
   d. Étudier la parité de ~f~, ses limites et ses variations. Montrer que $f''(z)=(z^2-1)f(z)$, en déduire les points d'inflexion, puis tracer la courbe de ~f~.
5. **Le théorème central limite.** Cette courbe, appelée **courbe en cloche**, ne sert pas que pour les pièces. Soit $X_1$, $X_2$, …, $X_n$ un échantillon d'une loi quelconque, d'écart type non nul. On note $S_n$ la somme de ces variables, $\mu_n$ son espérance, $\sigma_n$ son écart type, et $Z_n=\dfrac{S_n-\mu_n}{\sigma_n}$. On admet le **théorème central limite** : pour tous réels ~a~ et ~b~ tels que ~a<b~,

   $$\lim\limits_{n \to +\infty} P(a\leqslant Z_n\leqslant b)=\int_a^b f(z)\,dz$$

   Autrement dit, quand ~n~ est grand, cette probabilité est presque égale à l'aire sous la courbe de ~f~ entre ~a~ et ~b~. Que l'on additionne des dés, des pièces ou des réponses à un sondage, la courbe est la même.

   Aucune primitive de ~f~ ne s'écrit avec les fonctions connues (on l'admet). On calcule donc l'aire en la découpant en ~10000~ rectangles de même largeur.

   a. Compléter cette fonction, qui renvoie une valeur approchée de l'aire sous la courbe de ~f~ entre `a` et `b`.

      ```python
      from math import exp, pi, sqrt

      def f(z):
          return exp(-z**2/2) / sqrt(2*pi)

      def aire(a, b):
          largeur = .........
          somme = 0
          for i in range(10000):
              z = a + i*largeur
              somme = somme + .........
          return somme
      ```

   b. Donner à $10^{-4}$ près l'aire entre $-t$ et ~t~ pour ~t=1~, ~t=1.96~, ~t=2~ et ~t=3~. Comparer avec les minorants de la question 1) c).
6. **Deux applications.** Dans cette question, ~n~ est grand, et on remplace les probabilités sur $Z_n$ par des aires sous la courbe de ~f~. On obtient des valeurs approchées.
   a. On lance ~100~ dés équilibrés, de façon indépendante, et on note $S_{100}$ la somme obtenue. Calculer son espérance et son écart type.
   b. Majorer $P(|S_{100}-350|\geqslant30)$ avec l'inégalité de Bienaymé-Tchebychev.
   c. Donner une valeur approchée de cette probabilité avec le théorème central limite. La valeur exacte, calculée par un programme, est environ ~0.084~. Comparer.
   d. Pour un sondage, on interroge ~n~ personnes au hasard dans une très grande population. Chacune est favorable à un projet avec la probabilité ~p~, où ~0<p<1~, indépendamment des autres. Le nombre $S_n$ de personnes favorables est une somme de ~n~ variables indépendantes de même loi, et $F_n=\dfrac{S_n}{n}$ est la fréquence observée. Montrer que :

      $$Z_n=\dfrac{F_n-p}{\sqrt{\dfrac{p(1-p)}{n}}}$$

   e. Soit $\delta>0$ la précision voulue. On veut que $P(|F_n-p|\leqslant\delta)$ soit d'au moins ~0.95~ environ. Montrer que $p(1-p)\leqslant\dfrac{1}{4}$. En déduire, avec la question 5) b), qu'il suffit que $n\geqslant\left(\dfrac{0.98}{\delta}\right)^2$.
   f. Combien de personnes suffit-il d'interroger pour $\delta=0.03$ ? Comparer avec le nombre que donne l'inégalité de Bienaymé-Tchebychev pour un risque de ~5~ %.
