L'idée : la moyenne et l'écart type résument une série par deux nombres. Des séries très différentes peuvent avoir le même résumé, et seul le graphique montre leur forme.

1.
   a. La somme des onze valeurs est ~99~, et ~99/11=9~. **La moyenne de la série ~x~ est ~9~.**
   b. Dans l'ordre du tableau, les écarts à la moyenne sont ~1~, ~-1~, ~4~, ~0~, ~2~, ~5~, ~-3~, ~-5~, ~3~, ~-2~ et ~-4~. La somme de leurs carrés est :

      $$\begin{align*} 1+1+16+0+4+25 &= 47 \\ 9+25+9+4+16 &= 63 \\ 47+63 &= 110 \end{align*}$$

      La moyenne de ces carrés est ~110/11=10~. **L'écart type est $\sqrt{10}$, soit environ ~3.16~.**

   c. La série $x_4$ contient dix fois ~8~ et une fois ~19~. Sa somme est ~10*8+19=99~, donc sa moyenne est ~99/11=9~. Dix écarts valent ~-1~ et un écart vaut ~10~. La somme de leurs carrés est ~10*1+100=110~. **La moyenne est ~9~ et l'écart type $\sqrt{10}$, comme pour la série ~x~.**
   d. Chaque série a ~11~ valeurs : la médiane est la sixième de la série rangée. **La médiane de ~x~ est ~9~, celle de $x_4$ est ~8~.** Les deux séries ne se ressemblent pas. Les valeurs de ~x~ sont toutes différentes, de ~4~ à ~14~. Dans $x_4$, dix valeurs sur onze sont égales.

2.
   a. **La ligne `m = ...` calcule la moyenne**, c'est-à-dire la somme divisée par l'effectif. Dans la boucle, on ajoute à `s` le carré de l'écart entre chaque valeur et la moyenne : à la fin, **`s` contient la somme des carrés des écarts**. La dernière ligne divise cette somme par l'effectif, puis prend la racine carrée : **elle calcule l'écart type**.
   b. C'est l'écart type de la série ~x~. **La fonction renvoie environ ~3.16~.**
   c. La calculatrice donne ces valeurs approchées au centième.

      | Série | $y_1$ | $y_2$ | $y_3$ | $y_4$ |
      | --- | --- | --- | --- | --- |
      | Moyenne | $7.50$ | $7.50$ | $7.50$ | $7.50$ |
      | Écart type | $1.94$ | $1.94$ | $1.94$ | $1.94$ |

      **Au centième, les quatre séries ont la même moyenne et le même écart type.**

   d. La médiane est la sixième valeur de chaque série rangée.

      | Série | $y_1$ | $y_2$ | $y_3$ | $y_4$ |
      | --- | --- | --- | --- | --- |
      | Médiane | $7.58$ | $8.14$ | $7.11$ | $7.04$ |

      Les médianes sont un peu différentes. **Mais aucun de ces nombres ne permet de deviner la forme des séries.**

3.
   a. Voir les quatre graphiques ci-dessous.
   b. La droite passe par les points $(0\,;3)$ et $(20\,;13)$, car ~0.5*20+3=13~.

      Série I :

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

      Série II :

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

      Série III :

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

      Série IV :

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

   c. **Série I :** les points sont répartis autour de la droite.

      **Série II :** les points sont sur un arc régulier, comme un morceau de parabole.

      **Série III :** dix points sont presque alignés sur une autre droite, et un point est à l'écart, $(13\,;12.74)$.

      **Série IV :** dix points ont la même abscisse ~8~, et un point est isolé, $(19\,;12.50)$.

      Les quatre résumés sont presque identiques, mais les quatre dessins ne se ressemblent pas du tout.

4.
   a. La somme des ordonnées de la série III est ~82.50~. On retire ~12.74~ :

      $$\dfrac{82.50-12.74}{10}=\dfrac{69.76}{10}=6.976$$

      **La moyenne est environ ~6.98~.** La calculatrice donne **un écart type d'environ ~1.05~, au lieu de ~1.94~**. Un seul point augmentait beaucoup la dispersion.

   b. On calcule :

      $$\begin{align*} 0.345\times4+4.01 &= 5.39 \\ 0.345\times9+4.01 &= 7.115 \\ 0.345\times14+4.01 &= 8.84 \end{align*}$$

      Les ordonnées de la série III sont ~5.39~, ~7.11~ et ~8.84~. **Ces trois points sont sur la droite, ou presque.** C'est aussi le cas des sept autres points restants.

   c. Les dix abscisses restantes sont toutes égales à ~8~ : tous les écarts à la moyenne sont nuls. **L'écart type des abscisses est ~0~.** La somme des ordonnées était ~82.51~ :

      $$\dfrac{82.51-12.50}{10}=\dfrac{70.01}{10}=7.001$$

      **La moyenne des ordonnées est environ ~7.00~.** L'écart type des abscisses, $\sqrt{10}$, venait donc d'un seul point.

5.
   a. Série P : la somme est ~60~, donc la moyenne est ~60/6=10~. La médiane est ~(9+11)/2=10~. Les six écarts valent ~-1~ ou ~1~, donc la somme de leurs carrés est ~6~. L'écart type est $\sqrt{\dfrac{6}{6}}=1$. L'étendue est ~11-9=2~.

      Série Q : la somme est ~60~, donc la moyenne est ~60/6=10~. La médiane est ~(10+10)/2=10~. La somme des carrés des écarts est ~1+1+0+0+0+4=6~. L'écart type est $\sqrt{\dfrac{6}{6}}=1$. L'étendue est ~12-9=3~.

      **Les deux séries ont pour moyenne ~10~, pour médiane ~10~ et pour écart type ~1~. Seules leurs étendues sont différentes : ~2~ et ~3~.**

   b. La série P devient ~9~ ; ~9~ ; ~9~ ; ~15~ ; ~15~ ; ~15~. La série Q devient ~9~ ; ~9~ ; ~12~ ; ~12~ ; ~12~ ; ~18~. Les deux sommes sont égales à ~72~, et ~72/6=12~. Les sommes des carrés des écarts sont :

      $$\begin{align*} 9+9+9+9+9+9 &= 54 \\ 9+9+0+0+0+36 &= 54 \end{align*}$$

      Or ~54/6=9~ et $\sqrt{9}=3$. **Les deux nouvelles séries ont pour moyenne ~12~ et pour écart type ~3~.**

   c. Par linéarité de la moyenne, la nouvelle moyenne est ~3*10-18=12~. Quand on enlève ~18~ partout, les écarts à la moyenne ne changent pas. Quand on multiplie par ~3~, chaque écart est multiplié par ~3~, et son carré par ~9~. La moyenne des carrés est donc multipliée par ~9~, et **l'écart type par ~3~**.
   d. La nouvelle moyenne est ~10a+b~. Comme ~a>0~, le nouvel écart type est ~a*1=a~. On veut ~a=15~ et ~10a+b=100~, donc ~150+b=100~. **On obtient ~a=15~ et ~b=-50~.**
   e. On peut donner à une série, sans changer sa forme, la moyenne que l'on veut et l'écart type non nul que l'on veut. Il suffit que ses valeurs ne soient pas toutes égales au départ. La moyenne et l'écart type ne disent donc rien de la forme. **Il faut toujours regarder le graphique.**
