L'idée : la moyenne et l'écart type résument une série par deux nombres. Des séries très différentes peuvent avoir le même résumé, et seul le graphique montre leur forme.

1. **Série ~x~.** La somme est ~99~, donc la moyenne est ~99/11=9~. Dans l'ordre du tableau, les écarts à la moyenne sont ~1~, ~-1~, ~4~, ~0~, ~2~, ~5~, ~-3~, ~-5~, ~3~, ~-2~ et ~-4~. La somme de leurs carrés est :

   $$\begin{align*} 1+1+16+0+4+25 &= 47 \\ 9+25+9+4+16 &= 63 \\ 47+63 &= 110 \end{align*}$$

   La moyenne de ces carrés est ~110/11=10~, donc l'écart type est $\sqrt{10}$, soit environ ~3.16~. La médiane est la sixième des onze valeurs rangées, ~9~.

   **Série $x_4$.** Elle contient dix fois ~8~ et une fois ~19~. La somme est ~10*8+19=99~, donc la moyenne est ~99/11=9~. La somme des carrés des écarts est ~10*1+100=110~, donc l'écart type est encore $\sqrt{10}$. La médiane est ~8~.

   **Les deux séries ont la même moyenne et le même écart type, mais elles ne se ressemblent pas.** Les valeurs de ~x~ sont toutes différentes, de ~4~ à ~14~. Dans $x_4$, dix valeurs sur onze sont égales.

2.
   a. La calculatrice donne ces valeurs approchées au centième.

      | Série | $y_1$ | $y_2$ | $y_3$ | $y_4$ |
      | --- | --- | --- | --- | --- |
      | Moyenne | $7.50$ | $7.50$ | $7.50$ | $7.50$ |
      | Écart type | $1.94$ | $1.94$ | $1.94$ | $1.94$ |

      **Au centième, les quatre séries ont la même moyenne et le même écart type.**

   b. La droite passe par les points $(0\,;3)$ et $(20\,;13)$, car ~0.5*20+3=13~.

      **Série I :** les points sont répartis autour de la droite.

      ```figure
      fenetre: -1 ; 21 ; -1 ; 14.5
      taille: petite
      axes: oui
      grille: 2
      graduations: 4 ; 2
      description: Série I : onze points répartis autour de la droite d'équation y = 0.5x + 3.
      ---
      segment(point(0, 3, visible=faux), point(20, 13, visible=faux), couleur="rouge")
      point(10, 8.04, couleur="bleu")
      point(8, 6.95, couleur="bleu")
      point(13, 7.58, couleur="bleu")
      point(9, 8.81, couleur="bleu")
      point(11, 8.33, couleur="bleu")
      point(14, 9.96, couleur="bleu")
      point(6, 7.24, couleur="bleu")
      point(4, 4.26, couleur="bleu")
      point(12, 10.84, couleur="bleu")
      point(7, 4.82, couleur="bleu")
      point(5, 5.68, couleur="bleu")
      ```

      **Série II :** les points sont sur un arc régulier, comme un morceau de parabole.

      ```figure
      fenetre: -1 ; 21 ; -1 ; 14.5
      taille: petite
      axes: oui
      grille: 2
      graduations: 4 ; 2
      description: Série II : onze points sur un arc régulier, qui monte puis redescend un peu, et la droite d'équation y = 0.5x + 3.
      ---
      segment(point(0, 3, visible=faux), point(20, 13, visible=faux), couleur="rouge")
      point(10, 9.14, couleur="bleu")
      point(8, 8.14, couleur="bleu")
      point(13, 8.74, couleur="bleu")
      point(9, 8.77, couleur="bleu")
      point(11, 9.26, couleur="bleu")
      point(14, 8.10, couleur="bleu")
      point(6, 6.13, couleur="bleu")
      point(4, 3.10, couleur="bleu")
      point(12, 9.13, couleur="bleu")
      point(7, 7.26, couleur="bleu")
      point(5, 4.74, couleur="bleu")
      ```

      **Série III :** dix points sont presque alignés sur une autre droite, et un point est à l'écart, $(13\,;12.74)$.

      ```figure
      fenetre: -1 ; 21 ; -1 ; 14.5
      taille: petite
      axes: oui
      grille: 2
      graduations: 4 ; 2
      description: Série III : dix points presque alignés, un point plus haut, (13 ; 12.74), et la droite d'équation y = 0.5x + 3.
      ---
      segment(point(0, 3, visible=faux), point(20, 13, visible=faux), couleur="rouge")
      point(10, 7.46, couleur="bleu")
      point(8, 6.77, couleur="bleu")
      point(13, 12.74, couleur="bleu")
      point(9, 7.11, couleur="bleu")
      point(11, 7.81, couleur="bleu")
      point(14, 8.84, couleur="bleu")
      point(6, 6.08, couleur="bleu")
      point(4, 5.39, couleur="bleu")
      point(12, 8.15, couleur="bleu")
      point(7, 6.42, couleur="bleu")
      point(5, 5.73, couleur="bleu")
      ```

      **Série IV :** dix points ont la même abscisse ~8~, et un point est isolé, $(19\,;12.50)$.

      ```figure
      fenetre: -1 ; 21 ; -1 ; 14.5
      taille: petite
      axes: oui
      grille: 2
      graduations: 4 ; 2
      description: Série IV : dix points d'abscisse 8, un point isolé, (19 ; 12.50), et la droite d'équation y = 0.5x + 3.
      ---
      segment(point(0, 3, visible=faux), point(20, 13, visible=faux), couleur="rouge")
      point(8, 6.58, couleur="bleu")
      point(8, 5.76, couleur="bleu")
      point(8, 7.71, couleur="bleu")
      point(8, 8.84, couleur="bleu")
      point(8, 8.47, couleur="bleu")
      point(8, 7.04, couleur="bleu")
      point(8, 5.25, couleur="bleu")
      point(19, 12.50, couleur="bleu")
      point(8, 5.56, couleur="bleu")
      point(8, 7.91, couleur="bleu")
      point(8, 6.89, couleur="bleu")
      ```

      Les résumés sont presque identiques, mais les quatre dessins ne se ressemblent pas du tout.

3. **Série III.** La somme des abscisses restantes est ~99-13=86~, donc leur moyenne est ~8.6~. La somme des ordonnées de la série III est ~82.50~. On retire ~12.74~ :

   $$\dfrac{82.50-12.74}{10}=\dfrac{69.76}{10}=6.976$$

   La moyenne des ordonnées est environ ~6.98~. La calculatrice donne les écarts types : environ ~3.04~ pour les abscisses et environ ~1.05~ pour les ordonnées. **Avec le point retiré, l'écart type des ordonnées était ~1.94~ : ce seul point augmentait beaucoup la dispersion.** Les dix autres points sont presque alignés.

   **Série IV.** Les dix abscisses restantes sont toutes égales à ~8~. Leur moyenne est ~8~ et leur écart type est ~0~. La somme des ordonnées était ~82.51~ :

   $$\dfrac{82.51-12.50}{10}=\dfrac{70.01}{10}=7.001$$

   La moyenne des ordonnées est environ ~7.00~, et leur écart type environ ~1.17~. **Toute la dispersion des abscisses venait du point retiré.**

4.
   a. Série P : la somme est ~60~, donc la moyenne est ~60/6=10~. La médiane est ~(9+11)/2=10~. La somme des carrés des écarts est ~1+1+1+1+1+1=6~, donc l'écart type est $\sqrt{\dfrac{6}{6}}=1$.

      Série Q : la somme est ~60~, donc la moyenne est ~60/6=10~. La médiane est ~(10+10)/2=10~. La somme des carrés des écarts est ~1+1+0+0+0+4=6~, donc l'écart type est $\sqrt{\dfrac{6}{6}}=1$.

      **Les deux séries ont pour moyenne ~10~, pour médiane ~10~ et pour écart type ~1~.** Leurs étendues sont ~11-9=2~ et ~12-9=3~ : **elles n'ont pas la même étendue**.

   b. Par linéarité de la moyenne, la nouvelle moyenne est ~10a+b~. Quand on ajoute ~b~ partout, les écarts à la moyenne ne changent pas. Quand on multiplie par ~a~, chaque écart est multiplié par ~a~, et son carré par ~a^2~. Comme ~a>0~, l'écart type est multiplié par ~a~ : il vaut ~a*1=a~.

      On veut ~a=15~ et ~10a+b=100~, donc ~150+b=100~. **On obtient ~a=15~ et ~b=-50~.**

      On peut donner à une série, sans changer sa forme, la moyenne que l'on veut et l'écart type non nul que l'on veut. Il suffit que ses valeurs ne soient pas toutes égales au départ. **Avant de comparer des séries, il faut donc toujours regarder leur graphique.**
