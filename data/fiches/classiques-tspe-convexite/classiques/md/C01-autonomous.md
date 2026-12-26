Un train doit passer d'une voie rectiligne à une autre, parallèle à la première et distante de ~4~ m. Sur la figure, vue de dessus, les longueurs sont en mètres. La voie 1 est formée des points d'ordonnée ~0~ et d'abscisse ~x<=0~. La voie 2 est formée des points d'ordonnée ~4~ et d'abscisse ~x>=40~. Attention : les deux axes n'ont pas la même échelle.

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

1. Montrer qu'une seule fonction de la forme ~f(x)=a x^3+b x^2+c x+d~ convient, et la déterminer.
2. Étudier la convexité de cette fonction ~f~ et trouver le point d'inflexion ~I~ de sa courbe. Où la pente du raccord est-elle la plus forte, et combien vaut-elle ? Montrer que la courbe traverse sa tangente en ~I~.
3. À l'instant ~t~ (en s), l'abscisse du train est ~x=10t~ ; on néglige la différence entre ~x~ et la distance parcourue sur le raccord. Sa position latérale est donc $y(t)=f(10t)$, et son accélération latérale (en m/s²) est $y''(t)$. Calculer cette accélération à l'entrée et à la sortie du raccord. Pourquoi les voyageurs ressentent-ils une secousse à ces deux endroits ?
4. On remplace ~f~ par la fonction ~g~ définie sur $[0\,;40]$ par $g(x)=4\left(10s^3-15s^4+6s^5\right)$, où $s=\dfrac{x}{40}$. Montrer que ce raccord convient aussi et qu'il supprime la secousse. L'accélération latérale maximale, en valeur absolue, est-elle plus forte qu'avec ~f~ ?
