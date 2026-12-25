Tout repose sur une idée : en remplaçant ~a~ par le reste de sa division par ~b~, on obtient des nombres plus petits **sans changer les diviseurs communs**.

1. On démontre que chaque diviseur commun d'un couple est aussi un diviseur commun de l'autre.

   **De ~b~ et ~r~ vers ~a~ et ~b~.** Soit ~d~ un diviseur commun de ~b~ et de ~r~. Il existe des entiers ~k~ et ~p~ tels que $b=d\times k$ et $r=d\times p$. Alors :

   $$\begin{align*} a &= bq+r \\ &= d\times k\times q+d\times p \\ &= d(kq+p) \end{align*}$$

   Donc ~d~ divise ~a~. Il divise aussi ~b~ : c'est un diviseur commun de ~a~ et de ~b~.

   **De ~a~ et ~b~ vers ~b~ et ~r~.** Soit ~d~ un diviseur commun de ~a~ et de ~b~. Il existe des entiers ~k~ et ~p~ tels que $a=d\times k$ et $b=d\times p$. Alors :

   $$\begin{align*} r &= a-bq \\ &= d\times k-d\times p\times q \\ &= d(k-pq) \end{align*}$$

   Donc ~d~ divise ~r~. Il divise aussi ~b~ : c'est un diviseur commun de ~b~ et de ~r~.

   Les deux listes de diviseurs communs sont les mêmes, donc leur plus grand nombre aussi : **le PGCD de ~a~ et de ~b~ est égal au PGCD de ~b~ et de ~r~**.

2. On effectue les divisions successives :

   $$\begin{align*} 1071 &= 2\times462+147 \\ 462 &= 3\times147+21 \\ 147 &= 7\times21+0 \end{align*}$$

   Le dernier reste non nul est ~21~ : **le PGCD de ~1071~ et de ~462~ est ~21~**.

   **L'algorithme s'arrête toujours.** Un reste est strictement plus petit que le diviseur, et le diviseur suivant est justement ce reste. Les restes sont donc des entiers naturels qui diminuent strictement. Ils ne peuvent pas diminuer sans fin : on finit par trouver ~0~.

   **Le résultat est le PGCD.** D'après la question 1), le PGCD ne change pas d'une étape à l'autre. À la fin, on a le dernier diviseur et ~0~, dont le PGCD est ce dernier diviseur. C'est le dernier reste non nul, ou ~b~ si le premier reste est déjà nul.

3. On a $462=21\times22$ et $1071=21\times51$, donc :

   $$\dfrac{462}{1071}=\dfrac{21\times22}{21\times51}=\dfrac{22}{51}$$

   **Cas général.** Soit ~g~ le PGCD de ~a~ et de ~b~. Il existe des entiers ~m~ et ~n~ tels que ~a=gm~ et ~b=gn~. Après simplification par ~g~, la fraction $\dfrac{a}{b}$ devient $\dfrac{m}{n}$.

   Soit ~d~ un diviseur commun de ~m~ et de ~n~. Il existe des entiers ~k~ et ~p~ tels que $m=d\times k$ et $n=d\times p$. Alors ~a=g*d*k~ et ~b=g*d*p~ : le nombre $g\times d$ est un diviseur commun de ~a~ et de ~b~. Or le plus grand est ~g~, donc $g\times d\leqslant g$. Comme ~g>0~, on obtient $d\leqslant1$, donc ~d=1~.

   Le seul diviseur commun de ~m~ et de ~n~ est ~1~ : **la fraction obtenue est irréductible**.

4. **Avec ~5~ L et ~3~ L.** L'idée est que $2\times3-5=1$. On remplit le seau de ~3~ L et on le verse dans celui de ~5~ L. On remplit de nouveau le seau de ~3~ L et on le verse dans celui de ~5~ L, jusqu'à ce que ce dernier soit plein. Il ne manquait que ~2~ L : **il reste ~3-2=1~ L dans le seau de ~3~ L**.

   **Avec ~9~ L et ~6~ L, c'est impossible.** Montrons que chaque seau contient toujours un multiple de ~3~, en litres.

   Au départ, les seaux sont vides : ~0~ est un multiple de ~3~. Remplir un seau donne ~9~ ou ~6~, multiples de ~3~. Vider un seau donne ~0~.

   Quand on verse un seau dans l'autre, la quantité totale ne change pas : c'est la somme de deux multiples de ~3~, donc un multiple de ~3~. À la fin, un des seaux est vide ou plein : il contient ~0~, ~6~ ou ~9~ litres. L'autre contient la différence entre le total et cette quantité, donc encore un multiple de ~3~.

   Or ~4~ n'est pas un multiple de ~3~ : **on n'obtiendra jamais ~4~ L**. L'obstacle est le PGCD de ~9~ et de ~6~, qui vaut ~3~.
