L'idée : une droite ne résume que les données qu'on lui donne. On compare donc ce que disent les sept vols avec incident et ce que disent tous les vols.

1.
   a. Les sept points sont $(12\,;3)$, $(14\,;1)$ deux fois, $(17\,;1)$, $(21\,;1)$ deux fois et $(24\,;2)$. La calculatrice donne $a\approx-0.0387$ et $b\approx2.109$. **La droite a pour équation ~y=-0.04x+2.1~.**
   b. On remplace ~x~ par ~-1~ :

      $$-0.04\times(-1)+2.1=2.14$$

      **La droite prévoit environ ~2~ joints touchés**, pas plus que pour le vol à ~24~ °C. Elle semble dire que le froid ne change presque rien.

2. Sous ~18~ °C, il y a ~4~ vols, et les ~4~ ont au moins un joint touché : **~100~ %**.

   À ~19~ °C ou plus, il y a ~19~ vols. Trois ont au moins un joint touché, deux à ~21~ °C et un à ~24~ °C :

   $$\dfrac{3}{19}\approx0.16$$

   **Cela fait environ ~16~ %.**

   **L'erreur était d'oublier les seize vols sans joint touché.** Ils ont tous eu lieu à ~19~ °C ou plus. Ils montrent que presque tout va bien par temps doux, alors qu'il n'y a aucun vol sans joint touché par temps froid.

3.
   a. Groupe froid : ~4~ vols, à ~12~, ~14~, ~14~ et ~17~ °C, avec ~3~, ~1~, ~1~ et ~1~ joints touchés.

      $$\dfrac{12+14+14+17}{4}=\dfrac{57}{4}=14.25$$

      $$\dfrac{3+1+1+1}{4}=\dfrac{6}{4}=1.5$$

      Groupe doux : ~19~ vols. On additionne leurs températures, en comptant chaque vol :

      $$\begin{align*} 4\times19+20+5\times21 &= 201 \\ 22+23+4\times24 &= 141 \\ 2\times26+27 &= 79 \\ 201+141+79 &= 421 \end{align*}$$

      Il y a en tout ~1+1+2=4~ joints touchés. Donc :

      $$\dfrac{421}{19}\approx22.2$$

      $$\dfrac{4}{19}\approx0.2$$

      Les points moyens sont $G_1(14.25\,;1.5)$ et $G_2(22.2\,;0.2)$, avec des valeurs arrondies au dixième pour $G_2$. On calcule le coefficient directeur :

      $$a=\dfrac{0.2-1.5}{22.2-14.25}=\dfrac{-1.3}{7.95}\approx-0.16$$

      La droite passe par $G_1$, donc ~b~ est égal à $1.5-a\times14.25$ :

      $$b\approx1.5+0.16\times14.25=3.78$$

      **La droite a pour équation ~y=-0.16x+3.8~.**
   b. On remplace ~x~ par ~-1~ :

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
   a. **Première raison : la droite décrit mal les données.** On le voit à ~12~ °C et à ~27~ °C :

      $$-0.16\times12+3.8=1.88$$

      $$-0.16\times27+3.8=-0.52$$

      À ~12~ °C, elle donne environ ~2~ joints, alors que ~3~ ont été touchés. À ~27~ °C, elle donne un nombre négatif : c'est impossible.

      **Seconde raison : c'est une extrapolation.** Le vol le plus froid a eu lieu à ~12~ °C, soit ~13~ degrés de plus que ~-1~ °C. Aucun vol ne dit ce qui se passe par un tel froid.
   b. **Non : ne pas savoir n'est pas une raison de lancer.** Les données ne prouvent pas non plus que le froid est sans danger. Au contraire, elles inquiètent : tous les vols sous ~18~ °C ont eu au moins un joint touché, et la droite prévoit encore plus de joints touchés à ~-1~ °C. La demande des ingénieurs, ne pas lancer sous ~12~ °C, était raisonnable.

      La commission d'enquête a conclu que, la veille du lancement, seuls les vols avec incident avaient été comparés.

      Source : rapport de la commission présidentielle sur l'accident de Challenger (commission Rogers), 1986.
