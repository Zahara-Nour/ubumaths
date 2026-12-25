L'idée est de remplacer la vitesse à un instant, impossible à calculer directement, par des vitesses moyennes sur des durées de plus en plus courtes.

1.
   a. Au bout de ~0~, ~1~, ~2~, ~3~, ~4~ et ~5~ s, la bille a parcouru ~0~, ~10~, ~40~, ~90~, ~160~ et ~250~ cm. On soustrait deux distances qui se suivent.

      | seconde | 1re | 2e | 3e | 4e | 5e |
      | --- | --- | --- | --- | --- | --- |
      | distance (cm) | $10$ | $30$ | $50$ | $70$ | $90$ |
      | divisée par $10$ | $1$ | $3$ | $5$ | $7$ | $9$ |

      **On reconnaît les premiers nombres impairs.** C'est ce que Galilée avait observé. La bille parcourt de plus en plus de distance en une seconde : elle accélère.

   b. Soit ~a~ et ~b~ deux instants, avec $0\leqslant a<b\leqslant5$. On étudie le signe de la différence :

      $$\begin{align*} d(b)-d(a) &= 10b^2-10a^2 \\ &= 10(b^2-a^2) \\ &= 10(b-a)(b+a) \end{align*}$$

      Comme ~a<b~, on a ~b-a>0~. Comme $a\geqslant0$ et ~b>0~, on a ~b+a>0~. Donc ~d(b)-d(a)>0~, c'est-à-dire ~d(a)<d(b)~. **La fonction ~d~ est croissante sur $[0\,;5]$.**

2.
   a. On a ~d(2)=40~. Voici les taux pour six nombres ~h~ ; d'autres choix conviennent.

      | $h$ | $d(2+h)$ | $d(2+h)-d(2)$ | taux |
      | --- | --- | --- | --- |
      | $1$ | $90$ | $50$ | $50$ |
      | $0.1$ | $44.1$ | $4.1$ | $41$ |
      | $0.01$ | $40.401$ | $0.401$ | $40.1$ |
      | $-1$ | $10$ | $-30$ | $30$ |
      | $-0.1$ | $36.1$ | $-3.9$ | $39$ |
      | $-0.01$ | $39.601$ | $-0.399$ | $39.9$ |

      Les taux semblent s'approcher de ~40~. **On conjecture que la vitesse à l'instant ~2~ est ~40~ cm/s.**

   b. Soit ~h~ un nombre non nul. On développe ~(2+h)^2~ :

      $$\begin{align*} d(2+h)-d(2) &= 10(2+h)^2-40 \\ &= 10(4+4h+h^2)-40 \\ &= 40h+10h^2 \\ &= h(40+10h) \end{align*}$$

      On divise par ~h~, qui n'est pas nul : le taux est égal à ~40+10h~. Quand ~h~ s'approche de ~0~, le nombre ~10h~ s'approche de ~0~, donc le taux s'approche de ~40~. **La vitesse instantanée à l'instant ~2~ est bien ~40~ cm/s.** C'est le nombre dérivé de ~d~ en ~2~.

3.
   a. On fait le même calcul, avec ~a~ à la place de ~2~ :

      $$\begin{align*} d(a+h)-d(a) &= 10(a+h)^2-10a^2 \\ &= 10(a^2+2ah+h^2)-10a^2 \\ &= 20ah+10h^2 \\ &= h(20a+10h) \end{align*}$$

      Pour ~h~ non nul, le taux est donc ~20a+10h~. Quand ~h~ s'approche de ~0~, il s'approche de ~20a~. **La vitesse à l'instant ~a~ est $v(a)=20a$**, en cm/s. La fonction ~v~ est linéaire : **la vitesse est proportionnelle à ~a~**.

   b. En bas de la planche, la vitesse est $v(5)=20\times5=100$, soit ~100~ cm/s. En ~5~ s, la bille parcourt sur le sol $100\times5=500$, soit **~500~ cm**. La planche mesure ~250~ cm : **c'est le double**.

4.
   a. On calcule le taux de variation de ~e~ entre ~a~ et ~a+h~, avec ~h~ non nul :

      D'abord, $e(a+h)$ est égal à :

      $$\begin{align*} &60(a+h)-10(a+h)^2 \\ &=60a+60h-10a^2-20ah-10h^2 \end{align*}$$

      On soustrait ~e(a)=60a-10a^2~ :

      $$\begin{align*} e(a+h)-e(a) &= 60h-20ah-10h^2 \\ &= h(60-20a-10h) \end{align*}$$

      Le taux est donc ~60-20a-10h~. Quand ~h~ s'approche de ~0~, il s'approche de ~60-20a~. **La vitesse à l'instant ~a~ est ~60-20a~ cm/s.**

      Elle est positive si ~a<3~ : la bille monte. Elle est nulle si ~a=3~. Elle est négative si ~a>3~ : la bille redescend. **La bille s'arrête donc à l'instant ~3~.**

   b. La bille monte jusqu'à l'instant ~3~, puis redescend. On conjecture que la plus grande distance est ~e(3)=180-90=90~, en centimètres.

      Pour le démontrer, on compare ~e(t)~ à ~90~ :

      $$\begin{align*} 90-e(t) &= 90-60t+10t^2 \\ &= 10(t^2-6t+9) \\ &= 10(t-3)^2 \end{align*}$$

      Un carré est positif ou nul, donc $90-e(t)\geqslant0$, c'est-à-dire $e(t)\leqslant90$ pour tout ~t~ de $[0\,;6]$. De plus, ~e(3)=90~. **Le maximum de ~e~ est ~90~, atteint à l'instant ~3~.** La bille monte de ~90~ cm le long de la planche, moins que ~250~ cm : elle ne quitte pas la planche.

      ```variation
      variable: t
      domain: 0, 3, 6

      variation: e(t)
        0: 0, bottom
        3: 90, top
        6: 0, bottom
      ```

      **Au maximum, la vitesse est nulle.** Sur le graphique, la droite qui touche la courbe en son point le plus haut ~S~ est horizontale : son coefficient directeur est ~0~. Avant ce point, la vitesse est positive et ~e~ est croissante ; après, elle est négative et ~e~ est décroissante. En Première, on démontrera que le signe du nombre dérivé donne les variations d'une fonction.

      ```courbe
      x: 0 ; 6.5
      y: 0 ; 105
      grille: 1 ; 10
      axes: x = t (s) ; y = e(t) (cm)
      f(x) = 60*x-10*x^2 sur [0 ; 6]   bleu
      g(x) = 90   rouge pointillé
      points: S(3 ; 90)
      taille: moyenne
      description: La courbe de e monte de 0 à 90 entre les instants 0 et 3, puis redescend jusqu'à 0 à l'instant 6. Une droite horizontale la touche en son point le plus haut.
      ```
