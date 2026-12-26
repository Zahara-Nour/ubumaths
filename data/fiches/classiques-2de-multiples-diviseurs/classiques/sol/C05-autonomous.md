On fait la liste des diviseurs, puis on les additionne. Pour la règle d'Euclide, tout vient d'une seule somme : celle des puissances de ~2~.

1. Les diviseurs stricts de ~28~ sont ~1~, ~2~, ~4~, ~7~ et ~14~, et ~1+2+4+7+14=28~.

   On a ~496=16*31~. Ses diviseurs stricts sont ~1~, ~2~, ~4~, ~8~, ~16~, ~31~, ~62~, ~124~ et ~248~. On les additionne en deux groupes :

   $$\begin{align*} 1+2+4+8+16 &= 31 \\ 31+62+124+248 &= 465 \end{align*}$$

   Leur somme est ~31+465=496~. **~28~ et ~496~ sont parfaits.**

2. En doublant chaque terme, on obtient la puissance de ~2~ suivante : $2S=2+4+8+\ldots+2^{k+1}$. On soustrait :

   $$\begin{align*} 2S-S &= (2+4+\ldots+2^{k+1}) \\ &\ \ \ -(1+2+\ldots+2^k) \\ &= 2^{k+1}-1 \end{align*}$$

   Les termes ~2~, ~4~, …, ~2^k~ sont dans les deux sommes et disparaissent. Comme ~2S-S=S~, on a bien **~S=2^{k+1}-1~**. Par exemple, ~1+2+4+8=15=2^4-1~.

3.
   a. On additionne tous les diviseurs de ~n~. La somme de la première liste est ~S~. La somme de la seconde est $p+2p+\ldots+2^kp=p\times S$. Au total, on obtient ~S+p*S=S(1+p)~.

      D'après la question 2), ~S=2^{k+1}-1=p~. De plus, ~1+p=2^{k+1}=2*2^k~. La somme de tous les diviseurs est donc :

      $$\begin{align*} S(1+p) &= p\times2\times2^k \\ &= 2n \end{align*}$$

      Pour avoir les diviseurs stricts, on enlève ~n~ : il reste ~2n-n=n~. **Le nombre ~n~ est parfait.**

   b. Il faut que ~p=2^{k+1}-1~ soit premier. Pour ~k=4~, on retrouve ~496=16*31~. On essaie les valeurs suivantes.

      - Pour ~k=5~ : ~p=63=7*9~ n'est pas premier.
      - Pour ~k=6~ : ~p=127~ est premier (il n'est multiple ni de ~2~, ni de ~3~, ni de ~5~, ni de ~7~, ni de ~11~, et ~13^2=169>127~). On obtient ~n=64*127=8128~.
      - Pour ~k=12~ : ~p=2^13-1=8191~ est premier. On obtient $n=4096\times8191=33\,550\,336$.

      **Les nombres ~8128~ et $33\,550\,336$ sont parfaits.**

4. Les diviseurs stricts de ~220~ sont ~1~, ~2~, ~4~, ~5~, ~10~, ~11~, ~20~, ~22~, ~44~, ~55~ et ~110~. Leur somme est ~284~.

   Les diviseurs stricts de ~284~ sont ~1~, ~2~, ~4~, ~71~ et ~142~. Leur somme est ~220~.

   **Les nombres ~220~ et ~284~ sont donc amis.**

On ne sait pas tout sur les nombres parfaits. Euler a démontré que tous les nombres parfaits **pairs** s'obtiennent par la règle d'Euclide. Mais en 2026, on ne connait aucun nombre parfait impair et on ne sait pas s'il en existe. On ne sait pas non plus s'il y a une infinité de nombres parfaits.
