L'idée est de remplacer la vitesse à un instant, impossible à calculer directement, par des vitesses moyennes sur des durées de plus en plus courtes.

1.
   a. On remplace ~t~ dans ~d(t)=10t^2~.

      | $t$ (s) | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | $d(t)$ (cm) | $0$ | $10$ | $40$ | $90$ | $160$ | $250$ |

   b. On soustrait deux distances qui se suivent. Par exemple, pendant la deuxième seconde, la bille parcourt ~40-10=30~ cm.

      | seconde | 1re | 2e | 3e | 4e | 5e |
      | --- | --- | --- | --- | --- | --- |
      | distance (cm) | $10$ | $30$ | $50$ | $70$ | $90$ |
      | divisée par $10$ | $1$ | $3$ | $5$ | $7$ | $9$ |

      **On reconnaît les premiers nombres impairs.** C'est ce que Galilée avait observé. La bille parcourt de plus en plus de distance en une seconde : elle accélère.

   c. On factorise par ~10~, puis on reconnaît une différence de deux carrés :

      $$\begin{align*} d(b)-d(a) &= 10b^2-10a^2 \\ &= 10(b^2-a^2) \\ &= 10(b-a)(b+a) \end{align*}$$

      Comme ~a<b~, on a ~b-a>0~. Comme $a\geqslant0$ et ~b>0~, on a ~b+a>0~. Donc ~d(b)-d(a)>0~, c'est-à-dire ~d(a)<d(b)~. **La fonction ~d~ est croissante sur $[0\,;5]$.**

2.
   a. On a ~d(2)=40~. Par exemple, pour ~h=0.1~ :

      $$\dfrac{d(2.1)-d(2)}{0.1}=\dfrac{44.1-40}{0.1}=41$$

      Pour ~h=-0.1~ :

      $$\dfrac{d(1.9)-d(2)}{-0.1}=\dfrac{36.1-40}{-0.1}=39$$

      | $h$ | $d(2+h)$ | $d(2+h)-d(2)$ | taux |
      | --- | --- | --- | --- |
      | $1$ | $90$ | $50$ | $50$ |
      | $0.1$ | $44.1$ | $4.1$ | $41$ |
      | $0.01$ | $40.401$ | $0.401$ | $40.1$ |
      | $-1$ | $10$ | $-30$ | $30$ |
      | $-0.1$ | $36.1$ | $-3.9$ | $39$ |
      | $-0.01$ | $39.601$ | $-0.399$ | $39.9$ |

   b. On développe ~(2+h)^2~ :

      $$\begin{align*} d(2+h)-d(2) &= 10(2+h)^2-40 \\ &= 10(4+4h+h^2)-40 \\ &= 40h+10h^2 \\ &= h(40+10h) \end{align*}$$

      Comme ~h~ n'est pas nul, on peut diviser par ~h~ : **le taux est égal à ~40+10h~**.

   c. Quand ~h~ s'approche de ~0~, le nombre ~10h~ s'approche de ~0~, donc le taux s'approche de ~40~. **La vitesse instantanée à l'instant ~2~ est ~40~ cm/s.** C'est le nombre dérivé de ~d~ en ~2~.

3.
   a. On fait le même calcul, avec ~a~ à la place de ~2~ :

      $$\begin{align*} d(a+h)-d(a) &= 10(a+h)^2-10a^2 \\ &= 10(a^2+2ah+h^2)-10a^2 \\ &= 20ah+10h^2 \\ &= h(20a+10h) \end{align*}$$

      On divise par ~h~, qui n'est pas nul : **le taux est égal à ~20a+10h~**.

   b. Quand ~h~ s'approche de ~0~, ce taux s'approche de ~20a~. Donc **$v(a)=20a$**. On retrouve bien $v(2)=40$.

      La fonction ~v~ est linéaire : la vitesse est proportionnelle à la durée du parcours. **Quand la durée double, la vitesse double aussi.**

   c. En bas de la planche, la vitesse est $v(5)=20\times5=100$, soit **~100~ cm/s**. C'est ~1~ m/s. En une heure, soit ~3600~ s, la bille parcourrait ~3600~ m à cette vitesse : **~3.6~ km/h**.

      Sur le sol, en ~5~ s, elle parcourt $100\times5=500$, soit **~500~ cm**. La planche mesure ~250~ cm : **c'est le double**. La vitesse en bas est donc le double de la vitesse moyenne sur la planche, qui vaut $\dfrac{250}{5}=50$ cm/s.

4.
   a. Le taux de variation est $\dfrac{d(2+h)-d(2)}{h}$. Or ~h~ est la différence ~(2+h)-2~ des abscisses. **Le taux est donc le coefficient directeur de la droite qui passe par les points de la courbe d'abscisses ~2~ et ~2+h~**, c'est-à-dire $(2\,;40)$ et $(2+h\,;d(2+h))$.

   b. Une droite de coefficient directeur ~40~ représente une fonction affine $t\mapsto40t+k$. Elle passe par $(2\,;40)$, donc $40\times2+k=40$, d'où ~k=-40~. **C'est la droite de la fonction $t\mapsto40t-40$.**

   c. On met ~10~ en facteur, puis on reconnaît une identité remarquable :

      $$\begin{align*} d(t)-(40t-40) &= 10t^2-40t+40 \\ &= 10(t^2-4t+4) \\ &= 10(t-2)^2 \end{align*}$$

      Un carré est toujours positif ou nul, donc $d(t)\geqslant40t-40$ : **la courbe n'est jamais au-dessous de la droite**. La différence est nulle seulement si ~t-2=0~, c'est-à-dire ~t=2~. **La courbe ne touche donc la droite qu'au point $(2\,;40)$.**

      Sur le graphique, la courbe de ~d~ est en bleu et la tangente en rouge. Elle touche la courbe en ~A~, d'abscisse ~2~. Les droites en pointillé $(AB)$ et $(AC)$ correspondent à ~h=1~ et à ~h=2~ : leurs coefficients directeurs sont ~50~ et ~60~. Plus ~h~ est proche de ~0~, plus la droite est proche de la tangente.

      ```courbe
      x: 0 ; 5
      y: -40 ; 260
      grille: 1 ; 50
      axes: x = t (s) ; y = d(t) (cm)
      f(x) = 10*x^2 sur [0 ; 5]   bleu
      g(x) = 40*x-40   rouge
      h(x) = 50*x-60   orange pointillé
      k(x) = 60*x-80   vert pointillé
      points: A(2 ; 40), B(3 ; 90), C(4 ; 160)
      taille: grande
      description: La courbe de d et sa tangente au point d'abscisse 2, qui la touche en ce seul point. Deux droites en pointillé, plus pentues, passent par ce point et recoupent la courbe aux abscisses 3 et 4.
      ```

5.
   a. On développe ~(a+h)^2~, puis on factorise par ~h~ :

      D'abord, $e(a+h)$ est égal à :

      $$\begin{align*} &60(a+h)-10(a+h)^2 \\ &=60a+60h-10a^2-20ah-10h^2 \end{align*}$$

      On soustrait ~e(a)=60a-10a^2~ :

      $$\begin{align*} e(a+h)-e(a) &= 60h-20ah-10h^2 \\ &= h(60-20a-10h) \end{align*}$$

      **Le taux est donc ~60-20a-10h~.** Quand ~h~ s'approche de ~0~, il s'approche de ~60-20a~. **La vitesse à l'instant ~a~ est ~60-20a~ cm/s.**

   b. On a ~60-20a=0~ pour ~a=3~, et ~60-20a>0~ pour ~a<3~.

      - Avant ~3~ s, **la vitesse est positive** : la bille monte, et ~e~ est croissante.
      - À ~3~ s, **la vitesse est nulle** : la bille s'arrête un instant.
      - Après ~3~ s, **la vitesse est négative** : la bille redescend, et ~e~ est décroissante.

      Voici le tableau de variations de ~e~ :

      ```variation
      variable: t
      domain: 0, 3, 6

      variation: e(t)
        0: 0, bottom
        3: 90, top
        6: 0, bottom
      ```

   c. On développe le membre de droite :

      $$\begin{align*} 90-10(t-3)^2 &= 90-10(t^2-6t+9) \\ &= 90-10t^2+60t-90 \\ &= 60t-10t^2 \end{align*}$$

      Comme $10(t-3)^2\geqslant0$, on a $e(t)\leqslant90$, et ~e(3)=90~. **La plus grande distance est ~90~ cm, atteinte à l'instant ~3~.** Elle est plus petite que ~250~ cm : la bille ne quitte pas la planche.

      **Au maximum, la vitesse est nulle.** Sur le graphique, la tangente au point le plus haut ~S~ de la courbe est horizontale : son coefficient directeur est ~0~. Avant ce point, la vitesse est positive et ~e~ est croissante ; après, elle est négative et ~e~ est décroissante. En Première, on démontrera que le signe du nombre dérivé donne les variations d'une fonction.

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
