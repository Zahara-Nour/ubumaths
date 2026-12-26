L'idée : une joueuse que l'on devine perd son avantage. En choisissant au hasard, avec les bonnes probabilités, la tireuse ne peut plus être devinée.

1.
   a. La gardienne plonge à droite, du côté du tir : la probabilité de but est ~0.7~, au lieu de ~0.9~ si elle plongeait à gauche. **La garantie est ~0.7~.**
   b. La gardienne plonge à gauche : la probabilité de but est ~0.6~, au lieu de ~0.9~. **La garantie est ~0.6~.**
   c. La tireuse tire de l'autre côté, à gauche. **La probabilité de but est alors ~0.9~.** Pour les deux joueuses, se laisser deviner coûte cher.

2.
   a. Le choix de la tireuse est indépendant de celui de la gardienne. Même quand la gardienne plonge à gauche, la probabilité d'un tir à gauche reste donc ~0.5~. Les probabilités de but se lisent dans la colonne « Gardienne à gauche » du tableau. Dans l'arbre, G veut dire « tir à gauche » et D « tir à droite ».

      ```probtree
      G:0.5
        But:0.6
        Raté:0.4
      D:0.5
        But:0.9
        Raté:0.1
      ```

      Deux chemins mènent à un but. On multiplie le long de chaque chemin, puis on additionne :

      $$\begin{align*} 0.5\times0.6+0.5\times0.9 &= 0.3+0.45 \\ &= 0.75 \end{align*}$$

      **Si la gardienne plonge à gauche, la probabilité de but est ~0.75~.**

   b. L'arbre est le même, avec les probabilités de but de la colonne « Gardienne à droite » : ~0.9~ pour un tir à gauche, ~0.7~ pour un tir à droite.

      $$\begin{align*} 0.5\times0.9+0.5\times0.7 &= 0.45+0.35 \\ &= 0.8 \end{align*}$$

      **Si la gardienne plonge à droite, la probabilité de but est ~0.8~.**

   c. La plus petite des deux probabilités est ~0.75~ : **la garantie est ~0.75~**. C'est mieux que ~0.7~ et que ~0.6~. La gardienne sait que la tireuse joue à pile ou face, mais cela ne lui dit pas de quel côté partira le tir.

      Si la gardienne varie ses plongeons, la probabilité de but reste comprise entre ~0.75~ et ~0.8~ : elle ne descend jamais sous la garantie.

3.
   a. On refait le calcul de la question 2), avec ~x~ et ~1-x~ à la place de ~0.5~ et ~0.5~. Si la gardienne plonge à gauche :

      $$\begin{align*} f(x) &= 0.6x+0.9(1-x) \\ &= 0.6x+0.9-0.9x \\ &= 0.9-0.3x \end{align*}$$

      Si elle plonge à droite :

      $$\begin{align*} g(x) &= 0.9x+0.7(1-x) \\ &= 0.9x+0.7-0.7x \\ &= 0.7+0.2x \end{align*}$$

      Vérification avec ~x=0.5~ : ~f(0.5)=0.9-0.15=0.75~ et ~g(0.5)=0.7+0.1=0.8~, comme à la question 2).

   b. Les fonctions ~f~ et ~g~ sont affines : deux points suffisent pour chaque droite. On a ~f(0)=0.9~ et ~f(1)=0.6~, puis ~g(0)=0.7~ et ~g(1)=0.9~. Les deux droites sont en pointillé, la garantie est en trait plein.

      ```courbe
      x: 0 ; 1
      y: 0.5 ; 1
      grille: 0.1 ; 0.1
      axes: x = probabilité de tirer à gauche ; y = probabilité de but
      f(x) = 0.9-0.3*x sur [0 ; 1]   bleu pointillé   nom=f
      g(x) = 0.7+0.2*x sur [0 ; 1]   orange pointillé   nom=g
      données: (0 ; 0.7) ; (0.4 ; 0.78) ; (1 ; 0.6)   noir
      points: E(0.4 ; 0.78)
      taille: moyenne
      description: La droite de f, en pointillé, descend de (0 ; 0.9) à (1 ; 0.6). La droite de g, en pointillé, monte de (0 ; 0.7) à (1 ; 0.9). Elles se coupent en E(0.4 ; 0.78). La garantie, en trait plein, suit g jusqu'à E, puis f : elle monte, puis elle descend.
      ```

   c. La ligne de la garantie suit d'abord ~g~, qui est croissante, puis ~f~, qui est décroissante. Son point le plus haut est donc le point ~E~, où les deux droites se coupent :

      $$\begin{align*} 0.9-0.3x &= 0.7+0.2x \\ 0.2 &= 0.5x \\ x &= 0.4 \end{align*}$$

      La garantie est ~f(0.4)=0.9-0.12=0.78~. On vérifie : ~g(0.4)=0.7+0.08=0.78~.

      **La stratégie prudente consiste à tirer à gauche avec la probabilité ~0.4~ et à droite avec la probabilité ~0.6~. Sa garantie est ~0.78~.** À long terme, la tireuse marque environ ~78~ penaltys sur ~100~, quel que soit le côté où plonge la gardienne. Avec une stratégie pure, une gardienne bien informée l'aurait limitée à ~70~ sur ~100~, au mieux.

4.
   a. Le choix de la gardienne est indépendant de celui de la tireuse. Pour un tir à gauche, on lit la première ligne du tableau :

      $$\begin{align*} 0.6y+0.9(1-y) &= 0.6y+0.9-0.9y \\ &= 0.9-0.3y \end{align*}$$

      Pour un tir à droite, on lit la seconde ligne :

      $$\begin{align*} 0.9y+0.7(1-y) &= 0.9y+0.7-0.7y \\ &= 0.7+0.2y \end{align*}$$

      **Ce sont les mêmes expressions qu'à la question 3) a), avec ~y~ à la place de ~x~.** Cela vient du tableau : il contient deux fois ~0.9~, pour les deux cas où les côtés sont différents. Avec d'autres nombres, les expressions pourraient être différentes.

   b. On peut reprendre le graphique de la question 3) b), avec ~y~ en abscisse. Cette fois, on suit la droite la plus **haute**. Elle descend jusqu'au point ~E~, puis elle monte : son point le plus bas est ~E~.

      **La gardienne doit plonger à gauche avec la probabilité ~y=0.4~. La probabilité de but est alors ~0.78~.** C'est mieux pour elle que de plonger toujours à droite : à la question 1) c), la tireuse marquait avec la probabilité ~0.9~.

   c. Si la tireuse garde ~x=0.4~, la probabilité de but est ~0.78~ que la gardienne plonge à gauche ou à droite, car ~f(0.4)=g(0.4)~. La gardienne ne peut donc pas la faire baisser en changeant seule.

      Si la gardienne garde ~y=0.4~, la probabilité de but est ~0.78~ que la tireuse tire à gauche ou à droite. La tireuse ne peut donc pas la faire monter en changeant seule.

      **Aucune des deux n'a intérêt à changer seule : c'est un équilibre.** Les deux joueuses arrivent au même nombre, ~0.78~, l'une en cherchant la plus grande garantie, l'autre en limitant les buts.

5.
   a. La tireuse tire à gauche avec la probabilité ~0.4~, à droite avec la probabilité ~0.6~. Les quatre choix sont indépendants : on multiplie les probabilités le long du chemin. Pour gauche, droite, gauche, droite :

      $$\begin{align*} 0.4\times0.6\times0.4\times0.6 &= 0.24\times0.24 \\ &= 0.0576 \end{align*}$$

      Pour droite, gauche, droite, gauche, on multiplie les mêmes nombres dans un autre ordre : on trouve aussi ~0.0576~. On additionne : ~0.0576+0.0576=0.1152~.

      **Les quatre tirs alternent avec la probabilité ~0.1152~, soit environ ~12~ % des cas.** Le vrai hasard donne donc souvent deux tirs de suite du même côté.

   b. La gardienne connaît le tir précédent : elle sait donc où ira le suivant et plonge du bon côté. **La probabilité de but est ~0.6~ pour un tir à gauche et ~0.7~ pour un tir à droite.** Les deux sont plus petites que ~0.78~. La tireuse qui alterne tire pourtant une fois sur deux à gauche, comme à pile ou face. Ce qui lui manque, c'est l'indépendance : chaque tir annonce le suivant.
   c. Elle doit tirer à gauche avec la probabilité ~0.4~. Il faut ~4~ chiffres sur ~10~, car $\dfrac{4}{10}=0.4$. **Par exemple, elle tire à gauche si le chiffre est ~0~, ~1~, ~2~ ou ~3~, et à droite sinon.** Elle recommence avant chaque penalty. Comme elle ne décide rien elle-même, ses tirs ne suivent aucune habitude que la gardienne pourrait deviner.
