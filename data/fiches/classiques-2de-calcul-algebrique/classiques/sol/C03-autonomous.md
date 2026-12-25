L'idée est de calculer une même aire de deux façons. Une des deux fait intervenir ~c~, l'autre non : en les comparant, on trouve ~c^2~.

1.
   a. Les triangles $ABE$ et $DEC$ ont un angle droit entre un côté de longueur ~a~ et un côté de longueur ~b~, comme $T$. Ce sont donc deux copies de $T$, et leurs hypoténuses mesurent ~c~ : $EB=EC=c$.

      La somme des angles d'un triangle est $180°$, donc la somme des deux angles aigus de $T$ est $180°-90°=90°$. L'angle $AEB$ est en face du côté de longueur ~a~, l'angle $DEC$ en face du côté de longueur ~b~ : ce sont les deux angles aigus de $T$, et leur somme est $90°$. Comme $A$, $E$ et $D$ sont alignés, l'angle $BEC$ mesure $180°-90°=90°$. L'angle $BEC$ est droit.

      ```figure
      fenetre: -0.8 ; 5.6 ; -0.8 ; 3.6
      taille: moyenne
      description: Un trapèze ABCD, avec des angles droits en A et en D. Le point E est sur le côté AD. Les triangles ABE et DEC sont en bleu, le triangle BEC en orange. Longueurs marquées : AB = a, AE = b, ED = a, DC = b. L'angle BEC est droit, BE = EC = c, et la diagonale BD est en pointillé.
      ---
      polygone(point(0, 0, visible=faux), point(1.8, 0, visible=faux), point(0, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(1.8, 0, visible=faux), point(4.8, 0, visible=faux), point(4.8, 1.8, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
      polygone(point(1.8, 0, visible=faux), point(4.8, 1.8, visible=faux), point(0, 3, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.2, epaisseur=2)
      angle(point(1.8, 0, visible=faux), point(0, 0, visible=faux), point(0, 3, visible=faux), marque="carre", couleur="noir")
      angle(point(1.8, 0, visible=faux), point(4.8, 0, visible=faux), point(4.8, 1.8, visible=faux), marque="carre", couleur="noir")
      A = point(0, 0, etiquette="bas-gauche")
      E = point(1.8, 0, etiquette="bas")
      D = point(4.8, 0, etiquette="bas-droite")
      B = point(0, 3, etiquette="haut-gauche")
      C = point(4.8, 1.8, etiquette="haut-droite")
      texte(-0.3, 1.5, "a")
      texte(0.9, -0.32, "b")
      texte(3.3, -0.32, "a")
      texte(5.1, 0.9, "b")
      segment(point(0, 3, visible=faux), point(4.8, 0, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
      angle(point(4.8, 1.8, visible=faux), point(1.8, 0, visible=faux), point(0, 3, visible=faux), marque="carre", couleur="noir")
      texte(0.68, 1.34, "c")
      texte(4.21, 1.08, "c")
      ```

   b. **Avec la diagonale.** Le triangle $ABD$ a pour base ~AB=a~, le triangle $BCD$ a pour base ~DC=b~. Leur hauteur est ~AD=a+b~, la distance entre les droites parallèles $(AB)$ et $(DC)$. L'aire du trapèze est :

      $$\begin{align*} \dfrac{a(a+b)}{2}+\dfrac{b(a+b)}{2} &= \dfrac{(a+b)(a+b)}{2} \\ &= \dfrac{(a+b)^2}{2} \end{align*}$$

      **Avec les trois triangles.** $ABE$ et $DEC$ ont pour aire $\dfrac{ab}{2}$ chacun. $BEC$ est rectangle en $E$, donc son aire est $\dfrac{c^2}{2}$. L'aire du trapèze est :

      $$\dfrac{ab}{2}+\dfrac{ab}{2}+\dfrac{c^2}{2}=ab+\dfrac{c^2}{2}$$

      Ces deux aires sont égales. On les multiplie par ~2~, puis on développe :

      $$\begin{align*} (a+b)^2 &= 2ab+c^2 \\ a^2+2ab+b^2 &= 2ab+c^2 \\ a^2+b^2 &= c^2 \end{align*}$$

      **Le théorème de Pythagore est démontré.**

2. Voici les deux démonstrations.

   **Première figure.** Les quatre côtés du quadrilatère central sont des hypoténuses, de longueur ~c~. De part et d'autre de chacun de ses sommets se trouvent les deux angles aigus de $T$, dont la somme est $90°$. Il reste $180°-90°=90°$. Le quadrilatère central est donc un carré de côté ~c~. Le grand carré a pour côté ~a+b~, donc :

   $$\begin{align*} (a+b)^2 &= 4\times\dfrac{ab}{2}+c^2 \\ a^2+2ab+b^2 &= 2ab+c^2 \\ a^2+b^2 &= c^2 \end{align*}$$

   **Seconde figure.** Le côté de longueur ~a~ d'un triangle longe le côté de longueur ~b~ du triangle voisin, puis un côté du petit carré. Le petit carré a donc pour côté ~a-b~. Le grand carré a pour côté ~c~, donc :

   $$\begin{align*} c^2 &= 4\times\dfrac{ab}{2}+(a-b)^2 \\ &= 2ab+a^2-2ab+b^2 \\ &= a^2+b^2 \end{align*}$$

3.
   a. On développe le membre de gauche :

      $$\begin{align*} &(m^2-n^2)^2+(2mn)^2 \\ &= m^4-2m^2n^2+n^4+4m^2n^2 \\ &= m^4+2m^2n^2+n^4 \\ &= (m^2+n^2)^2 \end{align*}$$

   b. Comme ~m>n>0~, les nombres ~m^2-n^2~, ~2mn~ et ~m^2+n^2~ sont des entiers strictement positifs. D'après la réciproque du théorème de Pythagore, un triangle qui a ces longueurs pour côtés est rectangle. Voici trois exemples :

      | $m$ | $n$ | $m^2-n^2$ | $2mn$ | $m^2+n^2$ |
      | --- | --- | --- | --- | --- |
      | $2$ | $1$ | $3$ | $4$ | $5$ |
      | $3$ | $2$ | $5$ | $12$ | $13$ |
      | $4$ | $1$ | $15$ | $8$ | $17$ |

      Les deux plus petits côtés sont ~3~ et ~4~, puis ~5~ et ~12~, puis ~8~ et ~15~. Les rapports $\dfrac{4}{3}$, $\dfrac{12}{5}$ et $\dfrac{15}{8}$ sont différents : aucun de ces triangles n'est un agrandissement d'un autre.
