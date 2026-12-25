L'idée est de compter les tranches de temps qui ont commencé : le prix reste constant pendant une tranche, puis il saute.

1.
   a. On compte les nouvelles heures qui ont commencé après l'entrée.

      - ~40~ min : aucune nouvelle heure n'a commencé. On paie **~3~ €**.
      - ~1~ h : la deuxième heure vient de commencer. On paie ~3+2=5~, soit **~5~ €**.
      - ~2~ h ~30~ min : deux nouvelles heures ont commencé. On paie ~3+2*2=7~, soit **~7~ €**.
      - ~3~ h ~59~ min : trois nouvelles heures ont commencé. On paie ~3+3*2=9~, soit **~9~ €**.

   b. **~P~ est une fonction, car à chaque durée correspond un seul prix.** Plusieurs durées peuvent avoir le même prix, cela ne pose pas de problème.

      Sur $[0\,;1[$, le prix est ~3~ € ; sur $[1\,;2[$, il est ~5~ € ; et ainsi de suite. La courbe est faite de morceaux horizontaux, les **paliers**. L'extrémité gauche de chaque palier appartient à la courbe (disque plein). L'extrémité droite ne lui appartient pas (disque vide), car le prix a déjà changé.

      ```courbe
      x: 0 ; 5.4
      y: 0 ; 12
      grille: 1 ; 1
      axes: x = t (h) ; y = P(t) (€)
      f(x) = 3 sur [0 ; 1[   bleu
      g(x) = 5 sur [1 ; 2[   bleu
      h(x) = 7 sur [2 ; 3[   bleu
      k(x) = 9 sur [3 ; 4[   bleu
      m(x) = 11 sur [4 ; 5[   bleu
      taille: moyenne
      description: Courbe en escalier : cinq paliers horizontaux de longueur 1, aux hauteurs 3, 5, 7, 9 et 11. Chaque palier a un disque plein à gauche et un disque vide à droite.
      ```

   c. On lit que le palier de hauteur ~7~ est au-dessus de l'intervalle $[2\,;3[$. **Les antécédents de ~7~ sont tous les nombres de $[2\,;3[$.** Les prix possibles sont ~3~, ~5~, ~7~, ~9~, etc. : on ajoute toujours ~2~ à un nombre impair, donc le prix est impair. **Le nombre ~6~ n'a aucun antécédent.**
   d. On cherche les durées telles que ~P(t)<=10~. Le palier à ~9~ € va jusqu'à ~4~ h exclu, et à ~4~ h le prix passe à ~11~ €. L'ensemble des solutions est $[0\,;4[$ : **on peut stationner moins de ~4~ heures.**

2.
   a. On encadre chaque nombre par deux entiers consécutifs.

      - ~3<=3.7<4~, donc **~E(3.7)=3~**.
      - ~5<=5<6~, donc **~E(5)=5~**.
      - ~-2<=-1.2< -1~, donc **~E(-1.2)=-2~**. Ce n'est pas ~-1~, car ~-1~ est plus grand que ~-1.2~.
      - $3\leqslant\pi<4$, donc **$E(\pi)=3$**.
      - ~7^2=49~ et ~8^2=64~, donc $7\leqslant\sqrt{50}<8$ et **$E(\sqrt{50})=7$**.

   b. Quand ~t~ est dans $[n\,;n+1[$, les nouvelles heures ont commencé aux instants ~1~, ~2~, …, ~n~. **On a donc ajouté ~n~ fois ~2~ €**, et ~P(t)=3+2n~. Or ~n<=t<n+1~, donc ~n=E(t)~. Ainsi **~P(t)=3+2E(t)~**. Tout nombre positif ~t~ est dans un de ces intervalles : la formule est vraie pour tout ~t>=0~.
   c. On calcule :

      - pour ~x=3.2~ : ~E(3.7)=3~ ;
      - pour ~x=3.7~ : ~E(4.2)=4~ ;
      - pour ~x=3.5~ : ~E(4)=4~.

      On obtient l'entier le plus proche de ~x~, et l'entier du dessus quand ~x~ est au milieu. **Ce calcul donne l'arrondi de ~x~ à l'unité.**

3.
   a. **Vrai.** On note ~n=E(x)~. Alors ~n<=x<n+1~. On ajoute ~1~ à chaque membre : ~n+1<=x+1<n+2~. Comme ~n+1~ est un entier, cela signifie que ~E(x+1)=n+1~, c'est-à-dire ~E(x+1)=E(x)+1~.
   b. **Faux.** Un contre-exemple suffit. Pour ~x=0.5~, on a ~E(2x)=E(1)=1~, mais ~2E(x)=2E(0.5)=0~.

4.
   a. Une durée de ~t~ heures est une durée de ~2t~ demi-heures. Le nombre de nouvelles demi-heures commencées est donc ~E(2t)~. Chacune coûte ~1.50~ €, et on a payé ~1.50~ € à l'entrée : **~Q(t)=1.5+1.5E(2t)~**.
   b. Pour le parking B, on ajoute ~1.5~ d'une colonne à la suivante.

      | $t$ | $[0\,;0.5[$ | $[0.5\,;1[$ | $[1\,;1.5[$ | $[1.5\,;2[$ |
      | --- | --- | --- | --- | --- |
      | $P(t)$ | $3$ | $3$ | $5$ | $5$ |
      | $Q(t)$ | $1.5$ | $3$ | $4.5$ | $6$ |

      | $t$ | $[2\,;2.5[$ | $[2.5\,;3[$ | $[3\,;3.5[$ | $[3.5\,;4[$ |
      | --- | --- | --- | --- | --- |
      | $P(t)$ | $7$ | $7$ | $9$ | $9$ |
      | $Q(t)$ | $7.5$ | $9$ | $10.5$ | $12$ |

   c. On compare les deux lignes. L'ensemble des solutions de ~Q(t)<P(t)~ sur $[0\,;4[$ est **$[0\,;0.5[\,\cup\,[1\,;1.5[$**. Les prix sont égaux sur $[0.5\,;1[$. **Le parking A est le moins cher sur $[1.5\,;4[$.**
   d. On a ~n<=t~, donc ~2n<=2t~. Or ~2n~ est un entier et ~E(2t)~ est le plus grand entier inférieur ou égal à ~2t~. Donc **~E(2t)>=2n~**. On en déduit :

      $$\begin{align*} Q(t) &= 1.5+1.5E(2t) \\ &\geqslant 1.5+1.5\times2n \\ &= 1.5+3n \end{align*}$$

      De plus, ~P(t)=3+2n~. On compare ces deux nombres : ~1.5+3n>3+2n~ équivaut à ~n>1.5~. Or ~t>=2~, donc ~n>=2~ : l'inégalité est vraie. Ainsi ~Q(t)>P(t)~ : **à partir de ~2~ h, le parking A est toujours moins cher que le parking B.**

5.
   a. On compte les heures commencées : **~R(0.5)=2~, ~R(1)=2~, ~R(1.5)=4~ et ~R(2)=4~**. Pour ~t=1~, la formule ~2+2E(t)~ donne ~2+2*1=4~, alors que le prix est ~2~ €. **Elle ne convient pas.**
   b. On calcule d'abord ~E(-t)~ :

      - ~E(-0.5)=-1~ et ~-2*(-1)=2~ ;
      - ~E(-1)=-1~ et ~-2*(-1)=2~ ;
      - ~E(-1.5)=-2~ et ~-2*(-2)=4~ ;
      - ~E(-2)=-2~ et ~-2*(-2)=4~.

      **On retrouve bien ~2~, ~2~, ~4~ et ~4~.**

   c. On a ~n-1<t<=n~. On multiplie par ~-1~, qui est négatif, donc l'ordre change : ~-n<=-t< -n+1~. Comme ~-n~ est un entier, **~E(-t)=-n~**.

      Quand ~t~ est dans $]n-1\,;n]$, ~n~ heures ont commencé, donc ~R(t)=2n~. Or ~-2E(-t)=-2*(-n)=2n~. Ainsi **~R(t)=-2E(-t)~**. Tout nombre ~t>0~ est dans un de ces intervalles : la formule est toujours vraie.

6.
   a. On augmente ~n~ de ~1~ tant que l'entier suivant ne dépasse pas ~x~.

      ```python
      def E(x):
          n = 0
          while n + 1 <= x:
              n = n + 1
          return n
      ```

      À la sortie de la boucle, ~n+1>x~ et ~n<=x~ : `n` est bien la partie entière.

   b. On utilise la formule de la question 2) b).

      ```python
      def prix(t):
          return 3 + 2 * E(t)
      ```

      Par exemple, `prix(2.5)` renvoie `7`.

   c. **Non.** On a vu que ~E(-1.2)=-2~, alors que `int(-1.2)` renvoie `-1`. La fonction `int` enlève la partie décimale. Pour un nombre positif, c'est la partie entière. Pour un nombre négatif qui n'est pas entier, ce n'est pas la partie entière.
