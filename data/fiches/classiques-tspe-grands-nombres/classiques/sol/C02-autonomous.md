On compte les issues dans un tableau à double entrée, puis on retrouve le résultat en multipliant des polynômes.

1. Les deux dés sont équilibrés et indépendants : les ~36~ cases du tableau sont équiprobables. Les faces du dé rouge sont en colonnes, celles du dé bleu en lignes :

   | bleu / rouge | $1$ | $2$ | $2$ | $3$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- | --- |
   | $1$ | $2$ | $3$ | $3$ | $4$ | $4$ | $5$ |
   | $3$ | $4$ | $5$ | $5$ | $6$ | $6$ | $7$ |
   | $4$ | $5$ | $6$ | $6$ | $7$ | $7$ | $8$ |
   | $5$ | $6$ | $7$ | $7$ | $8$ | $8$ | $9$ |
   | $6$ | $7$ | $8$ | $8$ | $9$ | $9$ | $10$ |
   | $8$ | $9$ | $10$ | $10$ | $11$ | $11$ | $12$ |

   On compte les cases qui donnent chaque somme :

   | somme | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
   | --- | --- | --- | --- | --- | --- | --- |
   | cases | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |

   | somme | $8$ | $9$ | $10$ | $11$ | $12$ |
   | --- | --- | --- | --- | --- | --- |
   | cases | $5$ | $4$ | $3$ | $2$ | $1$ |

   Avec deux dés ordinaires, on compte aussi ~36~ cases équiprobables, et exactement les mêmes nombres de cases pour chaque somme. **Les deux sommes ont donc la même loi.**

2. **Si le joueur n'annonce que la somme, on ne peut pas deviner**, même après un million de lancers : les deux sommes ont la même loi, donc les fréquences observées se rapprochent des mêmes probabilités.

   S'il annonce aussi les doubles, on compare leurs probabilités. Avec deux dés ordinaires, elle vaut $\dfrac{6}{36}=\dfrac{1}{6}$. Avec les dés de Sicherman, le double ~1~ s'obtient d'une façon, le double ~3~ de deux façons et le double ~4~ d'une façon ; les autres numéros ne sont pas sur les deux dés :

   $$\dfrac{1+2+1}{36}=\dfrac{4}{36}=\dfrac{1}{9}$$

   D'après la loi des grands nombres, la fréquence des doubles s'écarte très rarement de leur probabilité quand le nombre de lancers est grand. **Elle sera proche de $\dfrac{1}{6}\approx 0.167$ ou de $\dfrac{1}{9}\approx 0.111$ : on saura presque sûrement quelle paire est utilisée.**

3.
   a. En développant, on multiplie chaque terme $x^i$ d'une face rouge par chaque terme $x^j$ d'une face bleue. On obtient $x^{i+j}$ : l'exposant est la somme des deux numéros. Chaque couple de faces dont la somme est ~s~ apporte donc une fois $x^s$, et les autres couples n'en apportent pas. **Le coefficient de $x^s$ est le nombre de ces couples de faces.**
   b. Le dé bleu est codé par $b(x)=x+x^3+x^4+x^5+x^6+x^8$. On développe :

      $$\begin{align*} r(x)\times q(x) &= (x+2x^2+2x^3+x^4) \\ &-(x^2+2x^3+2x^4+x^5) \\ &+(x^3+2x^4+2x^5+x^6) \\ &= x+x^2+x^3+x^4+x^5+x^6 \\ &= d(x) \end{align*}$$

      $$\begin{align*} d(x)\times q(x) &= (x+x^2+x^3+x^4+x^5+x^6) \\ &-(x^2+x^3+x^4+x^5+x^6+x^7) \\ &+(x^3+x^4+x^5+x^6+x^7+x^8) \\ &= x+x^3+x^4+x^5+x^6+x^8 \\ &= b(x) \end{align*}$$

      On en déduit :

      $$\begin{align*} r(x)\times b(x) &= r(x)\times d(x)\times q(x) \\ &= d(x)\times r(x)\times q(x) \\ &= d(x)\times d(x) \end{align*}$$

      D'après la question 3) a), qui vaut aussi pour deux dés ordinaires, les coefficients de $d(x)\times d(x)$ comptent les façons d'obtenir chaque somme avec deux dés ordinaires. Ce sont les mêmes que ceux de $r(x)\times b(x)$. **Chaque somme s'obtient donc d'autant de façons, sur ~36~, avec les deux paires : elles ont la même loi.**
