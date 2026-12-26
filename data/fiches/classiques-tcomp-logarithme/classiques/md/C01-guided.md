En 1614, l'Écossais John Napier, Neper en français, publie une table de logarithmes. Elle remplace les longues multiplications des astronomes et des navigateurs par des additions. Comment est-ce possible ?

1. L'idée. Le tableau donne les premières puissances de ~2~. On dit que ~n~ est le **numéro** de ~2^n~.

   | Numéro $n$ | $2^n$ |
   | --- | --- |
   | $0$ | $1$ |
   | $1$ | $2$ |
   | $2$ | $4$ |
   | $3$ | $8$ |
   | $4$ | $16$ |
   | $5$ | $32$ |
   | $6$ | $64$ |
   | $7$ | $128$ |
   | $8$ | $256$ |
   | $9$ | $512$ |
   | $10$ | $1\,024$ |

   a. Lire les numéros de ~16~ et de ~64~, puis les additionner. Quel nombre a cette somme pour numéro ? Vérifier que c'est $16\times64$.
   b. Quelle propriété des puissances explique ce résultat ?
   c. Calculer de même $512\div32$, sans poser de division.
   d. Peut-on calculer $3\times5$ avec ce tableau ? Quel est son défaut ?
2. Une table plus serrée. On pose $t_0=1$ et, pour tout entier naturel ~n~, $t_{n+1}=1.001\,t_n$. Le numéro de $t_n$ est ~n~.
   a. Montrer que $t_{n+1}=t_n+\dfrac{t_n}{1\,000}$. Pourquoi ces termes sont-ils faciles à calculer à la main ? Exprimer $t_n$ en fonction de ~n~.
   b. À l'aide du logarithme népérien, montrer que ~694~ est le plus petit entier ~n~ tel que $t_n\geqslant2$.
   c. Voici un extrait de la table, arrondi à $10^{-5}$ près.

      | Numéro $n$ | $t_n$ |
      | --- | --- |
      | $693$ | $1.99901$ |
      | $694$ | $2.00101$ |
      | $1\,099$ | $2.99952$ |
      | $1\,100$ | $3.00252$ |
      | $1\,791$ | $5.99008$ |
      | $1\,792$ | $5.99607$ |
      | $1\,793$ | $6.00207$ |

      Quel est le numéro du terme le plus proche de ~2~ ? et du terme le plus proche de ~3~ ? Additionner ces deux numéros et lire le terme obtenu. Que retrouve-t-on, et avec quelle erreur ?
3. D'où vient $\ln$ ? Soit ~h>0~. On remplace la raison ~1.001~ par ~1+h~ : le terme de numéro ~n~ est $(1+h)^n$. Pour ~x>0~, on appelle encore numéro de ~x~ le nombre réel $R_h(x)=\dfrac{\ln(x)}{\ln(1+h)}$.
   a. Vérifier que le numéro de $(1+h)^n$ est bien ~n~. Montrer que $R_h(ab)=R_h(a)+R_h(b)$ pour ~a>0~ et ~b>0~.
   b. Plus la table est serrée, plus les numéros sont grands. Pour garder des valeurs commodes, on les multiplie par ~h~ : on pose $L_h(x)=h\,R_h(x)$. Calculer $L_h(2)$, à $10^{-4}$ près, pour ~h=0.1~, ~h=0.01~ et ~h=0.001~.
   c. Reconnaître dans $\dfrac{\ln(1+h)}{h}$ un taux de variation de la fonction $\ln$. En déduire la limite de ce quotient quand ~h~ tend vers ~0~, puis celles de $L_h(2)$ et de $L_h(x)$, pour ~x>0~. Interpréter.
4. Le logarithme de Neper. Celui que Neper a publié n'est pas $\ln$. Avec les notations d'aujourd'hui, c'est la fonction ~N~ définie sur $]0\,;10^7]$ par $N(x)=10^7\ln\left(\dfrac{10^7}{x}\right)$.
   a. Calculer $N(10^7)$. Étudier les variations de ~N~ et sa limite en ~0~.
   b. Calculer $N(1)$. A-t-on toujours $N(ab)=N(a)+N(b)$ ? Montrer que, pour ~a~ et ~b~ dans $]0\,;10^7]$, $N\left(\dfrac{ab}{10^7}\right)=N(a)+N(b)$.
   c. Soit ~a~, ~b~, ~c~ et ~d~ dans $]0\,;10^7]$. Montrer que $\dfrac{a}{b}=\dfrac{c}{d}$ si et seulement si $N(a)-N(b)=N(c)-N(d)$.
   d. En utilisant la tangente à la courbe de $\ln$ au point d'abscisse ~1~, montrer que $\ln(X)\leqslant X-1$ pour tout ~X>0~. En choisissant $X=\dfrac{9\,999\,999}{10^7}$, puis $X=\dfrac{10^7}{9\,999\,999}$, montrer que $1\leqslant N(9\,999\,999)\leqslant\dfrac{10^7}{9\,999\,999}$.
5. Se servir d'une table. On donne $\ln(2)\approx0.69315$, $\ln(3)\approx1.09861$ et $\ln(7)\approx1.94591$.
   a. Calculer une valeur approchée de $\ln(84)$ avec ces seules données. Pour connaître les logarithmes de tous les entiers, pourquoi suffit-il de calculer ceux des nombres premiers ?
   b. Exprimer $\ln(\sqrt{2})$ en fonction de $\ln(2)$ et en donner une valeur approchée. Une table indique $\ln(1.41)\approx0.34359$ et $\ln(1.42)\approx0.35066$. En déduire un encadrement de $\sqrt{2}$.
   c. Entre ces deux lignes de la table, on remplace la courbe de $\ln$ par la corde qui joint les deux points. Quelle valeur approchée de $\sqrt{2}$ obtient-on, à $10^{-4}$ près ? Par quelle opération la table remplace-t-elle une racine carrée ?
6. Y a-t-il d'autres fonctions qui changent les produits en sommes ? Soit ~f~ une fonction dérivable sur $]0\,;+\infty[$ telle que ~f(xy)=f(x)+f(y)~ pour tous ~x>0~ et ~y>0~.
   a. Montrer que ~f(1)=0~.
   b. On fixe ~y>0~. En dérivant de deux façons la fonction $x\mapsto f(xy)$, montrer que $y\,f'(xy)=f'(x)$. On pose ~k=f'(1)~. En déduire que $f'(y)=\dfrac{k}{y}$.
   c. On pose $g(x)=f(x)-k\ln(x)$ pour ~x>0~. Montrer que ~g~ est constante. En déduire ~f~, puis conclure.
