Une grosse goutte de pluie se détache d'un nuage, à ~1000~ mètres du sol, sans vitesse au départ. À l'instant ~t~, en secondes, on note ~v(t)~ sa vitesse, en m/s, et ~d(t)~ la distance parcourue, en mètres. Donc ~v(0)=0~, ~d(0)=0~ et $d'(t)=v(t)$. On mesure qu'une telle goutte arrive au sol à environ ~7~ m/s, soit ~25~ km/h. On compare trois modèles pour ~v~.


1. Sans l'air. La gravité fait augmenter la vitesse de ~9.8~ m/s chaque seconde : $v'(t)=9.8$.
   a. Déterminer ~v(t)~, puis ~d(t)~.
   b. À quel instant la goutte touche-t-elle le sol ? À quelle vitesse, en m/s puis en km/h ? Commenter.
2. Un premier modèle avec l'air. L'air freine la goutte proportionnellement à sa vitesse : $v'(t)=9.8-1.4v(t)$.
   a. Déterminer ~v(t)~ pour tout $t\geqslant0$.
   b. Déterminer le sens de variation de ~v~ et sa limite en $+\infty$. Cette limite s'appelle la vitesse limite.
   c. Déterminer ~d(t)~.
   d. À quel instant la goutte atteint-elle ~99~ % de la vitesse limite ? Quelle distance a-t-elle alors parcourue ? Arrondir au dixième.
3. Un second modèle avec l'air, plus fidèle pour une goutte de cette taille. L'air la freine proportionnellement au carré de sa vitesse : $v'(t)=9.8-0.2v(t)^2$. On admet que, pour tout $t\geqslant0$, on a $0\leqslant v(t)<7$.
   a. Quelle fonction constante et positive vérifie l'équation $y'=9.8-0.2y^2$ ? Comparer au premier modèle.
   b. On pose $u(t)=\dfrac{7-v(t)}{7+v(t)}$. Montrer que $u'(t)=-2.8u(t)$, puis déterminer ~u(t)~.
   c. En déduire que $v(t)=\dfrac{7(1-e^{-2.8t})}{1+e^{-2.8t}}$. Déterminer sa limite en $+\infty$.
   d. À quel instant la goutte atteint-elle ~99~ % de la vitesse limite ?
4. La distance dans le second modèle.
   a. Montrer que, pour tout $t\geqslant0$, $v(t)=7-\dfrac{14e^{-2.8t}}{1+e^{-2.8t}}$.
   b. On pose $w(t)=1+e^{-2.8t}$. Exprimer ~v(t)~ à l'aide de $\dfrac{w'(t)}{w(t)}$, puis en déduire ~d(t)~.
   c. Quelle distance la goutte a-t-elle parcourue à l'instant trouvé à la question 3) d) ?
5. Le nuage est deux fois plus haut. La goutte arrive-t-elle au sol plus vite ? Répondre pour chacun des trois modèles.
