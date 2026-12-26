Tout repose sur une idée : en remplaçant ~a~ par le reste de sa division par ~b~, on obtient des nombres plus petits **sans changer les diviseurs communs**.

1.
   a. Les diviseurs de ~84~ sont ~1~, ~2~, ~3~, ~4~, ~6~, ~7~, ~12~, ~14~, ~21~, ~28~, ~42~ et ~84~. Ceux de ~60~ sont ~1~, ~2~, ~3~, ~4~, ~5~, ~6~, ~10~, ~12~, ~15~, ~20~, ~30~ et ~60~.

   b. Sans découpe, un nombre entier de carreaux remplit exactement la longueur ~84~, et un nombre entier de carreaux remplit exactement la largeur ~60~. Le côté du carreau divise donc ~84~ et ~60~.

      Les diviseurs communs sont ~1~, ~2~, ~3~, ~4~, ~6~ et ~12~. Le plus grand est ~12~ : **les plus grands carreaux possibles ont ~12~ cm de côté**.

      Comme $84=7\times12$ et $60=5\times12$, il en faut $7\times5=35$.

2.
   a. Le grand carré a pour côté la largeur du rectangle : **~60~ cm**. Il reste un rectangle de ~84-60=24~ cm sur ~60~ cm.

      Les carrés moyens ont donc pour côté **~24~ cm**. On en place deux, et il reste un rectangle de ~24~ cm sur $60-2\times24=12$ cm.

      Les petits carrés ont pour côté **~12~ cm**. On en place exactement deux, car $24=2\times12$.

   b. Les trois divisions sont :

      $$\begin{align*} 84 &= 1\times60+24 \\ 60 &= 2\times24+12 \\ 24 &= 2\times12+0 \end{align*}$$

      Les quotients ~1~, ~2~ et ~2~ sont **les nombres de carrés de chaque taille** : un grand, deux moyens, deux petits. Le PGCD, ~12~, est **le côté des plus petits carrés**.

3.
   a. Les diviseurs de ~24~ sont ~1~, ~2~, ~3~, ~4~, ~6~, ~8~, ~12~ et ~24~. Les diviseurs communs de ~60~ et de ~24~ sont donc ~1~, ~2~, ~3~, ~4~, ~6~ et ~12~. Ce sont bien les diviseurs communs de ~84~ et de ~60~ trouvés à la question 1) b).

   b. Le nombre ~d~ divise ~b~ et ~r~ : il existe des entiers ~k~ et ~p~ tels que $b=d\times k$ et $r=d\times p$. Alors :

      $$\begin{align*} a &= bq+r \\ &= d\times k\times q+d\times p \\ &= d(kq+p) \end{align*}$$

      Comme ~kq+p~ est un entier, **~d~ divise ~a~**.

   c. Le nombre ~d~ divise ~a~ et ~b~ : il existe des entiers ~k~ et ~p~ tels que $a=d\times k$ et $b=d\times p$. Alors :

      $$\begin{align*} r &= a-bq \\ &= d\times k-d\times p\times q \\ &= d(k-pq) \end{align*}$$

      Comme ~k-pq~ est un entier, **~d~ divise ~r~**.

   d. D'après la question 3) b), tout diviseur commun de ~b~ et de ~r~ est un diviseur commun de ~a~ et de ~b~. D'après la question 3) c), tout diviseur commun de ~a~ et de ~b~ est un diviseur commun de ~b~ et de ~r~. Les deux listes de diviseurs communs sont donc les mêmes, et leur plus grand nombre aussi : **le PGCD de ~a~ et de ~b~ est égal au PGCD de ~b~ et de ~r~**.

4.
   a. On effectue les divisions successives :

      $$\begin{align*} 1071 &= 2\times462+147 \\ 462 &= 3\times147+21 \\ 147 &= 7\times21+0 \end{align*}$$

      Le dernier reste non nul est ~21~ : **le PGCD de ~1071~ et de ~462~ est ~21~**.

   b. Dans une division euclidienne, le reste est strictement plus petit que le diviseur. À l'étape suivante, on divise par ce reste : le nouveau reste est donc strictement plus petit que le précédent. Les restes sont des entiers naturels qui diminuent strictement. Ils ne peuvent pas diminuer sans fin : **on finit par arriver à ~0~**.

   c. On continue tant que ~b~ n'est pas nul. À chaque tour, ~a~ prend la valeur de ~b~, et ~b~ prend la valeur du reste :

      ```python
      def pgcd(a, b):
          while b != 0:
              r = a % b
              a = b
              b = r
          return a
      ```

      À la fin, ~b=0~ et le PGCD de ~a~ et de ~0~ est ~a~ : c'est bien ~a~ qu'il faut renvoyer. `pgcd(87654321, 12345678)` renvoie **~9~**.

   d. On obtient :

      $$\begin{align*} 34 &= 1\times21+13 \\ 21 &= 1\times13+8 \\ 13 &= 1\times8+5 \\ 8 &= 1\times5+3 \\ 5 &= 1\times3+2 \\ 3 &= 1\times2+1 \\ 2 &= 2\times1+0 \end{align*}$$

      Il faut **~7~ divisions**, et le PGCD est ~1~. Tous les quotients valent ~1~, sauf le dernier : les restes diminuent le plus lentement possible. Sept divisions au plus pour tous les nombres jusqu'à ~34~ : l'algorithme est très rapide.

5.
   a. On a $462=21\times22$ et $1071=21\times51$, donc :

      $$\dfrac{462}{1071}=\dfrac{21\times22}{21\times51}=\dfrac{22}{51}$$

   b. Le nombre ~d~ divise ~m~ et ~n~ : il existe des entiers ~k~ et ~p~ tels que $m=d\times k$ et $n=d\times p$. Alors ~a=gm=g*d*k~ et ~b=gn=g*d*p~ : **$g\times d$ est un diviseur commun de ~a~ et de ~b~**.

   c. Le plus grand diviseur commun de ~a~ et de ~b~ est ~g~, donc $g\times d\leqslant g$. Comme ~g>0~, on en déduit $d\leqslant1$, donc **~d=1~**.

      Le seul diviseur commun de ~m~ et de ~n~ est ~1~ : **la fraction $\dfrac{m}{n}$ est irréductible**. En divisant par le PGCD, on simplifie donc complètement, en une seule fois. Ainsi, $\dfrac{22}{51}$ est irréductible.

6.
   a. Le premier reste est $147=1071-2\times462$ et le deuxième est $21=462-3\times147$. On remplace ~147~ par sa première écriture :

      $$\begin{align*} 21 &= 462-3\times(1071-2\times462) \\ &= 462-3\times1071+6\times462 \\ &= 7\times462-3\times1071 \end{align*}$$

      Contrôle : $7\times462=3234$, $3\times1071=3213$ et ~3234-3213=21~.

   b. On a $2\times3-5=1$ : on verse deux fois le seau de ~3~ L, et on enlève une fois ~5~ L.

      On remplit le seau de ~3~ L et on le verse dans celui de ~5~ L. On remplit de nouveau le seau de ~3~ L et on le verse dans celui de ~5~ L, jusqu'à ce que ce dernier soit plein. Il ne manquait que ~2~ L : **il reste ~3-2=1~ L dans le seau de ~3~ L**.

   c. **Non, c'est impossible.** Montrons que chaque seau contient toujours un multiple de ~3~, en litres.

      Au départ, les seaux sont vides : ~0~ est un multiple de ~3~. Vérifions que chaque geste conserve cette propriété. Remplir un seau donne ~9~ ou ~6~, multiples de ~3~. Vider un seau donne ~0~.

      Quand on verse un seau dans l'autre, la quantité totale ne change pas : c'est la somme de deux multiples de ~3~, donc un multiple de ~3~. À la fin, un des seaux est vide ou plein : il contient ~0~, ~6~ ou ~9~ litres, un multiple de ~3~. L'autre contient la différence entre le total et cette quantité : c'est encore un multiple de ~3~.

      Or ~4~ n'est pas un multiple de ~3~ : on n'obtiendra jamais ~4~ L. L'obstacle est le PGCD de ~9~ et de ~6~, qui vaut ~3~.
