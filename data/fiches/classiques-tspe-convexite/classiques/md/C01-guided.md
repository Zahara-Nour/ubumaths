Un train roule sur une voie rectiligne. Il doit passer sur une autre voie, parallèle à la première et distante de ~4~ m. Sur la figure, vue de dessus, les longueurs sont en mètres. La voie 1 est formée des points d'ordonnée ~0~ et d'abscisse ~x<=0~. La voie 2 est formée des points d'ordonnée ~4~ et d'abscisse ~x>=40~. Attention : les deux axes n'ont pas la même échelle.

```courbe
x: -20 ; 60
y: -1 ; 5
grille: 10 ; 1
u(x) = 0 sur [-20 ; 0]   bleu
w(x) = 4 sur [40 ; 60]   bleu
taille: grande
description: La voie 1 est horizontale, à l'ordonnée 0, et s'arrête à l'abscisse 0. La voie 2 est horizontale, à l'ordonnée 4, et commence à l'abscisse 40. Rien n'est tracé entre les deux. Les deux axes n'ont pas la même échelle.
```

On relie les deux voies par la courbe d'une fonction ~f~ définie et dérivable sur $[0\,;40]$. Le tracé complet ne doit présenter ni cassure, ni angle.

1. Un raccord de degré ~3~. On cherche ~f~ sous la forme ~f(x)=a x^3+b x^2+c x+d~.
   a. Expliquer pourquoi on impose ~f(0)=0~, ~f(40)=4~, ~f'(0)=0~ et ~f'(40)=0~.
   b. Montrer que ~c=0~, que ~d=0~, puis que ~1600a+40b=0.1~ et ~60a+b=0~.
   c. En déduire que, pour tout ~x~ de $[0\,;40]$, $f(x)=\dfrac{x^2(60-x)}{8000}$.
2. L'allure du raccord.
   a. Calculer ~f'(x)~, puis montrer que ~f~ est croissante sur $[0\,;40]$.
   b. Calculer ~f''(x)~. Étudier la convexité de ~f~ et montrer que sa courbe a un unique point d'inflexion ~I~, dont on donnera les coordonnées.
   c. En quel point la pente du raccord est-elle la plus forte ? Donner cette pente en pourcentage.
   d. Déterminer une équation de la tangente en ~I~. Montrer que, pour tout ~x~ de $[0\,;40]$, $f(x)-(0.15x-1)=-\dfrac{(x-20)^3}{8000}$. Que peut-on en déduire ? Tracer les deux voies, la tangente en ~I~ et le raccord.
3. Le confort des voyageurs. Le train avance de sorte qu'à l'instant ~t~ (en s), son abscisse est ~x=v t~, où ~v~ est une constante (en m/s). On néglige la différence entre ~x~ et la distance parcourue sur le raccord. Sa position latérale est $y(t)=f(vt)$ ; son accélération latérale est $y''(t)$.
   a. Exprimer $y'(t)$, puis $y''(t)$, à l'aide de ~v~ et des dérivées de ~f~.
   b. On prend ~v=10~. Calculer l'accélération latérale à l'entrée du raccord (~x=0~), puis à la sortie (~x=40~). Que vaut-elle sur les voies 1 et 2 ? Que ressentent les voyageurs ?
   c. On remplace la longueur ~40~ par une longueur ~L>0~. Le raccord devient la courbe de la fonction définie sur $[0\,;L]$ par $f_L(x)=\dfrac{12x^2}{L^2}-\dfrac{8x^3}{L^3}$. Vérifier que ce raccord ne présente ni cassure, ni angle.
   d. Montrer que la plus grande valeur de $\left|f_L''(x)\right|$ sur $[0\,;L]$ est $\dfrac{24}{L^2}$. Toujours avec ~v=10~, quelle longueur ~L~, arrondie au mètre supérieur, faut-il pour que l'accélération latérale ne dépasse jamais ~1~ m/s² en valeur absolue ?
4. Supprimer la secousse. On revient à la longueur ~40~. On remplace ~f~ par la fonction ~g~ définie sur $[0\,;40]$ par $g(x)=4\left(10s^3-15s^4+6s^5\right)$, où $s=\dfrac{x}{40}$.
   a. Montrer que $g'(x)=3s^2(1-s)^2$, puis que ~g~ vérifie les quatre conditions de la question 1) a).
   b. Montrer que $g''(x)=\dfrac{3}{20}s(1-s)(1-2s)$. La secousse a-t-elle disparu ? Où se trouve le point d'inflexion de la courbe de ~g~ ?
   c. Étudier sur $[0\,;1]$ les variations de la fonction ~q~ définie par ~q(s)=s-3s^2+2s^3~. En déduire la plus grande valeur de $\left|g''(x)\right|$ sur $[0\,;40]$. La comparer à celle de $\left|f''(x)\right|$ et conclure.
