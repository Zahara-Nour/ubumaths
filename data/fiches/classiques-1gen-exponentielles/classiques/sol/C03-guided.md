L'idée : sur des durées égales, la caféine est toujours multipliée par le même nombre. C'est une décroissance exponentielle.

1.
   a. De 16 h à 20 h, il s'écoule une demi-vie : la quantité est divisée par ~2~. Puis elle est divisée par ~2~ toutes les ~4~ heures. **Il reste ~50~ mg à 20 h, ~25~ mg à minuit et ~12.5~ mg à 4 h du matin.**
   b. La deuxième demi-vie n'élimine pas ~50~ mg : elle élimine la moitié de ce qui **reste**, donc ~25~ mg. **Au bout de deux demi-vies, il reste encore ~25~ mg**, le quart de la quantité de départ.
   c. À chaque demi-vie, la quantité est multipliée par ~0.5~ : ~u(n+1)=0.5*u(n)~. **La suite ~u~ est géométrique, de raison ~0.5~ et de premier terme ~u(0)=100~.** Donc :

      $$u(n)=100\times0.5^n$$

      Dans ce modèle, ~u(n)~ est toujours un nombre strictement positif : il reste toujours un peu de caféine.

2.
   a. On remplace ~t~ par ~2~ :

      $$Q(2)=100\times0.5^{2/4}=100\times0.5^{0.5}\approx70.7$$

      **À 18 h, il reste environ ~70.7~ mg. Nina se trompe.** Prendre le milieu, c'est supposer que la baisse est régulière, comme pour une fonction affine. Or la caféine baisse plus vite au début.

   b. Comme $\dfrac{t}{4}=\dfrac{1}{4}\times t$, on utilise la propriété $\left(a^x\right)^y=a^{xy}$ :

      $$Q(t)=100\times0.5^{t/4}=100\times\left(0.5^{1/4}\right)^t$$

      Chaque heure, la quantité est donc multipliée par $0.5^{1/4}\approx0.841$. Or ~1-0.841=0.159~. **Chaque heure, environ ~15.9~ % de la caféine restante est éliminée.** Ce taux est constant : la décroissance est bien exponentielle.

   c. Tom divise ~50~ par ~4~. Il fait comme si le corps éliminait chaque heure ~12.5~ % de la quantité **de départ**. **Or le corps élimine chaque heure ~15.9~ % de ce qui reste**, et il en reste de moins en moins. Des baisses successives ne s'additionnent pas.

3.
   a. On obtient :

      | $t$ | $0$ | $2$ | $4$ | $6$ | $8$ | $12$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | $Q(t)$ | $100$ | $70.7$ | $50$ | $35.4$ | $25$ | $12.5$ |

      ```courbe
      x: 0 ; 13
      y: 0 ; 110
      grille: 1 ; 10
      axes: x = durée depuis 16 h (h) ; y = caféine (mg)
      Q(x) = 100*0.5^(x/4) sur [0 ; 12]   bleu   nom=Q
      points: A(0 ; Q(0)), B(2 ; Q(2)), C(4 ; Q(4)), D(6 ; Q(6)), E(8 ; Q(8)), F(12 ; Q(12))
      taille: moyenne
      description: La courbe de Q descend de moins en moins vite. Elle passe par les six points du tableau, de 100 mg au départ à 12.5 mg au bout de 12 heures.
      ```

   b. De 16 h à 22 h, il y a ~6~ heures. D'après le tableau, il reste environ ~35.4~ mg. Or ~35.4>30~. **Nina a encore trop de caféine pour bien dormir à 22 h.**
   c. Comme ~0<0.5<1~, la fonction ~Q~ est décroissante. On sait que ~Q(6)>30~ et ~Q(8)<30~. On essaie entre les deux :

      $$\begin{align*} Q(6.9) &\approx 30.25 \\ Q(7) &\approx 29.73 \end{align*}$$

      **Nina passe sous ~30~ mg entre ~6.9~ et ~7~ heures après son café, donc un peu avant 23 h.**

      Il lui faut donc environ ~7~ heures. **Pour bien dormir dès 22 h, elle aurait dû boire son café à 15 h au plus tard.**

4.
   a. Entre deux cafés, il s'écoule ~4~ heures : la quantité est divisée par ~2~. Puis le nouveau café ajoute ~100~ mg.

      - Juste après le café de 8 h : ~100~ mg.
      - Juste après celui de 12 h : ~50+100=150~ mg.
      - Juste après celui de 16 h : ~75+100=175~ mg.

      **Nina a donc ~100~ mg, puis ~150~ mg, puis ~175~ mg de caféine dans le corps.**

   b. À 16 h, elle part de ~175~ mg au lieu de ~100~ mg. À 22 h, ~6~ heures ont passé, et $6\div4=1.5$ :

      $$175\times0.5^{1.5}\approx61.9$$

      **À 22 h, il lui reste environ ~61.9~ mg de caféine.**

   c. À 22 h, le café de 8 h date de ~14~ heures, celui de 12 h de ~10~ heures et celui de 16 h de ~6~ heures. On divise chaque durée par ~4~ :

      $$\begin{align*} 100\times0.5^{3.5} &\approx 8.8 \\ 100\times0.5^{2.5} &\approx 17.7 \\ 100\times0.5^{1.5} &\approx 35.4 \end{align*}$$

      On ajoute : ~8.8+17.7+35.4=61.9~. **On retrouve bien ~61.9~ mg.**

5.
   a. Dans ~Q(t)~, le nombre ~4~ est la demi-vie de Nina. On le remplace par ~2~ pour Paul et par ~8~ pour Rose :

      $$\begin{align*} P(t) &= 100\times0.5^{t/2} \\ R(t) &= 100\times0.5^{t/8} \end{align*}$$

   b. À 22 h, ~t=6~ :

      $$\begin{align*} P(6) &= 100\times0.5^3=12.5 \\ R(6) &= 100\times0.5^{0.75}\approx59.5 \end{align*}$$

      **À 22 h, il reste ~12.5~ mg à Paul et environ ~59.5~ mg à Rose.**

      ```courbe
      x: 0 ; 18
      y: 0 ; 110
      grille: 2 ; 10
      axes: x = durée depuis 16 h (h) ; y = caféine (mg)
      R(x) = 100*0.5^(x/8) sur [0 ; 12]   violet pointillé   nom=R
      Q(x) = 100*0.5^(x/4) sur [0 ; 12]   bleu   nom=Q
      P(x) = 100*0.5^(x/2) sur [0 ; 12]   orange   nom=P
      taille: moyenne
      description: Trois courbes qui descendent à partir de 100 mg. Celle de Paul, P, descend le plus vite. Celle de Nina, Q, est au milieu. Celle de Rose, R, en pointillé, descend le plus lentement.
      ```

   c. **Avec un seul café, Rose a ~59.5~ mg de caféine à 22 h, presque autant que Nina avec trois cafés (~61.9~ mg).** Le même café n'a donc pas la même durée d'effet pour tout le monde : tout dépend de la demi-vie.
