L'idée : une droite ne résume que les données qu'on lui donne. Si l'on oublie une partie des vols, on peut passer à côté du danger.

1.
   a. La somme des sept températures est ~123~ et celle des joints touchés est ~10~ :

      $$\dfrac{123}{7}\approx17.6$$

      $$\dfrac{10}{7}\approx1.4$$

      **Le point moyen a pour coordonnées $(17.6\,;1.4)$ environ.**
   b. La calculatrice donne $a\approx-0.0387$ et $b\approx2.109$. **La droite a pour équation ~y=-0.04x+2.1~.**
   c. On remplace ~x~ par ~-1~ :

      $$-0.04\times(-1)+2.1=2.14$$

      **La droite prévoit environ ~2~ joints touchés**, pas plus que pour le vol à ~24~ °C. D'après ces sept vols, le froid semble ne presque rien changer.

2.
   a. On lit les lignes du tableau où il y a des vols avec ~0~ joint touché. **Ces seize vols ont tous eu lieu à ~19~ °C ou plus**, entre ~19~ °C et ~27~ °C.
   b. Sous ~18~ °C, il y a ~4~ vols, et les ~4~ ont au moins un joint touché : **~100~ %**.

      À ~19~ °C ou plus, il y a ~19~ vols. Trois ont au moins un joint touché, deux à ~21~ °C et un à ~24~ °C :

      $$\dfrac{3}{19}\approx0.16$$

      **Cela fait environ ~16~ %.**
   c. **Les vols sans joint touché portent une information.** Par temps doux, presque tout va bien. Par temps froid, il n'y a aucun vol sans joint touché. Si l'on enlève les seize vols sans incident, cette différence ne se voit plus.

3.
   a. Groupe froid : les températures sont ~12~, ~14~, ~14~ et ~17~, et les joints touchés ~3~, ~1~, ~1~ et ~1~.

      $$\dfrac{12+14+14+17}{4}=\dfrac{57}{4}=14.25$$

      $$\dfrac{3+1+1+1}{4}=\dfrac{6}{4}=1.5$$

      Groupe doux : il y a en tout ~1+1+2=4~ joints touchés pour ~19~ vols.

      $$\dfrac{421}{19}\approx22.2$$

      $$\dfrac{4}{19}\approx0.2$$

      **Les points moyens sont $G_1(14.25\,;1.5)$ et $G_2(22.2\,;0.2)$.**
   b. On calcule le coefficient directeur :

      $$a=\dfrac{0.2-1.5}{22.2-14.25}=\dfrac{-1.3}{7.95}\approx-0.16$$

      La droite passe par $G_1$, donc ~b~ est égal à $1.5-a\times14.25$ :

      $$b\approx1.5+0.16\times14.25=3.78$$

      **La droite a pour équation ~y=-0.16x+3.8~.**
   c. On remplace ~x~ par ~-1~ :

      $$-0.16\times(-1)+3.8=3.96$$

      **La droite prévoit environ ~4~ joints touchés sur ~6~.** C'est presque le double de la première prévision, qui était ~2.14~.

      Sur la figure, $P$ et $Q$ sont les deux prévisions à ~-1~ °C. La droite en pointillé vient des sept vols de la question 1), l'autre de tous les vols.

      ```courbe
      x: -4 ; 32
      y: -1 ; 5
      grille: 4 ; 1
      axes: x = °C ; y = Joints touchés
      f(x) = -0.04*x+2.1   orange pointillé
      g(x) = -0.16*x+3.8   rouge
      u(n) = 3 pour n de 12 à 12   bleu
      v(n) = 1 pour n de 14 à 14   bleu
      w(n) = 1 pour n de 17 à 17   bleu
      p(n) = 1 pour n de 21 à 21   bleu
      q(n) = 2 pour n de 24 à 24   bleu
      r(n) = 0 pour n de 19 à 24   bleu
      s(n) = 0 pour n de 26 à 27   bleu
      points: P(-1 ; 2.14), Q(-1 ; 3.96)
      description: Nuage des 23 vols et deux droites. La droite des sept vols, en pointillé, est presque horizontale et donne 2.14 à -1 °C. La droite de Mayer des 23 vols descend nettement et donne 3.96 à -1 °C.
      ```

4.
   a. On remplace ~x~ par ~12~, puis par ~27~ :

      $$-0.16\times12+3.8=1.88$$

      $$-0.16\times27+3.8=-0.52$$

      À ~12~ °C, la droite donne environ ~2~ joints, alors que ~3~ ont été touchés. À ~27~ °C, elle donne un nombre négatif : c'est impossible. **La droite décrit mal les données.** Elle montre seulement une tendance.
   b. Le vol le plus froid a eu lieu à ~12~ °C. La température ~-1~ °C est en dehors des données : **c'est une extrapolation**. L'écart est de ~13~ degrés. Aucun vol ne dit ce qui se passe par un tel froid : il peut y avoir moins de joints touchés que prévu, ou plus.
   c. **Ne pas savoir n'est pas une raison de lancer.** Les données ne prouvent pas non plus que le froid est sans danger. Au contraire, elles inquiètent : tous les vols sous ~18~ °C ont eu au moins un joint touché, et la droite prévoit encore plus de joints touchés à ~-1~ °C.

      La commission d'enquête a conclu que, la veille du lancement, seuls les vols avec incident avaient été comparés.

      Source : rapport de la commission présidentielle sur l'accident de Challenger (commission Rogers), 1986.
