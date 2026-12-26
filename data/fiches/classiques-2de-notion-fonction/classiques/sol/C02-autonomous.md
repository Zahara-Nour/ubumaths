L'idée est de compter les tranches de temps qui ont commencé : le prix reste constant pendant une tranche, puis il saute. La partie entière fait ce comptage.

1. Sur $[0\,;1[$, le prix est ~3~ € ; sur $[1\,;2[$, il est ~5~ € ; et ainsi de suite. La courbe est faite de paliers. L'extrémité gauche de chaque palier appartient à la courbe (disque plein), l'extrémité droite ne lui appartient pas (disque vide).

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

   Le palier de hauteur ~7~ est au-dessus de $[2\,;3[$ : **les antécédents de ~7~ sont tous les nombres de $[2\,;3[$.** Les prix possibles sont les nombres impairs ~3~, ~5~, ~7~, ~9~, etc. : **~6~ n'a aucun antécédent.**

   Soit ~t>=0~ et ~n=E(t)~, donc ~n<=t<n+1~. Les nouvelles heures ont commencé aux instants ~1~, ~2~, …, ~n~ : on a ajouté ~n~ fois ~2~ €. Donc ~P(t)=3+2n~, c'est-à-dire **~P(t)=3+2E(t)~**.

2. **La première égalité est vraie.** On note ~n=E(x)~, donc ~n<=x<n+1~. On ajoute ~1~ : ~n+1<=x+1<n+2~. Comme ~n+1~ est un entier, ~E(x+1)=n+1~, c'est-à-dire ~E(x+1)=E(x)+1~.

   **La seconde est fausse.** Pour ~x=0.5~, on a ~E(2x)=E(1)=1~, mais ~2E(x)=2E(0.5)=0~.

   Pour la dernière question, on note encore ~n=E(x)~ et on coupe l'intervalle $[n\,;n+1[$ en deux.

   - Si ~n<=x<n+0.5~, alors ~2n<=2x<2n+1~. Comme ~2n~ est un entier, ~E(2x)=2n~, donc ~E(2x)=2E(x)~.
   - Si ~n+0.5<=x<n+1~, alors ~2n+1<=2x<2n+2~. Comme ~2n+1~ est un entier, ~E(2x)=2n+1~, donc ~E(2x)=2E(x)+1~.

   **Dans tous les cas, ~E(2x)~ est égal à ~2E(x)~ ou à ~2E(x)+1~.**

3. Une durée de ~t~ heures est une durée de ~2t~ demi-heures. Le nombre de nouvelles demi-heures commencées est donc ~E(2t)~, et **~Q(t)=1.5+1.5E(2t)~**. On calcule les prix par demi-heure.

   | $t$ | $[0\,;0.5[$ | $[0.5\,;1[$ | $[1\,;1.5[$ | $[1.5\,;2[$ |
   | --- | --- | --- | --- | --- |
   | $P(t)$ | $3$ | $3$ | $5$ | $5$ |
   | $Q(t)$ | $1.5$ | $3$ | $4.5$ | $6$ |

   | $t$ | $[2\,;2.5[$ | $[2.5\,;3[$ | $[3\,;3.5[$ | $[3.5\,;4[$ |
   | --- | --- | --- | --- | --- |
   | $P(t)$ | $7$ | $7$ | $9$ | $9$ |
   | $Q(t)$ | $7.5$ | $9$ | $10.5$ | $12$ |

   L'ensemble des solutions de ~Q(t)<P(t)~ sur $[0\,;4[$ est **$[0\,;0.5[\,\cup\,[1\,;1.5[$**.

   On suppose maintenant ~t>=2~ et on note ~n=E(t)~, donc ~n>=2~. D'après la question 2), ~E(2t)~ vaut ~2n~ ou ~2n+1~, donc ~E(2t)>=2n~. Alors :

   $$\begin{align*} Q(t) &= 1.5+1.5E(2t) \\ &\geqslant 1.5+1.5\times2n \\ &= 1.5+3n \end{align*}$$

   Or ~P(t)=3+2n~, et ~1.5+3n>3+2n~ équivaut à ~n>1.5~, ce qui est vrai. Donc ~Q(t)>P(t)~ : **à partir de ~2~ h, le parking A est toujours moins cher.**

4. Pour ~t=1~, le prix est ~2~ €, mais la formule donne ~2+2*1=4~. **Elle ne convient pas** quand la durée est un nombre entier d'heures.

   On essaie ~-2E(-t)~ :

   - pour ~t=0.5~ : ~E(-0.5)=-1~, on obtient ~2~ ;
   - pour ~t=1~ : ~E(-1)=-1~, on obtient ~2~ ;
   - pour ~t=1.5~ : ~E(-1.5)=-2~, on obtient ~4~ ;
   - pour ~t=2~ : ~E(-2)=-2~, on obtient ~4~.

   Ce sont les prix du parking C. **On conjecture que ~R(t)=-2E(-t)~ pour tout ~t>0~.**

   Démonstration. Soit ~t>0~ et ~n~ le nombre d'heures commencées : ~n~ est un entier et ~n-1<t<=n~. Le prix est ~R(t)=2n~. On multiplie l'encadrement par ~-1~, qui est négatif, donc l'ordre change : ~-n<=-t< -n+1~. Comme ~-n~ est un entier, ~E(-t)=-n~. Donc ~-2E(-t)=-2*(-n)=2n~, et **~R(t)=-2E(-t)~**.
