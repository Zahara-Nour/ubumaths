En 1978, George Sicherman invente deux dés curieux. Ils sont équilibrés et ont six faces :

| dé | faces |
| --- | --- |
| rouge | $1$ ; $2$ ; $2$ ; $3$ ; $3$ ; $4$ |
| bleu | $1$ ; $3$ ; $4$ ; $5$ ; $6$ ; $8$ |

On lance ces deux dés ensemble, de façon indépendante. Un dé **ordinaire** est équilibré et porte les numéros de ~1~ à ~6~.

1. Montrer que la somme des deux dés de Sicherman a la même loi que la somme de deux dés ordinaires.
2. Derrière un écran, un joueur lance un très grand nombre de fois la même paire de dés : deux dés ordinaires, ou bien les deux dés de Sicherman. Peut-on deviner quelle paire il utilise s'il n'annonce que la somme, à chaque lancer ? Et s'il dit aussi, à chaque lancer, si les deux numéros sont égaux ?
3. On code un dé par une fonction polynôme : on additionne les $x^k$, où ~k~ est le numéro de chacune des six faces. Un dé ordinaire est codé par $d(x)=x+x^2+x^3+x^4+x^5+x^6$, le dé rouge par $r(x)=x+2x^2+2x^3+x^4$. On note ~b(x)~ le code du dé bleu et on pose $q(x)=1-x+x^2$.
   a. Expliquer pourquoi, quand on développe $r(x)\times b(x)$, le coefficient de $x^s$ est le nombre de façons d'obtenir la somme ~s~ avec les deux dés de Sicherman.
   b. Montrer que $d(x)=r(x)\times q(x)$ et que $b(x)=d(x)\times q(x)$. Retrouver ainsi le résultat de la question 1), sans tableau.
