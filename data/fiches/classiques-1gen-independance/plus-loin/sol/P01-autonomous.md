L'idée : une joueuse que l'on devine perd son avantage. Pour chaque stratégie de la tireuse, on calcule la probabilité de but dans les deux cas, gardienne à gauche et gardienne à droite, et on garde la plus petite.

1. **Stratégies pures.** Si la tireuse tire toujours à gauche, la gardienne plonge à gauche : **la garantie est ~0.6~**. Si elle tire toujours à droite, la gardienne plonge à droite : **la garantie est ~0.7~**.

   **Pile ou face.** La pièce ne dépend pas de la gardienne : la probabilité d'un tir à gauche est ~0.5~, de quelque côté que la gardienne plonge. Voici l'arbre si elle plonge à gauche (G : « tir à gauche », D : « tir à droite ») :

   ```probtree
   G:0.5
     But:0.6
     Raté:0.4
   D:0.5
     But:0.9
     Raté:0.1
   ```

   On multiplie le long de chaque chemin qui mène à un but, puis on additionne : ~0.5*0.6+0.5*0.9=0.75~. Si la gardienne plonge à droite, les probabilités de but deviennent ~0.9~ et ~0.7~, et on obtient ~0.5*0.9+0.5*0.7=0.8~.

   La plus petite des deux est ~0.75~ : **la garantie est ~0.75~, mieux que celle des deux stratégies pures**. La gardienne sait que la tireuse joue à pile ou face, mais cela ne lui dit pas de quel côté partira le tir.

2.
   a. On fait le même calcul avec ~x~ et ~1-x~. Si la gardienne plonge à gauche :

      $$\begin{align*} f(x) &= 0.6x+0.9(1-x) \\ &= 0.6x+0.9-0.9x \\ &= 0.9-0.3x \end{align*}$$

      Si elle plonge à droite :

      $$\begin{align*} g(x) &= 0.9x+0.7(1-x) \\ &= 0.9x+0.7-0.7x \\ &= 0.7+0.2x \end{align*}$$

      **On obtient ~f(x)=0.9-0.3x~ et ~g(x)=0.7+0.2x~.**

   b. Pour chaque ~x~, la garantie est la plus petite des deux probabilités : sur le graphique, c'est la droite la plus basse. Les droites de ~f~ et ~g~ sont en pointillé, la garantie est en trait plein.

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

      La garantie suit d'abord ~g~, qui est croissante, puis ~f~, qui est décroissante. Elle est donc la plus grande au point ~E~, où les droites se coupent :

      $$\begin{align*} 0.9-0.3x &= 0.7+0.2x \\ 0.2 &= 0.5x \\ x &= 0.4 \end{align*}$$

      De plus, ~f(0.4)=0.9-0.12=0.78~ et ~g(0.4)=0.7+0.08=0.78~.

      **La stratégie prudente consiste à tirer à gauche avec la probabilité ~0.4~ et à droite avec la probabilité ~0.6~. Sa garantie est ~0.78~.** À long terme, la tireuse marque environ ~78~ penaltys sur ~100~, quel que soit le côté où plonge la gardienne.

   c. Les tirs alternent dans deux cas : gauche, droite, gauche, droite, ou bien droite, gauche, droite, gauche. Les choix sont indépendants : on multiplie les probabilités le long du chemin. Dans le premier cas :

      $$\begin{align*} 0.4\times0.6\times0.4\times0.6 &= 0.24\times0.24 \\ &= 0.0576 \end{align*}$$

      Dans le second cas, on multiplie les mêmes nombres dans un autre ordre. On additionne : ~0.0576+0.0576=0.1152~. **Les quatre tirs alternent avec la probabilité ~0.1152~, soit environ ~12~ % des cas.** Le vrai hasard donne donc souvent deux tirs de suite du même côté.

      Si une tireuse alterne toujours, la gardienne finit par le remarquer. Elle déduit alors chaque tir du précédent et plonge du bon côté. La probabilité de but tombe à ~0.6~ pour un tir à gauche et à ~0.7~ pour un tir à droite, au lieu de ~0.78~. **Alterner n'est pas jouer au hasard : les choix ne sont plus indépendants, chaque tir annonce le suivant.**

3.
   a. Le choix de la gardienne est indépendant de celui de la tireuse. Pour un tir à gauche, on lit la première ligne du tableau :

      $$\begin{align*} 0.6y+0.9(1-y) &= 0.6y+0.9-0.9y \\ &= 0.9-0.3y \end{align*}$$

      Pour un tir à droite, on lit la seconde ligne :

      $$\begin{align*} 0.9y+0.7(1-y) &= 0.9y+0.7-0.7y \\ &= 0.7+0.2y \end{align*}$$

      Ce sont les mêmes expressions qu'à la question 2) a), avec ~y~ à la place de ~x~, car le tableau contient deux fois ~0.9~. On reprend donc le graphique, avec ~y~ en abscisse, et on suit la droite la plus **haute**. Elle descend jusqu'au point ~E~, puis elle monte : son point le plus bas est ~E~.

      **La gardienne doit plonger à gauche avec la probabilité ~y=0.4~. La probabilité de but est alors ~0.78~.**

   b. Si la tireuse garde ~x=0.4~, la probabilité de but est ~0.78~ que la gardienne plonge à gauche ou à droite : la gardienne ne peut pas la faire baisser en changeant seule. Si la gardienne garde ~y=0.4~, la probabilité de but est ~0.78~ que la tireuse tire à gauche ou à droite : la tireuse ne peut pas la faire monter en changeant seule.

      **Aucune des deux n'a intérêt à changer seule : c'est un équilibre.** Les deux joueuses arrivent au même nombre, ~0.78~, l'une en cherchant la plus grande garantie, l'autre en limitant les buts.

4. Si la gardienne plonge à gauche, rien ne change : la probabilité de but est ~f(x)=0.9-0.3x~. Si elle plonge à droite, on note ~h(x)~ la nouvelle probabilité de but :

   $$\begin{align*} h(x) &= 0.9x+0.8(1-x) \\ &= 0.9x+0.8-0.8x \\ &= 0.8+0.1x \end{align*}$$

   La fonction ~h~ est croissante et ~f~ est décroissante : comme à la question 2) b), la garantie est la plus grande quand les deux probabilités sont égales.

   $$\begin{align*} 0.9-0.3x &= 0.8+0.1x \\ 0.1 &= 0.4x \\ x &= 0.25 \end{align*}$$

   De plus, ~f(0.25)=0.9-0.075=0.825~ et ~h(0.25)=0.8+0.025=0.825~.

   **La nouvelle stratégie prudente consiste à tirer à gauche avec la probabilité ~0.25~. Sa garantie est ~0.825~.** L'entraînement est utile : la garantie passe de ~0.78~ à ~0.825~.

   **La tireuse ne doit pas tirer toujours à droite.** La gardienne plongerait à droite et la garantie ne serait que ~0.8~. La tireuse tire donc plus souvent à droite qu'avant, mais elle garde un tir sur quatre à gauche, en moyenne. C'est ce qui empêche la gardienne de plonger toujours à droite.
