L'idée est de démontrer la formule pour des morceaux simples, les rectangles et les triangles rectangles, puis de montrer qu'elle reste vraie quand on colle ou quand on retire des morceaux.

1.
   a. On compte ligne par ligne les nœuds intérieurs, en orange sur la figure de la question b).

      | ordonnée | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- |
      | nœuds intérieurs | $6$ | $6$ | $6$ | $2$ |

      Donc ~I=20~. Sur le bord, en bleu, il y a les ~7~ nœuds de la base, les trois autres sommets et le nœud $(7\,;2)$, au milieu d'un côté : ~B=11~. On calcule :

      $$\mathcal{A}=20+\dfrac{11}{2}-1=24.5$$

      **L'aire du polygone est ~24.5~.**

   b. Le rectangle de ~8~ sur ~5~ a pour aire ~40~. On retire les cinq morceaux numérotés.

      ```figure
      fenetre: -1 ; 9 ; -1 ; 6
      taille: grande
      axes: non
      grille: 1
      description: Le même polygone dans un rectangle de 8 sur 5. Les nœuds intérieurs sont orange, les nœuds du bord sont bleus. Des tirets partagent le reste du rectangle en quatre triangles rectangles et un rectangle, numérotés de 1 à 5.
      ---
      polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(8, 4, visible=faux), point(4, 3, visible=faux), point(1, 5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
      polygone(point(0, 0, visible=faux), point(8, 0, visible=faux), point(8, 5, visible=faux), point(0, 5, visible=faux), couleur="gris", trait="tirets", epaisseur=2, opacite_fond=0)
      segment(point(4, 3, visible=faux), point(4, 5, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
      segment(point(4, 4, visible=faux), point(8, 4, visible=faux), couleur="gris", trait="tirets", epaisseur=2)
      pour i de 0 a 8:
          pour j de 0 a 5:
              point(i, j, couleur="gris", etiquette="aucune")
      pour i de 1 a 6:
          point(i, 1, couleur="orange", etiquette="aucune")
      pour i de 1 a 6:
          point(i, 2, couleur="orange", etiquette="aucune")
      pour i de 1 a 3:
          point(i, 3, couleur="orange", etiquette="aucune")
      pour i de 5 a 7:
          point(i, 3, couleur="orange", etiquette="aucune")
      pour i de 1 a 2:
          point(i, 4, couleur="orange", etiquette="aucune")
      pour i de 0 a 6:
          point(i, 0, couleur="bleu", etiquette="aucune")
      point(7, 2, couleur="bleu", etiquette="aucune")
      point(4, 3, couleur="bleu", etiquette="aucune")
      point(8, 4, couleur="bleu", etiquette="aucune")
      point(1, 5, couleur="bleu", etiquette="aucune")
      texte(7.35, 0.65, "1")
      texte(0.35, 3.5, "2")
      texte(3.35, 4.45, "3")
      texte(6.5, 4.5, "4")
      texte(5.3, 3.65, "5")
      ```

      | morceau | côtés | aire |
      | --- | --- | --- |
      | triangle 1 | $2$ et $4$ | $4$ |
      | triangle 2 | $1$ et $5$ | $2.5$ |
      | triangle 3 | $3$ et $2$ | $3$ |
      | rectangle 4 | $4$ et $1$ | $4$ |
      | triangle 5 | $4$ et $1$ | $2$ |

      Le total est $4+2.5+3+4+2=15.5$, et $40-15.5=24.5$. **On retrouve ~24.5~.**

2.
   a. On place le rectangle avec un sommet en $(0\,;0)$ et le sommet opposé en $(m\,;n)$. Un nœud est strictement à l'intérieur si son abscisse est l'un des entiers de ~1~ à ~m-1~, et son ordonnée l'un des entiers de ~1~ à ~n-1~. Il y a ~m-1~ choix pour l'abscisse et ~n-1~ choix pour l'ordonnée. **Donc $I=(m-1)(n-1)$.**

      On fait le tour du rectangle, en partant d'un sommet. Le tour a pour longueur $2(m+n)$, et on rencontre un nouveau nœud à chaque unité de longueur, jusqu'au retour au point de départ. **Donc $B=2(m+n)$.**

      On remplace dans $I+\dfrac{B}{2}-1$ :

      $$\begin{align*} &(m-1)(n-1)+(m+n)-1 \\ &= mn-m-n+1+m+n-1 \\ &= mn \end{align*}$$

      **C'est l'aire du rectangle : la formule de Pick est vraie pour tous ces rectangles.**

   b. La droite passe par $(0\,;0)$ et $(12\,;8)$. Sa pente est $\dfrac{8}{12}=\dfrac{2}{3}$. **Son équation est $y=\dfrac{2}{3}x$.**

      Si ~x~ est un entier, $\dfrac{2x}{3}$ est un entier seulement quand ~x~ est un multiple de ~3~. Entre ~0~ et ~12~, on trouve ~x=3~, ~x=6~ et ~x=9~. **L'hypoténuse porte ~3~ nœuds entre ses extrémités : $(3\,;2)$, $(6\,;4)$ et $(9\,;6)$.**

      Sur le bord, il y a ~13~ nœuds sur le côté horizontal, puis ~8~ autres nœuds sur le côté vertical, puis ces ~3~ nœuds. **Donc $B=13+8+3=24$.**

      Le rectangle de ~12~ sur ~8~ a $11\times7=77$ nœuds intérieurs.

      ```figure
      fenetre: -1 ; 13 ; -1 ; 9
      taille: grande
      axes: non
      grille: 1
      description: Un rectangle de 12 sur 8 et sa diagonale, qui passe par trois nœuds bleus entre ses extrémités. Les nœuds intérieurs du triangle situé sous la diagonale sont orange, les autres nœuds sont gris.
      ---
      polygone(point(0, 0, visible=faux), point(12, 0, visible=faux), point(12, 8, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
      polygone(point(0, 0, visible=faux), point(12, 0, visible=faux), point(12, 8, visible=faux), point(0, 8, visible=faux), couleur="gris", trait="tirets", epaisseur=2, opacite_fond=0)
      pour i de 0 a 12:
          pour j de 0 a 8:
              point(i, j, couleur="gris", etiquette="aucune")
      point(3, 2, couleur="bleu", etiquette="aucune")
      point(6, 4, couleur="bleu", etiquette="aucune")
      point(9, 6, couleur="bleu", etiquette="aucune")
      pour i de 2 a 11:
          point(i, 1, couleur="orange", etiquette="aucune")
      pour i de 4 a 11:
          point(i, 2, couleur="orange", etiquette="aucune")
      pour i de 5 a 11:
          point(i, 3, couleur="orange", etiquette="aucune")
      pour i de 7 a 11:
          point(i, 4, couleur="orange", etiquette="aucune")
      pour i de 8 a 11:
          point(i, 5, couleur="orange", etiquette="aucune")
      pour i de 10 a 11:
          point(i, 6, couleur="orange", etiquette="aucune")
      point(11, 7, couleur="orange", etiquette="aucune")
      ```

      Parmi eux, ~3~ sont sur la diagonale. Il en reste ~74~. La symétrie de centre $(6\,;4)$ transforme le nœud $(x\,;y)$ en $(12-x\,;8-y)$, qui est encore un nœud. Elle échange les deux triangles. Ils contiennent donc le même nombre de nœuds : **$I=\dfrac{77-3}{2}=37$.**

      La formule de Pick donne $37+\dfrac{24}{2}-1=48$. **C'est bien l'aire $\dfrac{12\times8}{2}=48$.**

   c. On fait le même raisonnement. Le rectangle de côtés ~m~ et ~n~ a $(m-1)(n-1)$ nœuds intérieurs, d'après la question 2) a). Parmi eux, ~k~ sont sur la diagonale. Les autres se partagent en deux moitiés égales, par symétrie. **Donc $I=\dfrac{(m-1)(n-1)-k}{2}$.**

      Sur le bord, il y a ~m+1~ nœuds sur un côté de l'angle droit, ~n~ autres nœuds sur le second, et ~k~ nœuds sur l'hypoténuse. **Donc ~B=m+n+1+k~.**

      Pour simplifier, on calcule d'abord ~2I+B~ :

      $$\begin{align*} 2I+B &= (m-1)(n-1)-k+m+n+1+k \\ &= mn-m-n+1+m+n+1 \\ &= mn+2 \end{align*}$$

      On divise par ~2~, puis on soustrait ~1~ :

      $$I+\dfrac{B}{2}-1=\dfrac{mn}{2}+1-1=\dfrac{mn}{2}$$

      **C'est l'aire du triangle : la formule de Pick est vraie pour tous ces triangles rectangles.**

3.
   a. *À l'intérieur.* Les nœuds intérieurs des deux polygones restent à l'intérieur. Les ~k~ nœuds situés entre les extrémités du côté commun passent aussi à l'intérieur. **Donc $I=I_1+I_2+k$.**

      *Sur le bord.* Dans la somme $B_1+B_2$, ces ~k~ nœuds sont comptés deux fois, alors qu'ils ne sont plus sur le bord : on retire ~2k~. Les deux extrémités sont comptées deux fois, alors qu'il faut les compter une seule fois : on retire ~2~. **Donc $B=B_1+B_2-2k-2$.**

      On divise ~B~ par ~2~ :

      $$\dfrac{B}{2}=\dfrac{B_1}{2}+\dfrac{B_2}{2}-k-1$$

      On remplace, et les deux nombres ~k~ se compensent :

      $$\begin{align*} &I+\dfrac{B}{2}-1 \\ &= I_1+I_2+\dfrac{B_1}{2}+\dfrac{B_2}{2}-2 \\ &= \left(I_1+\dfrac{B_1}{2}-1\right)+\left(I_2+\dfrac{B_2}{2}-1\right) \end{align*}$$

      **Les nombres de Pick s'ajoutent.** Les aires s'ajoutent aussi.

      Si, pour deux des trois polygones, le nombre de Pick est égal à l'aire, alors c'est vrai pour le troisième : on ajoute, ou on soustrait, les deux égalités. **La formule est donc vraie aussi pour le troisième.**

   b. On retire du rectangle les trois triangles rectangles numérotés.

      ```figure
      fenetre: -1.2 ; 7.2 ; -1 ; 6
      taille: moyenne
      axes: non
      grille: 1
      description: Le triangle de sommets (0 ; 0), (6 ; 2) et (2 ; 5) dans un rectangle de 6 sur 5. Le reste du rectangle est formé de trois triangles rectangles, numérotés de 1 à 3. Les nœuds intérieurs du triangle bleu sont orange.
      ---
      polygone(point(0, 0, visible=faux), point(6, 2, visible=faux), point(2, 5, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.15, epaisseur=2)
      polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(6, 5, visible=faux), point(0, 5, visible=faux), couleur="gris", trait="tirets", epaisseur=2, opacite_fond=0)
      pour i de 0 a 6:
          pour j de 0 a 5:
              point(i, j, couleur="gris", etiquette="aucune")
      pour i de 1 a 2:
          point(i, 1, couleur="orange", etiquette="aucune")
      pour i de 1 a 5:
          point(i, 2, couleur="orange", etiquette="aucune")
      pour i de 2 a 4:
          point(i, 3, couleur="orange", etiquette="aucune")
      pour i de 2 a 3:
          point(i, 4, couleur="orange", etiquette="aucune")
      point(0, 0, couleur="bleu", etiquette="aucune")
      point(3, 1, couleur="bleu", etiquette="aucune")
      point(6, 2, couleur="bleu", etiquette="aucune")
      point(2, 5, couleur="bleu", etiquette="aucune")
      texte(4.5, 0.55, "1")
      texte(4.6, 4.45, "2")
      texte(0.45, 3.5, "3")
      ```

      La formule est vraie pour le rectangle et pour ces trois triangles rectangles, d'après la question 2). On retire les triangles un par un. À chaque étape, la formule reste vraie d'après la question a). **Elle est donc vraie pour le triangle bleu.**

      Le rectangle a pour aire ~30~. Les triangles 1, 2 et 3 ont pour aires $\dfrac{6\times2}{2}=6$, $\dfrac{4\times3}{2}=6$ et $\dfrac{2\times5}{2}=5$. **L'aire du triangle bleu est $30-6-6-5=13$.**

      Contrôle : on compte ~I=12~. Sur le bord, il y a les trois sommets et le nœud $(3\,;1)$, donc ~B=4~. On a bien $12+\dfrac{4}{2}-1=13$.

   c. On part de rectangles et de triangles rectangles, pour lesquels la formule est vraie. Chaque fois qu'on colle ou qu'on retire un morceau, elle reste vraie. **La formule de Pick est donc vraie pour tous les polygones de l'énoncé.**

      **On a démontré** la formule pour les rectangles et les triangles rectangles, et le fait qu'elle reste vraie par collage et par retrait. **On a admis** que tout polygone s'obtient ainsi. Sans ce point, la démonstration ne serait pas complète.

4.
   a. Un côté joint deux nœuds. Les écarts entre leurs abscisses et entre leurs ordonnées sont des entiers. D'après le théorème de Pythagore, ~c^2~ est la somme des carrés de ces deux écarts. **Donc ~c^2~ est un entier.**

      Une hauteur partage le triangle équilatéral en deux triangles rectangles, d'hypoténuse ~c~ et dont un côté mesure $\dfrac{c}{2}$. Le carré de la hauteur est :

      $$c^2-\left(\dfrac{c}{2}\right)^2=\dfrac{3c^2}{4}$$

      La hauteur est donc $\dfrac{c\sqrt{3}}{2}$. **L'aire est** :

      $$\dfrac{1}{2}\times c\times\dfrac{c\sqrt{3}}{2}=\dfrac{c^2\sqrt{3}}{4}$$

   b. D'après la formule de Pick, le double de l'aire est ~2I+B-2~. **C'est un entier**, car ~I~ et ~B~ sont des entiers. On le note ~N~.

      D'après la question a), $N=\dfrac{c^2\sqrt{3}}{2}$. Comme ~c^2~ n'est pas nul, on obtient :

      $$\sqrt{3}=\dfrac{2N}{c^2}$$

      Or ~2N~ et ~c^2~ sont des entiers : $\sqrt{3}$ serait un nombre rationnel. C'est impossible, puisqu'on a admis que $\sqrt{3}$ est irrationnel. **Il n'existe donc aucun triangle équilatéral dont les trois sommets sont des nœuds du quadrillage.**
