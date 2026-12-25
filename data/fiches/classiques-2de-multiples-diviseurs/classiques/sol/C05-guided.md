On fait la liste des diviseurs, puis on les additionne. Pour la règle d'Euclide, tout vient d'une seule somme : celle des puissances de ~2~.

1.
   a. Les diviseurs stricts de ~28~ sont ~1~, ~2~, ~4~, ~7~ et ~14~. Leur somme est ~1+2+4+7+14=28~ : **~28~ est parfait**.
   b. Les diviseurs stricts de ~8~ sont ~1~, ~2~ et ~4~. Leur somme est ~7<8~ : **~8~ est déficient**.

      Les diviseurs stricts de ~12~ sont ~1~, ~2~, ~3~, ~4~ et ~6~. Leur somme est ~16>12~ : **~12~ est abondant**.

   c. Le seul diviseur strict d'un nombre premier est ~1~, donc la somme est ~1~. Or un nombre premier est supérieur ou égal à ~2~. **Un nombre premier n'est jamais parfait.** Il est toujours déficient.

2.
   a. Pour ~k=3~, ~S=1+2+4+8=15~. Pour ~k=4~, ~S=1+2+4+8+16=31~.
   b. En doublant chaque terme, on obtient la puissance de ~2~ suivante : $2S=2+4+8+\ldots+2^{k+1}$. On soustrait :

      $$\begin{align*} 2S-S &= (2+4+\ldots+2^{k+1}) \\ &\ \ \ -(1+2+\ldots+2^k) \\ &= 2^{k+1}-1 \end{align*}$$

      Les termes ~2~, ~4~, …, ~2^k~ sont dans les deux sommes et disparaissent. Il reste ~2^{k+1}~ d'un côté et ~1~ de l'autre. Comme ~2S-S=S~, on a bien **~S=2^{k+1}-1~**.

   c. Pour ~k=0~, le nombre ~1~ n'a aucun diviseur strict : la somme est ~0~, donc ~1~ n'est pas parfait.

      Pour ~k>=1~, les diviseurs stricts de ~2^k~ vont de ~1~ à ~2^{k-1}~. D'après la question b), avec ~k-1~ à la place de ~k~, leur somme est ~2^k-1~. Ce n'est pas ~2^k~ : il manque toujours ~1~. **Une puissance de ~2~ n'est jamais parfaite.**

3.
   a. On calcule :

      - pour ~k=1~ : ~p=2^2-1=3~ et ~n=2*3=6~ ;
      - pour ~k=2~ : ~p=2^3-1=7~ et ~n=4*7=28~ ;
      - pour ~k=4~ : ~p=2^5-1=31~ et ~n=16*31=496~.

   b. La somme de la première liste est $1+2+\ldots+2^k$. Dans la seconde, on met ~p~ en facteur : $p+2p+\ldots+2^kp=p(1+2+\ldots+2^k)$. Au total :

      $$\begin{align*} &(1+2+\ldots+2^k)+p(1+2+\ldots+2^k) \\ &= (1+2+\ldots+2^k)(1+p) \end{align*}$$

   c. D'après la question 2), $1+2+\ldots+2^k=2^{k+1}-1=p$. De plus, ~1+p=2^{k+1}=2*2^k~. La somme de tous les diviseurs est donc :

      $$\begin{align*} p\times(1+p) &= p\times2\times2^k \\ &= 2n \end{align*}$$

      Pour avoir les diviseurs stricts, on enlève ~n~ : il reste ~2n-n=n~. **Le nombre ~n~ est parfait.**

   d. Pour ~k=3~, ~p=2^4-1=15=3*5~ n'est pas premier : **la règle ne s'applique pas**. Le nombre à étudier est ~8*15=120~. Ses diviseurs stricts sont ~1~, ~2~, ~3~, ~4~, ~5~, ~6~, ~8~, ~10~, ~12~, ~15~, ~20~, ~24~, ~30~, ~40~ et ~60~. Leur somme est ~240~, et non ~120~ : **~120~ n'est pas parfait**, il est abondant.
   e. On étudie les trois cas :

      - pour ~k=5~ : ~p=2^6-1=63=7*9~ n'est pas premier, la règle ne s'applique pas ;
      - pour ~k=6~ : ~p=2^7-1=127~ est premier (il n'est multiple ni de ~2~, ni de ~3~, ni de ~5~, ni de ~7~, ni de ~11~, et ~13^2=169>127~), donc ~n=64*127=8128~ ;
      - pour ~k=12~ : ~p=2^13-1=8191~ est premier, donc $n=4096\times8191=33\,550\,336$.

      **On trouve deux nouveaux nombres parfaits : ~8128~ et $33\,550\,336$.**

4.
   a. On écrit la somme dans les deux sens :

      $$\begin{align*} T &= 1+2+3+\ldots+p \\ T &= p+(p-1)+(p-2)+\ldots+1 \end{align*}$$

      On additionne ces deux lignes, terme sous terme. Chaque colonne donne ~p+1~ : ~1+p~, puis ~2+(p-1)~, puis ~3+(p-2)~… Il y a ~p~ colonnes, donc ~2T=p(p+1)~. Ainsi $T=\dfrac{p(p+1)}{2}$.

   b. Dans la règle d'Euclide, ~p+1=2^{k+1}=2*2^k~. Donc :

      $$\begin{align*} T &= \dfrac{p\times2\times2^k}{2} \\ &= p\times2^k \\ &= n \end{align*}$$

      **Le nombre ~n~ est la somme des entiers de ~1~ à ~p~.** Par exemple, ~496~ est la somme des entiers de ~1~ à ~31~.

5.
   a. `d` est un diviseur de `n` quand le reste `n % d` est nul. Un nombre est parfait quand il est égal à la somme de ses diviseurs stricts.

      ```python
      def somme_diviseurs(n):
          s = 0
          for d in range(1, n):
              if n % d == 0:
                  s = s + d
          return s


      for n in range(2, 1001):
          if somme_diviseurs(n) == n:
              print(n)
      ```

   b. Le programme affiche **`6`, `28` et `496`** : ce sont les seuls nombres parfaits jusqu'à ~1000~.

6. Les diviseurs stricts de ~220~ sont ~1~, ~2~, ~4~, ~5~, ~10~, ~11~, ~20~, ~22~, ~44~, ~55~ et ~110~. Leur somme est ~284~.

   Les diviseurs stricts de ~284~ sont ~1~, ~2~, ~4~, ~71~ et ~142~. Leur somme est ~220~.

   **Les nombres ~220~ et ~284~ sont donc amis.**

On ne sait pas tout sur les nombres parfaits. Euler a démontré que tous les nombres parfaits **pairs** s'obtiennent par la règle d'Euclide. Mais en 2026, on ne connait aucun nombre parfait impair et on ne sait pas s'il en existe. On ne sait pas non plus s'il y a une infinité de nombres parfaits.
