L'idée : on peut compter les dalles de plusieurs façons. Le calcul littéral montre que les bonnes formules donnent toutes le même résultat.

1.
   a. En comptant sur la figure, on trouve **~8~ dalles pour ~n=1~, ~12~ dalles pour ~n=2~ et ~16~ dalles pour ~n=3~**.
   b. Le bassin et sa bordure forment un carré de ~6~ m de côté. En comptant les dalles du tour, **on trouve ~20~ dalles**.

2.
   a. Le premier élève compte deux côtés de ~n+2~ dalles et deux côtés de ~n~ dalles : ~2(n+2)+2n~, **c'est Bruna**. Le deuxième calcule l'aire du grand carré, de côté ~n+2~, moins celle du bassin : ~(n+2)^2-n^2~, **c'est Chloé**. Le troisième compte quatre bandes de ~n+1~ dalles : ~4(n+1)~, **c'est Ali**.

      Voici les découpages d'Ali (à gauche) et de Bruna (à droite) pour ~n=3~.

      ```figure
      fenetre: -0.2 ; 12.2 ; -1.2 ; 5.2
      taille: moyenne
      description: La bordure du bassin de 3 mètres de côté, découpée de deux façons. À gauche, quatre bandes de 4 dalles qui se suivent autour du bassin. À droite, deux côtés entiers de 5 dalles, en haut et en bas, et deux côtés de 3 dalles sans les coins.
      ---
      polygone(point(1, 1, visible=faux), point(4, 1, visible=faux), point(4, 4, visible=faux), point(1, 4, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
      polygone(point(0, 0, visible=faux), point(4, 0, visible=faux), point(4, 1, visible=faux), point(0, 1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=2)
      polygone(point(4, 0, visible=faux), point(5, 0, visible=faux), point(5, 4, visible=faux), point(4, 4, visible=faux), couleur="noir", remplissage="violet", opacite_fond=0.6, epaisseur=2)
      polygone(point(1, 4, visible=faux), point(5, 4, visible=faux), point(5, 5, visible=faux), point(1, 5, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=2)
      polygone(point(0, 1, visible=faux), point(1, 1, visible=faux), point(1, 5, visible=faux), point(0, 5, visible=faux), couleur="noir", remplissage="violet", opacite_fond=0.6, epaisseur=2)
      segment(point(1, 0, visible=faux), point(1, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(1, 4, visible=faux), point(1, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(0, 1, visible=faux), point(1, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(4, 1, visible=faux), point(5, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(2, 0, visible=faux), point(2, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(2, 4, visible=faux), point(2, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(0, 2, visible=faux), point(1, 2, visible=faux), couleur="noir", epaisseur=1)
      segment(point(4, 2, visible=faux), point(5, 2, visible=faux), couleur="noir", epaisseur=1)
      segment(point(3, 0, visible=faux), point(3, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(3, 4, visible=faux), point(3, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(0, 3, visible=faux), point(1, 3, visible=faux), couleur="noir", epaisseur=1)
      segment(point(4, 3, visible=faux), point(5, 3, visible=faux), couleur="noir", epaisseur=1)
      segment(point(4, 0, visible=faux), point(4, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(4, 4, visible=faux), point(4, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(0, 4, visible=faux), point(1, 4, visible=faux), couleur="noir", epaisseur=1)
      segment(point(4, 4, visible=faux), point(5, 4, visible=faux), couleur="noir", epaisseur=1)
      polygone(point(8, 1, visible=faux), point(11, 1, visible=faux), point(11, 4, visible=faux), point(8, 4, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
      polygone(point(7, 0, visible=faux), point(12, 0, visible=faux), point(12, 1, visible=faux), point(7, 1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=2)
      polygone(point(7, 4, visible=faux), point(12, 4, visible=faux), point(12, 5, visible=faux), point(7, 5, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6, epaisseur=2)
      polygone(point(7, 1, visible=faux), point(8, 1, visible=faux), point(8, 4, visible=faux), point(7, 4, visible=faux), couleur="noir", remplissage="violet", opacite_fond=0.6, epaisseur=2)
      polygone(point(11, 1, visible=faux), point(12, 1, visible=faux), point(12, 4, visible=faux), point(11, 4, visible=faux), couleur="noir", remplissage="violet", opacite_fond=0.6, epaisseur=2)
      segment(point(8, 0, visible=faux), point(8, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(8, 4, visible=faux), point(8, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(7, 1, visible=faux), point(8, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(11, 1, visible=faux), point(12, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(9, 0, visible=faux), point(9, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(9, 4, visible=faux), point(9, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(7, 2, visible=faux), point(8, 2, visible=faux), couleur="noir", epaisseur=1)
      segment(point(11, 2, visible=faux), point(12, 2, visible=faux), couleur="noir", epaisseur=1)
      segment(point(10, 0, visible=faux), point(10, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(10, 4, visible=faux), point(10, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(7, 3, visible=faux), point(8, 3, visible=faux), couleur="noir", epaisseur=1)
      segment(point(11, 3, visible=faux), point(12, 3, visible=faux), couleur="noir", epaisseur=1)
      segment(point(11, 0, visible=faux), point(11, 1, visible=faux), couleur="noir", epaisseur=1)
      segment(point(11, 4, visible=faux), point(11, 5, visible=faux), couleur="noir", epaisseur=1)
      segment(point(7, 4, visible=faux), point(8, 4, visible=faux), couleur="noir", epaisseur=1)
      segment(point(11, 4, visible=faux), point(12, 4, visible=faux), couleur="noir", epaisseur=1)
      texte(2.5, -0.7, "Ali")
      texte(9.5, -0.7, "Bruna")
      ```

   b. On développe et on réduit. Pour Ali : ~4(n+1)=4n+4~. Pour Bruna :

      $$\begin{align*} 2(n+2)+2n &= 2n+4+2n \\ &= 4n+4 \end{align*}$$

      Pour Chloé, on utilise l'identité remarquable qui donne le carré d'une somme :

      $$\begin{align*} (n+2)^2-n^2 &= n^2+4n+4-n^2 \\ &= 4n+4 \end{align*}$$

      **Les trois formules sont égales à ~4n+4~.**

   c. Chaque coin appartient à deux côtés. **Driss compte donc deux fois chacun des ~4~ coins.** Il faut enlever ~4~ dalles à son résultat :

      $$\begin{align*} 4(n+2)-4 &= 4n+8-4 \\ &= 4n+4 \end{align*}$$

      On retrouve la même formule que les autres.

3.
   a. Pour tout entier ~n>=1~ :

      $$\begin{align*} u(n+1)-u(n) &= 4(n+1)+4-(4n+4) \\ &= 4n+8-4n-4 \\ &= 4 \end{align*}$$

      La différence est constante. **La suite ~u~ est arithmétique, de raison ~4~.**

      Sur la figure, quand le côté du bassin augmente de ~1~ m, chacun des quatre côtés de la bordure s'allonge d'une dalle. Les coins, eux, sont toujours ~4~. Cela fait bien ~4~ dalles de plus.

   b. ~u(25)=4*25+4=104~. **Il faut ~104~ dalles.**
   c. On calcule les six premiers termes.

      | $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | $u(n)$ | $8$ | $12$ | $16$ | $20$ | $24$ | $28$ |

      ```courbe
      x: 0 ; 7
      y: 0 ; 30
      grille: 1 ; 4
      u(n) = 4*n+4 pour n de 1 à 6   bleu
      taille: moyenne
      description: Six points alignés, de coordonnées (1 ; 8), (2 ; 12), (3 ; 16), (4 ; 20), (5 ; 24) et (6 ; 28).
      ```

      **Les points sont alignés.** C'est toujours le cas pour une suite arithmétique : à chaque pas vers la droite, on monte de la même hauteur, ici ~4~.

4.
   a. On cherche les entiers ~n~ tels que le nombre de dalles ne dépasse pas ~150~ :

      $$\begin{align*} 4n+4 &\leqslant 150 \\ 4n &\leqslant 146 \\ n &\leqslant 36.5 \end{align*}$$

      Le plus grand entier qui convient est ~36~. **Le plus grand bassin a ~36~ m de côté.**

   b. Ce bassin demande ~u(36)=4*36+4=148~ dalles, et ~150-148=2~. **Il reste ~2~ dalles.** Le bassin suivant en demanderait ~4~ de plus, soit ~152~ : on n'en a pas assez.
   c. On résout l'équation :

      $$\begin{align*} 4n+4 &= 202 \\ 4n &= 198 \\ n &= 49.5 \end{align*}$$

      Ce nombre n'est pas un entier. **On ne peut pas utiliser exactement ~202~ dalles.**

5.
   a. Voici les aires, en mètres carrés.

      | $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
      | --- | --- | --- | --- | --- | --- |
      | $n^2$ | $1$ | $4$ | $9$ | $16$ | $25$ |

      Les différences sont ~4-1=3~, ~9-4=5~, ~16-9=7~ et ~25-16=9~. Elles ne sont pas égales. **La suite des aires n'est pas arithmétique.**

   b. Pour ~n=4~, l'aire est ~16~ m² et il y a ~20~ dalles : ~16<20~. Pour ~n=5~, l'aire est ~25~ m² et il y a ~24~ dalles : ~25>24~. **Pour ~n=5~, le nombre qui mesure l'aire dépasse pour la première fois le nombre de dalles.**

      Ensuite, quand le côté passe de ~n~ à ~n+1~, l'aire augmente de :

      $$\begin{align*} (n+1)^2-n^2 &= n^2+2n+1-n^2 \\ &= 2n+1 \end{align*}$$

      Pour ~n>=5~, cette augmentation vaut au moins ~2*5+1=11~, alors que le nombre de dalles augmente seulement de ~4~. L'écart grandit donc à chaque étape. **À partir de ~n=5~, l'aire reste toujours supérieure au nombre de dalles.**
