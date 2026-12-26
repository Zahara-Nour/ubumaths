On cherche la droite qui rend une somme de carrés la plus petite possible. On procède en deux temps : d'abord la hauteur de la droite, puis sa pente. Chaque fois, il suffit de trouver le minimum d'un trinôme.

1.
   a. Pour ~x=1~, ~2~, ~3~ et ~4~, la droite $D_1$ donne ~2~, ~5~, ~8~ et ~11~. **Elle passe par $A_1$, $A_2$ et $A_4$.** Les écarts sont ~0~, ~0~, ~6-8=-2~ et ~0~ :

      $$S(3\,;-1)=0^2+0^2+(-2)^2+0^2=4$$

   b. La droite $D_2$ donne ~1.8~, ~4.6~, ~7.4~ et ~10.2~. Les écarts sont ~0.2~, ~0.4~, ~-1.4~ et ~0.8~ :

      $$\begin{align*} S(2.8\,;-1) &= 0.2^2+0.4^2 \\ &\ \ +(-1.4)^2+0.8^2 \\ &= 2.8 \end{align*}$$

      **La droite $D_2$ a la plus petite somme de carrés.** Elle ne passe pourtant par aucun des quatre points, alors que $D_1$ passe par trois d'entre eux.

2.
   a. Pour $D_2$ : $0.2+0.4-1.4+0.8=0$. Pour la droite d'équation ~y=6~, les écarts sont ~-4~, ~-1~, ~0~ et ~5~, et leur somme est aussi ~0~. Pourtant, cette droite horizontale ne suit pas du tout le nuage. Les écarts positifs et négatifs se compensent. **Ce critère est mauvais : il ne distingue pas une bonne droite d'une mauvaise.**
   b. Pour $D_1$ : ~0+0+2+0=2~. Pour $D_2$ : $0.2+0.4+1.4+0.8=2.8$. **Avec ce critère, c'est $D_1$ qui gagne : la « meilleure » droite dépend du critère choisi.** Les carrés pénalisent beaucoup les grands écarts. On va voir qu'ils donnent aussi une seule droite et un calcul simple.

3.
   a. Les nombres $u_i$ sont ~2-a~, ~5-2a~, ~6-3a~ et ~11-4a~. Leur somme est ~24-10a~, donc :

      $$m=\dfrac{24-10a}{4}=6-2.5a$$

   b. On développe chaque carré : $(u_1-b)^2=u_1^2-2u_1\times b+b^2$, et de même pour les autres. On additionne, avec $u_1+u_2+u_3+u_4=4m$ :

      $$4b^2-8mb+\left(u_1^2+u_2^2+u_3^2+u_4^2\right)$$

      Le coefficient de $b^2$ est positif : ce trinôme a un minimum, atteint en

      $$b=\dfrac{8m}{2\times4}=m$$

      **La somme des carrés est minimale pour ~b=m~.**
   c. Pour la pente ~a~, la meilleure droite est donc celle d'équation $y=ax+6-2.5a$. Pour ~x=2.5~, on obtient ~y=6~. **Elle passe donc par $G(2.5\,;6)$,** quelle que soit la pente ~a~.

4.
   a. On calcule :

      | $i$ | $X_i$ | $Y_i$ | $X_i^2$ | $X_i\times Y_i$ | $Y_i^2$ |
      | --- | --- | --- | --- | --- | --- |
      | $1$ | $-1.5$ | $-4$ | $2.25$ | $6$ | $16$ |
      | $2$ | $-0.5$ | $-1$ | $0.25$ | $0.5$ | $1$ |
      | $3$ | $0.5$ | $0$ | $0.25$ | $0$ | $0$ |
      | $4$ | $1.5$ | $5$ | $2.25$ | $7.5$ | $25$ |

      Les sommes des trois dernières colonnes sont ~5~, ~14~ et ~42~. Or $(Y_i-aX_i)^2=Y_i^2-2a\times X_i\times Y_i+a^2X_i^2$. On additionne les quatre lignes :

      $$T(a)=42-2a\times14+5a^2$$

      **Donc $T(a)=5a^2-28a+42$.**
   b. Le minimum de ce trinôme est atteint en $a=\dfrac{28}{2\times5}=2.8$. Alors :

      $$T(2.8)=39.2-78.4+42=2.8$$

      $$b=6-2.5\times2.8=-1$$

      **La droite des moindres carrés a pour équation $y=2.8x-1$ : c'est $D_2$.** Aucune autre droite n'a une somme de carrés aussi petite que ~2.8~.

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

5.
   a. On développe comme à la question 4) a), puis on additionne les ~n~ lignes :

      $$T(a)=R-2a\times Q+a^2\times P$$

      **Donc $T(a)=Pa^2-2Qa+R$.** Les abscisses ne sont pas toutes égales : au moins un $X_i$ n'est pas nul, donc ~P>0~. Le trinôme a alors un seul minimum, atteint en

      $$a=\dfrac{2Q}{2P}=\dfrac{Q}{P}$$

      **Il y a donc une seule droite des moindres carrés :** celle qui passe par le point moyen et qui a cette pente.
   b. On remplace ~a~ par $\dfrac{Q}{P}$ :

      $$\begin{align*} T\left(\dfrac{Q}{P}\right) &= \dfrac{Q^2}{P}-\dfrac{2Q^2}{P}+R \\ &= R-\dfrac{Q^2}{P} \end{align*}$$

      Or $r^2=\dfrac{Q^2}{P\times R}$, donc $\dfrac{Q^2}{P}=R\times r^2$. **Le minimum est $R-R\times r^2=R(1-r^2)$.** Pour les quatre points, $r=\dfrac{14}{\sqrt{210}}\approx0.966$, et l'on retrouve :

      $$42\left(1-\dfrac{196}{210}\right)=2.8$$

   c. Ce minimum est une somme de carrés : $R(1-r^2)\geqslant0$. Les ordonnées ne sont pas toutes égales, donc ~R>0~. Alors $1-r^2\geqslant0$, c'est-à-dire **$r^2\leqslant1$**. On a $r^2=1$ exactement quand le minimum est nul, c'est-à-dire quand tous les écarts sont nuls. **On a donc ~r=1~ ou ~r=-1~ exactement quand les points sont alignés.**

6.
   a. La variable `Q` additionne les produits $X_i\times Y_i$. La pente est $\dfrac{Q}{P}$, et la droite passe par le point moyen :

      ```python
      def moindres_carres(x, y):
          n = len(x)
          mx = sum(x) / n
          my = sum(y) / n
          P = 0
          Q = 0
          for i in range(n):
              P = P + (x[i] - mx)**2
              Q = Q + (x[i] - mx) * (y[i] - my)
          a = Q / P
          b = my - a * mx
          return a, b

      print(moindres_carres([1, 2, 3, 4], [2, 5, 6, 11]))
      print(moindres_carres([1, 2, 3, 4], [2, 5, 6, 31]))
      ```

   b. Le premier affichage est `(2.8, -1.0)` : on retrouve $D_2$. Le second est `(8.8, -11.0)`. **La droite devient $y=8.8x-11$ : un seul point a plus que triplé la pente.** C'est le revers des carrés : un grand écart, élevé au carré, pèse très lourd. **Il faut donc toujours regarder le nuage avant de se fier à la droite.**
