On cherche la droite qui rend une somme de carrés la plus petite possible. On procède en deux temps : d'abord la hauteur de la droite, puis sa pente. Chaque fois, il suffit de trouver le minimum d'un trinôme.

1.
   a. Les écarts à $D_1$ sont ~0~, ~0~, ~-2~ et ~0~. La somme de leurs carrés est ~4~. Les écarts à $D_2$ sont ~0.2~, ~0.4~, ~-1.4~ et ~0.8~ :

      $$0.2^2+0.4^2+(-1.4)^2+0.8^2=2.8$$

      **La droite $D_2$ a la plus petite somme de carrés.** Elle ne passe pourtant par aucun des quatre points, alors que $D_1$ passe par trois d'entre eux.
   b. **Somme des écarts.** Elle vaut ~-2~ pour $D_1$ et ~0~ pour $D_2$. Mais elle vaut aussi ~0~ pour la droite d'équation ~y=6~, dont les écarts sont ~-4~, ~-1~, ~0~ et ~5~. Or cette droite horizontale ne suit pas du tout le nuage. Les écarts positifs et négatifs se compensent : **ce critère est mauvais.**

      **Somme des distances.** Elle vaut ~2~ pour $D_1$ et ~2.8~ pour $D_2$. Cette fois, $D_1$ gagne : **la « meilleure » droite dépend du critère choisi.** Les carrés pénalisent beaucoup les grands écarts. On va voir qu'ils donnent aussi une seule droite et un calcul simple.

2. On note ~m~ la moyenne des nombres $u_i$, donc $u_1+\ldots+u_n=nm$. On développe chaque carré, $(u_1-b)^2=u_1^2-2u_1\times b+b^2$, puis on additionne :

   $$nb^2-2nmb+\left(u_1^2+\ldots+u_n^2\right)$$

   C'est un trinôme en ~b~, et ~n>0~ : il a un minimum, atteint en

   $$b=\dfrac{2nm}{2n}=m$$

   **La somme est minimale quand ~b~ est la moyenne des $u_i$.** Or $u_i=y_i-ax_i$, donc cette moyenne est $\overline{y}-a\overline{x}$. Pour la pente ~a~, la meilleure droite est donc celle d'équation $y=ax+\overline{y}-a\overline{x}$. Pour $x=\overline{x}$, on obtient $y=\overline{y}$ : **elle passe par ~G~.**

3.
   a. Une droite de pente ~a~ passant par ~G~ a pour équation $y=ax+\overline{y}-a\overline{x}$. L'écart d'un point est donc :

      $$y_i-ax_i-\overline{y}+a\overline{x}=Y_i-aX_i$$

      Son carré est $Y_i^2-2a\times X_i\times Y_i+a^2X_i^2$. On additionne :

      $$T(a)=Pa^2-2Qa+R$$

      Les abscisses ne sont pas toutes égales : au moins un $X_i$ n'est pas nul, donc ~P>0~. Le trinôme a alors un seul minimum, atteint en

      $$a=\dfrac{2Q}{2P}=\dfrac{Q}{P}$$

      **Il y a donc une seule droite des moindres carrés :** celle qui passe par ~G~ et qui a pour pente $\dfrac{Q}{P}$.
   b. Le point moyen est $G(2.5\,;6)$. On calcule :

      | $i$ | $X_i$ | $Y_i$ | $X_i^2$ | $X_i\times Y_i$ | $Y_i^2$ |
      | --- | --- | --- | --- | --- | --- |
      | $1$ | $-1.5$ | $-4$ | $2.25$ | $6$ | $16$ |
      | $2$ | $-0.5$ | $-1$ | $0.25$ | $0.5$ | $1$ |
      | $3$ | $0.5$ | $0$ | $0.25$ | $0$ | $0$ |
      | $4$ | $1.5$ | $5$ | $2.25$ | $7.5$ | $25$ |

      Les sommes sont ~P=5~, ~Q=14~ et ~R=42~. Donc :

      $$a=\dfrac{14}{5}=2.8$$

      $$b=6-2.5\times2.8=-1$$

      **La droite des moindres carrés a pour équation $y=2.8x-1$ : c'est $D_2$.**

      ```nuage
      titre: Les quatre points et la droite D₂
      nom x: x
      nom y: y
      x: 1 ; 2 ; 3 ; 4
      y: 2 ; 5 ; 6 ; 11
      origine: oui
      ajustement: affine
      indicateurs: point moyen
      description: La droite passe entre les quatre points et par le point moyen.
      ```

4. On remplace ~a~ par $\dfrac{Q}{P}$ :

   $$\begin{align*} T\left(\dfrac{Q}{P}\right) &= \dfrac{Q^2}{P}-\dfrac{2Q^2}{P}+R \\ &= R-\dfrac{Q^2}{P} \end{align*}$$

   Or $r^2=\dfrac{Q^2}{P\times R}$, donc $\dfrac{Q^2}{P}=R\times r^2$. **Le minimum est $R(1-r^2)$.** Pour les quatre points, $r=\dfrac{14}{\sqrt{210}}\approx0.966$, et ce minimum vaut $42\left(1-\dfrac{196}{210}\right)=2.8$.

   C'est une somme de carrés, donc $R(1-r^2)\geqslant0$. Les ordonnées ne sont pas toutes égales, donc ~R>0~. Alors $1-r^2\geqslant0$, c'est-à-dire **$r^2\leqslant1$**. On a $r^2=1$ exactement quand le minimum est nul, c'est-à-dire quand tous les écarts sont nuls. **On a donc ~r=1~ ou ~r=-1~ exactement quand les points sont alignés.**

5. Le point moyen devient $(2.5\,;11)$. Les $X_i$ ne changent pas, donc ~P=5~. Les $Y_i$ deviennent ~-9~, ~-6~, ~-5~ et ~20~ :

   $$Q=13.5+3-2.5+30=44$$

   $$a=\dfrac{44}{5}=8.8$$

   $$b=11-2.5\times8.8=-11$$

   **La droite devient $y=8.8x-11$ : un seul point a plus que triplé la pente.** C'est le revers des carrés : un grand écart, élevé au carré, pèse très lourd. **Il faut donc toujours regarder le nuage avant de se fier à la droite.**
