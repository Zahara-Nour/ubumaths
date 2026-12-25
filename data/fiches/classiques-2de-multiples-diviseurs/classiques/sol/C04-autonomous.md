Un nombre qui n'est pas premier a toujours un petit diviseur premier. C'est l'idée qui sert à la fois pour le crible et pour tester un seul nombre.

1.
   a. Les nombres premiers sont en gras. Tous les autres sont à barrer.

      | Col. 1 | Col. 2 | Col. 3 | Col. 4 | Col. 5 | Col. 6 |
      | --- | --- | --- | --- | --- | --- |
      | $1$ | $\mathbf{2}$ | $\mathbf{3}$ | $4$ | $\mathbf{5}$ | $6$ |
      | $\mathbf{7}$ | $8$ | $9$ | $10$ | $\mathbf{11}$ | $12$ |
      | $\mathbf{13}$ | $14$ | $15$ | $16$ | $\mathbf{17}$ | $18$ |
      | $\mathbf{19}$ | $20$ | $21$ | $22$ | $\mathbf{23}$ | $24$ |
      | $25$ | $26$ | $27$ | $28$ | $\mathbf{29}$ | $30$ |
      | $\mathbf{31}$ | $32$ | $33$ | $34$ | $35$ | $36$ |
      | $\mathbf{37}$ | $38$ | $39$ | $40$ | $\mathbf{41}$ | $42$ |
      | $\mathbf{43}$ | $44$ | $45$ | $46$ | $\mathbf{47}$ | $48$ |
      | $49$ | $50$ | $51$ | $52$ | $\mathbf{53}$ | $54$ |
      | $55$ | $56$ | $57$ | $58$ | $\mathbf{59}$ | $60$ |
      | $\mathbf{61}$ | $62$ | $63$ | $64$ | $65$ | $66$ |
      | $\mathbf{67}$ | $68$ | $69$ | $70$ | $\mathbf{71}$ | $72$ |
      | $\mathbf{73}$ | $74$ | $75$ | $76$ | $77$ | $78$ |
      | $\mathbf{79}$ | $80$ | $81$ | $82$ | $\mathbf{83}$ | $84$ |
      | $85$ | $86$ | $87$ | $88$ | $\mathbf{89}$ | $90$ |
      | $91$ | $92$ | $93$ | $94$ | $95$ | $96$ |
      | $\mathbf{97}$ | $98$ | $99$ | $100$ | $\mathbf{101}$ | $102$ |
      | $\mathbf{103}$ | $104$ | $105$ | $106$ | $\mathbf{107}$ | $108$ |
      | $\mathbf{109}$ | $110$ | $111$ | $112$ | $\mathbf{113}$ | $114$ |
      | $115$ | $116$ | $117$ | $118$ | $119$ | $120$ |

      Il reste **~30~ nombres** : ~2~, ~3~, ~5~, ~7~, ~11~, ~13~, ~17~, ~19~, ~23~, ~29~, ~31~, ~37~, ~41~, ~43~, ~47~, ~53~, ~59~, ~61~, ~67~, ~71~, ~73~, ~79~, ~83~, ~89~, ~97~, ~101~, ~103~, ~107~, ~109~, ~113~.

   b. Un nombre barré n'est pas premier : c'est ~1~, ou bien un multiple de ~2~, ~3~, ~5~ ou ~7~ plus grand que ce diviseur.

      Il faut montrer que tous les nombres non premiers sont barrés. Soit ~n~ un entier compris entre ~2~ et ~120~, qui n'est pas premier. On peut écrire ~n=d*q~, où ~d~ et ~q~ sont des entiers tels que ~1<d<=q~. Alors ~d*d<=d*q~, c'est-à-dire ~d^2<=n~. Donc ~d^2<=120~. Comme ~11^2=121~, on a ~d<=10~.

      L'entier ~d~ a un diviseur premier, inférieur ou égal à ~10~ : c'est ~2~, ~3~, ~5~ ou ~7~. Ce nombre divise ~d~, donc il divise ~n~. Comme ~n~ n'est pas premier, il est différent de ce diviseur : ~n~ a été barré.

      **Les nombres qui restent sont donc exactement les nombres premiers jusqu'à ~120~.**

2. À partir de la deuxième ligne, ils sont seulement dans **les colonnes ~1~ et ~5~**. Voici la preuve. Les nombres d'une même ligne s'écrivent ~6k+1~, ~6k+2~, ~6k+3~, ~6k+4~, ~6k+5~ et ~6k+6~, où ~k~ est un entier naturel. Parmi eux :

   - ~6k+2=2(3k+1)~, ~6k+4=2(3k+2)~ et ~6k+6=2(3k+3)~ sont des multiples de ~2~ ;
   - ~6k+3=3(2k+1)~ est un multiple de ~3~.

   Un nombre premier ~p>=5~ n'est ni un multiple de ~2~, ni un multiple de ~3~. **Il s'écrit donc ~6k+1~ ou ~6k+5~.**

   En revanche, tous les nombres de ces colonnes ne sont pas premiers : ~25=6*4+1~, mais ~25=5*5~.

3. D'après la question 2), ~p=6k+1~ ou ~p=6k+5~. Dans le premier cas, on pose ~m=k~. Dans le second, ~6k+5=6(k+1)-1~, et on pose ~m=k+1~. Il existe donc un entier ~m~ tel que ~p=6m+1~ ou ~p=6m-1~.

   **Si ~p=6m+1~ :**

   $$\begin{align*} p^2-1 &= (6m+1)(6m+1)-1 \\ &= 36m^2+12m \\ &= 12m(3m+1) \end{align*}$$

   **Si ~p=6m-1~ :**

   $$\begin{align*} p^2-1 &= (6m-1)(6m-1)-1 \\ &= 36m^2-12m \\ &= 12m(3m-1) \end{align*}$$

   Il reste à montrer que ~m(3m+1)~ et ~m(3m-1)~ sont pairs.

   Si ~m~ est pair, ces deux produits sont des multiples de ~m~, donc ils sont pairs.

   Si ~m~ est impair, il existe un entier ~r~ tel que ~m=2r+1~. Alors ~3m+1=6r+4=2(3r+2)~ et ~3m-1=6r+2=2(3r+1)~ sont pairs, donc les deux produits aussi.

   Dans tous les cas, il existe un entier ~s~ tel que le produit soit égal à ~2s~, et ~p^2-1=12*2s=24s~. **Le nombre ~p^2-1~ est un multiple de ~24~.** Par exemple, ~7^2-1=48=24*2~.

4. On essaie les nombres premiers dans l'ordre : ~2021=43*47~, donc **~2021~ n'est pas premier**.

   Si ~2027~ n'était pas premier, on aurait ~2027=d*q~ avec ~1<d<=q~, donc ~d^2<=2027~. Comme ~47^2=2209~ dépasse ~2027~, on aurait ~d<47~, et ~2027~ aurait un diviseur premier plus petit que ~47~. Il suffit donc de **~14~ essais**, avec les nombres premiers de ~2~ à ~43~.

   Les restes des divisions de ~2027~ par ~2~, ~3~, ~5~, ~7~, ~11~, ~13~ et ~17~ sont ~1~, ~2~, ~2~, ~4~, ~3~, ~12~ et ~4~. Les restes par ~19~, ~23~, ~29~, ~31~, ~37~, ~41~ et ~43~ sont ~13~, ~3~, ~26~, ~12~, ~29~, ~18~ et ~6~. Aucun n'est nul : **~2027~ est premier**.
