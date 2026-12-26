On compte les issues, puis on code chaque dé par un polynôme : multiplier deux polynômes revient à additionner deux dés.

1.
   a. Les faces du dé rouge sont en colonnes, celles du dé bleu en lignes :

      | bleu / rouge | $1$ | $2$ | $2$ | $3$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | $1$ | $2$ | $3$ | $3$ | $4$ | $4$ | $5$ |
      | $3$ | $4$ | $5$ | $5$ | $6$ | $6$ | $7$ |
      | $4$ | $5$ | $6$ | $6$ | $7$ | $7$ | $8$ |
      | $5$ | $6$ | $7$ | $7$ | $8$ | $8$ | $9$ |
      | $6$ | $7$ | $8$ | $8$ | $9$ | $9$ | $10$ |
      | $8$ | $9$ | $10$ | $10$ | $11$ | $11$ | $12$ |

      Les ~36~ cases sont équiprobables. On compte celles qui donnent chaque somme :

      | somme | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | cases | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |

      | somme | $8$ | $9$ | $10$ | $11$ | $12$ |
      | --- | --- | --- | --- | --- | --- |
      | cases | $5$ | $4$ | $3$ | $2$ | $1$ |

      **On divise ces nombres par ~36~ pour obtenir la loi de ~R+B~.** Par exemple, $P(R+B=7)=\dfrac{6}{36}=\dfrac{1}{6}$.
   b. Avec deux dés ordinaires, il y a aussi ~36~ cases équiprobables, et on trouve les mêmes nombres : une seule case pour ~2~, deux pour ~3~, et ainsi de suite jusqu'à six pour ~7~, puis de moins en moins jusqu'à une pour ~12~. **Les deux sommes ont la même loi.**

2.
   a. Les six faces d'un dé sont équiprobables :

      $$\begin{align*} E(R) &= \dfrac{1+2+2+3+3+4}{6}=\dfrac{5}{2} \\ E(B) &= \dfrac{1+3+4+5+6+8}{6}=\dfrac{9}{2} \end{align*}$$

      On utilise ensuite la formule de König-Huygens :

      $$\begin{align*} V(R) &= \dfrac{1+4+4+9+9+16}{6}-\left(\dfrac{5}{2}\right)^2 \\ &= \dfrac{43}{6}-\dfrac{25}{4} \\ &= \dfrac{11}{12} \end{align*}$$

      $$\begin{align*} V(B) &= \dfrac{1+9+16+25+36+64}{6}-\left(\dfrac{9}{2}\right)^2 \\ &= \dfrac{151}{6}-\dfrac{81}{4} \\ &= \dfrac{59}{12} \end{align*}$$

   b. Par linéarité de l'espérance, $E(R+B)=\dfrac{5}{2}+\dfrac{9}{2}=7$. Les deux dés sont lancés de façon indépendante, donc on peut additionner les variances :

      $$V(R+B)=\dfrac{11}{12}+\dfrac{59}{12}=\dfrac{70}{12}=\dfrac{35}{6}$$

      Pour un dé ordinaire, l'espérance vaut $\dfrac{21}{6}=\dfrac{7}{2}$ et la variance vaut $\dfrac{91}{6}-\dfrac{49}{4}=\dfrac{35}{12}$. Avec deux dés ordinaires indépendants, on trouve donc $2\times\dfrac{7}{2}=7$ et $2\times\dfrac{35}{12}=\dfrac{35}{6}$. **Ce sont bien les mêmes valeurs.**
   c. **Non : deux lois différentes peuvent avoir la même espérance et la même variance.** Par exemple, une variable qui vaut ~-1~ ou ~1~, avec la probabilité $\dfrac{1}{2}$ chacun, a pour espérance ~0~ et pour variance ~1~. Une variable qui vaut ~-2~, ~0~ ou ~2~, avec les probabilités $\dfrac{1}{8}$, $\dfrac{3}{4}$ et $\dfrac{1}{8}$, a aussi pour espérance ~0~ et pour variance $\dfrac{4}{8}+\dfrac{4}{8}=1$. C'est le tableau de la question 1) a) qui prouve l'égalité des lois.

3.
   a. **Non, c'est impossible.** Les deux sommes ont la même loi : les fréquences observées se rapprochent des mêmes probabilités, quelle que soit la paire. Même un million de lancers n'apprend rien.
   b. Avec deux dés ordinaires, ~6~ cases sur ~36~ donnent un double : la probabilité est $\dfrac{6}{36}=\dfrac{1}{6}$.

      Avec les dés de Sicherman, seuls les numéros ~1~, ~3~ et ~4~ sont sur les deux dés. Le double ~1~ s'obtient d'une seule façon, le double ~3~ de deux façons, car le dé rouge a deux faces ~3~, et le double ~4~ d'une seule façon :

      $$\dfrac{1+2+1}{36}=\dfrac{4}{36}=\dfrac{1}{9}$$

      **La probabilité d'un double est $\dfrac{1}{6}$ avec les dés ordinaires, et $\dfrac{1}{9}$ avec les dés de Sicherman.**
   c. **Oui, après un grand nombre de lancers.** D'après la loi des grands nombres, la fréquence des doubles s'écarte très rarement de leur probabilité quand le nombre de lancers est grand. Elle sera donc proche de $\dfrac{1}{6}\approx 0.167$ ou de $\dfrac{1}{9}\approx 0.111$, et on saura presque sûrement laquelle des deux paires est utilisée.

4.
   a. Le dé rouge a une face ~1~, deux faces ~2~, deux faces ~3~ et une face ~4~, donc $r(x)=x+2x^2+2x^3+x^4$. Le dé bleu a une seule face de chaque numéro : **$b(x)=x+x^3+x^4+x^5+x^6+x^8$**.
   b. En développant, on multiplie chaque terme $x^i$ d'une face rouge par chaque terme $x^j$ d'une face bleue. On obtient $x^i\times x^j=x^{i+j}$ : l'exposant est la somme des deux numéros. Chaque couple de faces dont la somme est ~5~ donne donc un terme $x^5$, et les autres couples n'en donnent pas. **Le coefficient de $x^5$ compte ces couples de faces.**

      Ici, on trouve $x\times x^4$ une fois, $2x^2\times x^3$ et $x^4\times x$ une fois : le coefficient vaut ~1+2+1=4~, comme dans la question 1) a).
   c. On développe les deux produits :

      $$\begin{align*} r(x)\times q(x) &= (x+2x^2+2x^3+x^4) \\ &-(x^2+2x^3+2x^4+x^5) \\ &+(x^3+2x^4+2x^5+x^6) \\ &= x+x^2+x^3+x^4+x^5+x^6 \end{align*}$$

      $$\begin{align*} d(x)\times q(x) &= (x+x^2+x^3+x^4+x^5+x^6) \\ &-(x^2+x^3+x^4+x^5+x^6+x^7) \\ &+(x^3+x^4+x^5+x^6+x^7+x^8) \\ &= x+x^3+x^4+x^5+x^6+x^8 \end{align*}$$

      **On reconnaît bien ~d(x)~, puis ~b(x)~.**
   d. On remplace ~b(x)~, puis on regroupe :

      $$\begin{align*} r(x)\times b(x) &= r(x)\times d(x)\times q(x) \\ &= d(x)\times r(x)\times q(x) \\ &= d(x)\times d(x) \end{align*}$$

      Le raisonnement de la question 4) b) vaut pour toutes les sommes et pour tous les dés. Le coefficient de $x^s$ dans $r(x)\times b(x)$ est le nombre de façons d'obtenir la somme ~s~ avec les dés de Sicherman ; dans $d(x)\times d(x)$, c'est le nombre de façons de l'obtenir avec deux dés ordinaires. **Ces nombres sont égaux, donc les deux sommes ont la même loi.** Pour fabriquer ses dés, il suffit de déplacer un facteur ~q(x)~ d'un dé ordinaire vers l'autre.

5.
   a. Avec deux dés ordinaires, une seule issue sur ~36~ donne la somme ~2~. Il doit en être de même ici. Les numéros sont supérieurs ou égaux à ~1~, donc la somme ~2~ ne s'obtient que par ~1+1~. Le nombre de façons est le produit du nombre de faces ~1~ du premier dé par celui du second. Ce produit vaut ~1~, donc les deux nombres aussi : **chaque dé a exactement une face ~1~.**
   b. La plus grande somme possible s'obtient quand chaque dé montre son plus grand numéro. Cette plus grande somme est ~12~, et une seule issue la donne. **Donc la somme des deux plus grands numéros est ~12~, et chacun n'apparaît que sur une face**, pour la même raison qu'à la question précédente.
   c. Si le plus grand numéro du premier dé est `m`, celui du second est `12 - m`. On appelle premier dé celui dont le plus grand numéro est le plus petit : il suffit d'essayer `m` jusqu'à `6`. On compare les ~36~ sommes, rangées dans l'ordre croissant, avec celles de deux dés ordinaires :

      ```python
      import itertools as it

      choix = it.combinations_with_replacement

      def des(m):
          liste = []
          for c in choix(range(2, m), 4):
              liste.append([1] + list(c) + [m])
          return liste

      def sommes(u, v):
          s = [a + b for a in u for b in v]
          return sorted(s)

      ordinaire = [1, 2, 3, 4, 5, 6]
      cible = sommes(ordinaire, ordinaire)
      for m in range(2, 7):
          for u in des(m):
              for v in des(12 - m):
                  if sommes(u, v) == cible:
                      print(u, v)
      ```

      Le programme affiche deux lignes : `[1, 2, 2, 3, 3, 4] [1, 3, 4, 5, 6, 8]`, puis `[1, 2, 3, 4, 5, 6] [1, 2, 3, 4, 5, 6]`.

      D'après les questions 5) a) et 5) b), il a essayé tous les couples possibles. **Il n'y a que deux paires : les dés ordinaires et les dés de Sicherman.**
