On remplace la vue par un codage : pour chaque morceau, on choisit quelles coordonnées sont libres, puis on fixe les autres à ~0~ ou à ~1~.

1.
   a. Les sommets du carré sont $(0\,;0)$, $(1\,;0)$, $(0\,;1)$ et $(1\,;1)$. Ses quatre arêtes sont :

      - première coordonnée libre, seconde égale à ~0~ ou à ~1~ : deux arêtes ;
      - seconde coordonnée libre, première égale à ~0~ ou à ~1~ : deux arêtes.

   b. On compte de même pour le cube, qui a trois coordonnées.

      - Sommets : chaque coordonnée vaut ~0~ ou ~1~, donc il y en a $2^3=8$.
      - Arêtes : ~3~ choix pour la coordonnée libre, puis $2^2$ choix pour les deux autres, donc $3\times2^2=12$.
      - Faces : ~3~ choix pour les deux coordonnées libres (cela revient à choisir celle qui est fixée), puis ~2~ choix pour la dernière, donc $3\times2=6$.

      On retrouve bien **~8~ sommets, ~12~ arêtes et ~6~ faces**.

2.
   a. Chacune des quatre coordonnées d'un sommet vaut ~0~ ou ~1~ : il y a $2^4=16$ sommets.

      Pour une arête, il y a ~4~ choix pour la coordonnée libre, puis $2^3$ choix pour les trois autres, donc $4\times2^3=32$. L'hypercube a **~16~ sommets et ~32~ arêtes**.

   b. À partir d'un sommet, on obtient une arête en libérant l'une de ses quatre coordonnées : **~4~ arêtes** partent de chaque sommet. Avec ~16~ sommets, cela fait $16\times4=64$ départs. Chaque arête a deux extrémités, donc elle est comptée deux fois : il y a $\dfrac{64}{2}=32$ arêtes. C'est bien le même nombre.

3.
   a. Pour une face carrée, on choisit ~2~ coordonnées libres parmi ~4~, puis les valeurs des deux autres :

      $$\dbinom{4}{2}\times2^2=6\times4=24$$

      Pour un cube, on choisit ~3~ coordonnées libres parmi ~4~, puis la valeur de la dernière :

      $$\dbinom{4}{3}\times2=4\times2=8$$

      L'hypercube a **~24~ faces carrées** et contient **~8~ cubes**.

   b. Pour l'hypercube, on trouve ~16-32+24-8=0~. Pour le cube, on trouve ~8-12+6=2~.

4.
   a. Il y a $\dbinom{n}{k}$ façons de choisir les $k$ coordonnées libres parmi les $n$. Les $n-k$ autres valent chacune ~0~ ou ~1~, ce qui donne $2^{n-k}$ choix. D'après le principe multiplicatif, il y a **$\dbinom{n}{k}\times2^{n-k}$ morceaux de dimension $k$**.

   b. Un morceau est décrit par la liste des états de ses $n$ coordonnées, avec ~3~ états possibles pour chacune : c'est un $n$-uplet d'un ensemble à trois éléments. Il y a donc **$3^n$ morceaux en tout**.

      Pour $n=4$, on ajoute les sommets, les arêtes, les faces carrées, les cubes et l'hypercube lui-même : ~16+32+24+8+1=81~, et $3^4=81$.

5.
   a. On calcule la distance avec les différences de coordonnées : $k$ d'entre elles valent ~1~ et les autres valent ~0~. La somme des carrés est $k$ : la distance est **$\sqrt{k}$**.

      Pour obtenir un tel sommet, on choisit les $k$ coordonnées égales à ~1~ parmi les ~4~ : il y en a $\dbinom{4}{k}$.

      | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | distance | $0$ | $1$ | $\sqrt{2}$ | $\sqrt{3}$ | $2$ |
      | sommets | $1$ | $4$ | $6$ | $4$ | $1$ |

      On retrouve bien ~1+4+6+4+1=16~ sommets.

   b. En dimension $n$, toutes les différences valent ~1~ : la grande diagonale mesure $\sqrt{n}$. C'est $\sqrt{2}$ pour le carré, $\sqrt{3}$ pour le cube et $\sqrt{4}=2$ pour l'hypercube, exactement **le double de l'arête**.

      Elle est entière si et seulement si $n$ est **le carré d'un entier** : ~1~, ~4~, ~9~, ~16~…

6.
   a. Pour $(1\,;0\,;0\,;0)$, on obtient $\overrightarrow{OS}=\overrightarrow{OA}$ : le point $A$ représente $(1\,;0\,;0\,;0)$. De même, $B$ représente $(0\,;1\,;0\,;0)$, $C$ représente $(0\,;0\,;1\,;0)$ et $D$ représente $(0\,;0\,;0\,;1)$.

      Le point $M$ est donné par $\overrightarrow{OM}=\overrightarrow{OA}+\overrightarrow{OC}$ : on va de $O$ à $A$, puis on suit une arête parallèle à $(OC)$, de même couleur.

      Le point $N$ est donné par $\overrightarrow{ON}=\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OD}$ : on suit une arête de chacune des trois couleurs de $[OA]$, $[OB]$ et $[OD]$.

      ```figure
      fenetre: -5 ; 5 ; -0.9 ; 8.7
      taille: grande
      description: Dessin de l'hypercube : 16 sommets et 32 arêtes de quatre couleurs, une par direction. Quatre arêtes plus épaisses partent de O, en bas, et arrivent en A, B, C et D. Les points M et N sont marqués.
      ---
      O = point(0, 0, etiquette="bas")
      A = point(2.9, 1.2, etiquette="bas-droite")
      B = point(1.2, 2.9, etiquette="bas-droite")
      C = point(-1.2, 2.9, etiquette="bas-gauche")
      D = point(-2.9, 1.2, etiquette="bas-gauche")
      M = point(1.7, 4.1, etiquette="droite", couleur="rouge")
      N = point(1.2, 5.3, etiquette="haut-droite", couleur="rouge")
      S0011 = point(-4.1, 4.1, etiquette="aucune")
      S0101 = point(-1.7, 4.1, etiquette="aucune")
      S0110 = point(0, 5.8, etiquette="aucune")
      S0111 = point(-2.9, 7, etiquette="aucune")
      S1001 = point(0, 2.4, etiquette="aucune")
      S1011 = point(-1.2, 5.3, etiquette="aucune")
      S1100 = point(4.1, 4.1, etiquette="aucune")
      S1110 = point(2.9, 7, etiquette="aucune")
      S1111 = point(0, 8.2, etiquette="aucune")
      segment(O, A, couleur="bleu", epaisseur=4)
      segment(D, S1001, couleur="bleu")
      segment(C, M, couleur="bleu")
      segment(S0011, S1011, couleur="bleu")
      segment(B, S1100, couleur="bleu")
      segment(S0101, N, couleur="bleu")
      segment(S0110, S1110, couleur="bleu")
      segment(S0111, S1111, couleur="bleu")
      segment(O, B, couleur="orange", epaisseur=4)
      segment(D, S0101, couleur="orange")
      segment(C, S0110, couleur="orange")
      segment(S0011, S0111, couleur="orange")
      segment(A, S1100, couleur="orange")
      segment(S1001, N, couleur="orange")
      segment(M, S1110, couleur="orange")
      segment(S1011, S1111, couleur="orange")
      segment(O, C, couleur="vert", epaisseur=4)
      segment(D, S0011, couleur="vert")
      segment(B, S0110, couleur="vert")
      segment(S0101, S0111, couleur="vert")
      segment(A, M, couleur="vert")
      segment(S1001, S1011, couleur="vert")
      segment(S1100, S1110, couleur="vert")
      segment(N, S1111, couleur="vert")
      segment(O, D, couleur="noir", epaisseur=4)
      segment(C, S0011, couleur="noir")
      segment(B, S0101, couleur="noir")
      segment(S0110, S0111, couleur="noir")
      segment(A, S1001, couleur="noir")
      segment(M, S1011, couleur="noir")
      segment(S1100, N, couleur="noir")
      segment(S1110, S1111, couleur="noir")
      ```

   b. Les deux extrémités d'une arête ont trois coordonnées égales ; la quatrième passe de ~0~ à ~1~. Si c'est la première, soit $S$ et $S'$ les points qui représentent $(0\,;y\,;z\,;t)$ et $(1\,;y\,;z\,;t)$. En soustrayant, il ne reste que :

      $$\overrightarrow{SS'}=\overrightarrow{OS'}-\overrightarrow{OS}=\overrightarrow{OA}$$

      Ce vecteur ne dépend ni de $y$, ni de $z$, ni de $t$ : toutes les arêtes dont la première coordonnée est libre sont représentées par le même vecteur $\overrightarrow{OA}$. De même, les autres sont représentées par $\overrightarrow{OB}$, $\overrightarrow{OC}$ ou $\overrightarrow{OD}$, selon la coordonnée libre. **Deux arêtes de même couleur sont donc parallèles et de même longueur.**

      Une fois la coordonnée libre choisie, il reste $2^3=8$ choix pour les autres : il y a **~8~ arêtes de chaque couleur**, et $4\times8=32$.
