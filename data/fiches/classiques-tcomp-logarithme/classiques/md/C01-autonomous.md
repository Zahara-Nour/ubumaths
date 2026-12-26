En 1614, l'Écossais John Napier, Neper en français, publie une table de logarithmes. Elle remplace les longues multiplications des astronomes et des navigateurs par des additions. Comment est-ce possible ?

On construit une table de nombres : $t_0=1$ et, pour tout entier naturel ~n~, $t_{n+1}=1.001\,t_n$. On dit que ~n~ est le **numéro** de $t_n$. En voici un extrait, arrondi à $10^{-5}$ près.

| Numéro $n$ | $t_n$ |
| --- | --- |
| $693$ | $1.99901$ |
| $694$ | $2.00101$ |
| $1\,099$ | $2.99952$ |
| $1\,100$ | $3.00252$ |
| $1\,791$ | $5.99008$ |
| $1\,792$ | $5.99607$ |
| $1\,793$ | $6.00207$ |

1. Montrer que $t_{n+1}=t_n+\dfrac{t_n}{1\,000}$ et dire pourquoi ces termes sont faciles à calculer à la main. Exprimer $t_n$ en fonction de ~n~. Quels sont les numéros des termes les plus proches de ~2~ et de ~3~ ? Retrouver, à peu près, le produit $2\times3$ en additionnant deux numéros. Expliquer pourquoi la méthode marche et donner l'erreur commise.
2. Soit ~h>0~. On remplace la raison ~1.001~ par ~1+h~ : le terme de numéro ~n~ est $(1+h)^n$. Pour ~x>0~, on appelle encore numéro de ~x~ le nombre réel $R_h(x)=\dfrac{\ln(x)}{\ln(1+h)}$. Pour garder des valeurs commodes, on le multiplie par ~h~ : on pose $L_h(x)=h\,R_h(x)$. Montrer que $L_h(ab)=L_h(a)+L_h(b)$ pour ~a>0~ et ~b>0~. Calculer $L_h(2)$, à $10^{-4}$ près, pour ~h=0.1~, ~h=0.01~ et ~h=0.001~. Déterminer la limite de $L_h(x)$ quand ~h~ tend vers ~0~, et l'interpréter.
3. Le logarithme publié par Neper n'est pas $\ln$. Avec les notations d'aujourd'hui, c'est la fonction ~N~ définie sur $]0\,;10^7]$ par $N(x)=10^7\ln\left(\dfrac{10^7}{x}\right)$.
   a. Étudier les variations de ~N~, sa limite en ~0~ et sa valeur en $10^7$.
   b. Soit ~a~, ~b~, ~c~ et ~d~ dans $]0\,;10^7]$. Montrer que $\dfrac{a}{b}=\dfrac{c}{d}$ si et seulement si $N(a)-N(b)=N(c)-N(d)$.
   c. Montrer que $\ln(X)\leqslant X-1$ pour tout ~X>0~. En déduire que $1\leqslant N(9\,999\,999)\leqslant\dfrac{10^7}{9\,999\,999}$.
4. On donne $\ln(2)\approx0.69315$, et une table indique $\ln(1.41)\approx0.34359$ et $\ln(1.42)\approx0.35066$. Sans utiliser de racine carrée à la calculatrice, donner un encadrement de $\sqrt{2}$. Puis, en remplaçant entre ces deux lignes la courbe de $\ln$ par une corde, donner une valeur approchée de $\sqrt{2}$ à $10^{-4}$ près.
5. Déterminer toutes les fonctions ~f~ dérivables sur $]0\,;+\infty[$ telles que ~f(xy)=f(x)+f(y)~ pour tous ~x>0~ et ~y>0~. On pourra fixer ~y~ et dériver la fonction $x\mapsto f(xy)$. Conclure.
