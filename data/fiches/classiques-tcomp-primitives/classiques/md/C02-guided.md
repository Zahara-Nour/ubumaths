En 1638, dans ses *Discours*, Galilée décrit la chute des corps : en des durées égales, la vitesse augmente de quantités égales. Il avait d'abord cru que la vitesse était proportionnelle à la distance parcourue, puis il y a renoncé. Nous disposons d'un outil qu'il n'avait pas : les primitives.

Les durées sont en secondes (s), les distances en mètres (m), les vitesses en m/s et les accélérations en m/s².

- La vitesse est la dérivée de la distance parcourue.
- L'accélération est la dérivée de la vitesse. Une accélération de ~2~ m/s² signifie que la vitesse augmente de ~2~ m/s chaque seconde ; si l'accélération est négative, la vitesse diminue.
- Pour convertir : ~1~ m/s vaut ~3.6~ km/h.

On néglige l'effet de l'air. Une pierre qui tombe a alors une accélération constante de ~9.8~ m/s².

1. La bonne loi. On lâche une pierre sans élan à l'instant ~t=0~. On note ~v(t)~ sa vitesse et ~d(t)~ la distance qu'elle a parcourue. On a donc ~v(0)=0~ et ~d(0)=0~.
   a. Écrire l'égalité que vérifie $v'(t)$, puis déterminer ~v(t)~.
   b. En déduire ~d(t)~.
   c. À chaque étape, une seule condition initiale a suffi pour trouver la fonction. Quelle propriété des primitives l'explique ?
   d. Règle de Galilée. Montrer que, pour toute durée ~T>0~, $d(T)=T\times\dfrac{v(T)}{2}$. Interpréter cette égalité à l'aide d'un corps qui irait toujours à la même vitesse. Calculer ~v(3)~ et ~d(3)~.
2. La fausse piste. On suppose maintenant que la vitesse est proportionnelle à la distance parcourue. On note ~f(t)~ la distance que la pierre parcourrait selon cette loi : $f'(t)=k\,f(t)$, où ~k~ est un réel strictement positif.
   a. Déterminer toutes les fonctions ~f~ définies sur $[0\,;+\infty[$ qui vérifient cette équation différentielle.
   b. On lâche la pierre à ~t=0~, donc ~f(0)=0~. Que vaut ~f(t)~ ? Que ferait la pierre ?
   c. On aide la pierre : elle a déjà parcouru ~1~ cm à ~t=0~, donc ~f(0)=0.01~. On prend ~k=2~. Au bout de combien de temps a-t-elle parcouru ~1~ m ? Combien de temps lui faut-il ensuite pour passer de ~1~ m à ~100~ m ?
   d. Avec la loi de la question 1), combien de temps une pierre met-elle pour parcourir ~1~ m ? Conclure.
3. La pierre lancée. Du bord d'une falaise, à ~29.4~ m au-dessus de la mer, on lance une pierre à la verticale. On note ~z(t)~ sa hauteur au-dessus de la mer et ~w(t)~ sa vitesse, positive quand la pierre monte et négative quand elle descend. On a $z'(t)=w(t)$ et $w'(t)=-9.8$ jusqu'à l'arrivée dans la mer.
   a. On lance la pierre vers le haut à ~24.5~ m/s, donc ~w(0)=24.5~. Déterminer ~w(t)~, puis ~z(t)~.
   b. À quel instant la pierre est-elle au plus haut ? À quelle hauteur ?
   c. À quel instant arrive-t-elle dans la mer ? On pourra mettre ~-4.9~ en facteur dans ~z(t)~. Quelle est alors sa vitesse, en m/s puis en km/h ?
   d. On pose $Q(t)=w(t)^2+19.6\,z(t)$. En utilisant seulement $w'(t)=-9.8$ et $z'(t)=w(t)$, montrer que la fonction ~Q~ est constante. Calculer cette constante à l'instant ~0~ et retrouver la vitesse d'arrivée.
   e. On lance maintenant la pierre vers le bas à ~24.5~ m/s, donc ~w(0)=-24.5~. Sans calculer ~z(t)~, trouver sa vitesse d'arrivée dans la mer. Combien de temps la chute dure-t-elle ?
4. Freiner. Une voiture roule à la vitesse ~u_0~, en m/s. À ~t=0~, elle commence à freiner avec une accélération constante de ~-7~ m/s². On note ~u(t)~ sa vitesse et ~p(t)~ la distance parcourue depuis le début du freinage, jusqu'à l'arrêt.
   a. Déterminer ~u(t)~, puis ~p(t)~, en fonction de ~t~ et de ~u_0~.
   b. Exprimer en fonction de ~u_0~ la durée du freinage, puis la distance de freinage. Calculer ces deux nombres pour ~u_0=14~, puis pour ~u_0=28~. Que devient la distance de freinage quand la vitesse double ?
   c. Montrer que $u(t)^2+14\,p(t)$ est constant pendant le freinage. Que vaut cette constante ?
   d. Deux voitures commencent à freiner au même endroit, l'une à ~14~ m/s, l'autre à ~20~ m/s. Quelle est la vitesse de la seconde, en km/h, à l'endroit où la première s'arrête ? Commenter.
5. Une accélération qui faiblit. Une voiture à l'arrêt démarre à ~t=0~. On note ~g(t)~ sa vitesse et ~h(t)~ la distance parcourue. Son accélération diminue avec le temps : $g'(t)=6\,e^{-0.2t}$.
   a. Déterminer ~g(t)~, puis ~h(t)~, pour ~t>=0~.
   b. Étudier le sens de variation de ~g~ et sa limite en $+\infty$. Interpréter. La vitesse limite est-elle atteinte ?
   c. Calculer la vitesse et la distance parcourue au bout de ~10~ s. Que vaudraient-elles si l'accélération restait égale à ~6~ m/s² ?
   d. Au bout de combien de temps la voiture atteint-elle ~90~ % de sa vitesse limite ?
   e. Montrer que ~g~ est solution de l'équation différentielle $y'=-0.2y+6$, où l'inconnue ~y~ est une fonction de la variable ~t~. Quelle est la solution constante de cette équation ? Que représente-t-elle pour la voiture ? Comment l'accélération dépend-elle de la vitesse ?
