Tout repose sur le dernier chiffre du total : un code est valable quand ce total se termine par ~0~. Il suffit donc de regarder de combien une erreur change le total.

1. La somme des chiffres multipliés par ~1~ est ~2+4+1+5+0+2=14~. La somme des chiffres multipliés par ~3~ est ~0+7+3+6+9+8=33~. Donc ~S=14+3*33=113~. Comme ~120-113=7~, **la clé est ~7~**.

2. La somme des chiffres multipliés par ~1~ est ~2+0+4+3+5+1=15~. La somme des chiffres multipliés par ~3~ est ~1+x+6+0+2+8=17+x~. Avec la clé ~2~, le total est :

   $$\begin{align*} 15+3(17+x)+2 &= 15+51+3x+2 \\ &= 68+3x \end{align*}$$

   Il doit se terminer par ~0~, donc ~3x~ doit se terminer par ~2~. On calcule ~3x~ pour chaque chiffre :

   | $x$ | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | $3x$ | $0$ | $3$ | $6$ | $9$ | $12$ |
   | Dernier chiffre | $0$ | $3$ | $6$ | $9$ | $2$ |

   | $x$ | $5$ | $6$ | $7$ | $8$ | $9$ |
   | --- | --- | --- | --- | --- | --- |
   | $3x$ | $15$ | $18$ | $21$ | $24$ | $27$ |
   | Dernier chiffre | $5$ | $8$ | $1$ | $4$ | $7$ |

   Une seule valeur convient : **le chiffre illisible est ~4~**, et le total est ~80~.

   Dans le tableau, les dix derniers chiffres sont tous différents. Quel que soit le code, une seule valeur de ~x~ donne donc un total qui se termine par ~0~ : **on retrouve toujours le chiffre effacé.**

3.
   a. Le nombre ~t~ est un entier compris entre ~-9~ et ~9~. Il n'est pas nul, puisque le chiffre lu est faux. Selon la place du chiffre, le total change de ~t~ (coefficient ~1~, ou clé) ou de ~3t~ (coefficient ~3~).

      **Cas de ~t~.** Entre ~-9~ et ~9~, le seul multiple de ~10~ est ~0~. Or ~t~ n'est pas nul, donc ~t~ n'est pas un multiple de ~10~.

      **Cas de ~3t~.** Ce nombre est compris entre ~-27~ et ~27~, et il n'est pas nul. S'il était un multiple de ~10~, il vaudrait ~-20~, ~-10~, ~10~ ou ~20~. Aucun de ces nombres n'est un multiple de ~3~. Donc ~3t~ n'est pas un multiple de ~10~.

      Le vrai total est un multiple de ~10~, et il change d'un nombre qui n'est pas un multiple de ~10~. Le nouveau total n'est donc pas un multiple de ~10~ : **l'erreur est toujours repérée**.

   b. **Non.** Si un chiffre multiplié par ~2~ vaut ~1~ et qu'il est lu ~6~, le total augmente de ~2*5=10~. Il reste un multiple de ~10~ : l'erreur passe inaperçue.

4. **Calcul du changement.** Il y a deux cas.

   - Si ~a~ est multiplié par ~1~ et ~b~ par ~3~, les deux chiffres apportent ~a+3b~, puis ~b+3a~ après l'échange. Le total change de ~2a-2b=2(a-b)~.
   - Si ~a~ est multiplié par ~3~ et ~b~ par ~1~, ils apportent ~3a+b~, puis ~3b+a~ après l'échange. Le total change de ~2b-2a=2(b-a)~.

   **Échanges qui passent inaperçus.** Ce sont ceux pour lesquels ce changement est un multiple de ~10~. Les deux nombres sont opposés : il suffit d'étudier ~2(a-b)~.

   Si ~2(a-b)~ est un multiple de ~10~, il existe un entier ~k~ tel que ~2(a-b)=10k~, donc ~a-b=5k~. Comme ~a-b~ est compris entre ~-9~ et ~9~ et n'est pas nul, ~a-b=5~ ou ~a-b=-5~.

   Réciproquement, si l'écart est ~5~, le total change de ~10~ ou de ~-10~ : il reste un multiple de ~10~.

   **Un échange passe inaperçu si et seulement si l'écart entre les deux chiffres est ~5~.** Par exemple, ~1~ et ~6~ échangés passent inaperçus. En revanche, si on échange ~4~ et ~7~, l'erreur est repérée.
