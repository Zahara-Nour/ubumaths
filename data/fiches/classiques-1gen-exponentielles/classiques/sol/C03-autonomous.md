L'idée : sur des durées égales, la caféine est toujours multipliée par le même nombre. C'est une décroissance exponentielle.

1. On fait apparaître une puissance ~t~, avec la propriété $\left(a^x\right)^y=a^{xy}$ :

   $$Q(t)=100\times0.5^{t/4}=100\times\left(0.5^{1/4}\right)^t$$

   Chaque heure, la quantité est donc multipliée par $0.5^{1/4}\approx0.841$. Or ~1-0.841=0.159~. **Chaque heure, environ ~15.9~ % de la caféine restante est éliminée.**

   Diviser ~50~ % par ~4~, c'est faire comme si le corps éliminait chaque heure la même quantité, ~12.5~ % de la quantité **de départ**. **Or il élimine chaque heure ~15.9~ % de ce qui reste**, et il en reste de moins en moins. Des baisses successives ne s'additionnent pas.

2.
   a. Comme ~0<0.5<1~, la fonction ~Q~ est décroissante. On cherche deux valeurs de ~t~ qui encadrent le passage :

      $$\begin{align*} Q(6.9) &\approx 30.25 \\ Q(7) &\approx 29.73 \end{align*}$$

      **Nina passe sous ~30~ mg entre ~6.9~ et ~7~ heures après son café, donc un peu avant 23 h.**

   b. Il lui faut environ ~7~ heures pour passer sous ~30~ mg. **Pour bien dormir dès 22 h, elle aurait dû boire son café à 15 h au plus tard.**

3. Dans ~Q(t)~, le nombre ~4~ est la demi-vie de Nina. On le remplace par ~2~ pour Paul et par ~8~ pour Rose :

   $$\begin{align*} P(t) &= 100\times0.5^{t/2} \\ R(t) &= 100\times0.5^{t/8} \end{align*}$$

   À 22 h, ~t=6~ :

   $$\begin{align*} P(6) &= 100\times0.5^3=12.5 \\ Q(6) &= 100\times0.5^{1.5}\approx35.4 \\ R(6) &= 100\times0.5^{0.75}\approx59.5 \end{align*}$$

   **À 22 h, il reste ~12.5~ mg à Paul, environ ~35.4~ mg à Nina et environ ~59.5~ mg à Rose.** Il reste à Rose presque ~5~ fois plus de caféine qu'à Paul. Le même café n'a pas la même durée d'effet pour tout le monde.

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

4.
   a. Entre deux cafés, il s'écoule une demi-vie : la quantité est divisée par ~2~. Puis le nouveau café ajoute ~100~ mg.

      $$\begin{align*} 100\div2+100 &= 150 \\ 150\div2+100 &= 175 \\ 175\div2+100 &= 187.5 \\ 187.5\div2+100 &= 193.75 \end{align*}$$

      **Juste après les cinq premiers cafés, Nina a ~100~, ~150~, ~175~, ~187.5~, puis ~193.75~ mg de caféine dans le corps.**

   b. Juste après un café, la quantité est ~200-d~. Elle est divisée par ~2~, puis on ajoute ~100~ :

      $$\begin{align*} \dfrac{200-d}{2}+100 &= 100-\dfrac{d}{2}+100 \\ &= 200-\dfrac{d}{2} \end{align*}$$

      **Juste après le café suivant, il manque donc $\dfrac{d}{2}$ mg.** L'écart à ~200~ mg est divisé par ~2~ à chaque café.

      Après le premier café, il manque ~100~ mg. Puis il manque ~50~ mg, ~25~ mg, ~12.5~ mg, et ainsi de suite. La moitié d'un nombre positif est encore un nombre positif : il manque toujours quelque chose. **La quantité se rapproche de ~200~ mg, mais elle ne l'atteint jamais.**
