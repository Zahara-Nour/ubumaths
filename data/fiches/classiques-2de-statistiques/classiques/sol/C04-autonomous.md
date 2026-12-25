L'idée : personne ne change de score, mais une personne change de groupe. Si elle est sous la moyenne du groupe qu'elle quitte et au-dessus de celle du groupe où elle arrive, les deux moyennes montent.

1. On calcule d'abord les moyennes avant le départ :

   $$\begin{align*} \dfrac{12+14+16+18}{4} &= \dfrac{60}{4} = 15 \\ \dfrac{4+6+8+10}{4} &= \dfrac{28}{4} = 7 \end{align*}$$

   Puis les moyennes après le départ :

   $$\begin{align*} \dfrac{14+16+18}{3} &= \dfrac{48}{3} = 16 \\ \dfrac{4+6+8+10+12}{5} &= \dfrac{40}{5} = 8 \end{align*}$$

   Les médianes sont ~(14+16)/2=15~ et ~(6+8)/2=7~ avant, puis ~16~ et ~8~ après. La somme des huit scores est toujours ~60+28=88~ : la moyenne du club est ~88/8=11~, avant et après.

   | | Avant | Après |
   | --- | --- | --- |
   | Moyenne du groupe A | $15$ | $16$ |
   | Moyenne du groupe B | $7$ | $8$ |
   | Médiane du groupe A | $15$ | $16$ |
   | Médiane du groupe B | $7$ | $8$ |
   | Moyenne du club | $11$ | $11$ |

   **Les deux moyennes et les deux médianes augmentent de ~1~, alors qu'aucun score n'a changé et que la moyenne du club est la même.** Il n'y a pas de contradiction : après le départ, les groupes ont ~3~ et ~5~ membres. La moyenne du club est une moyenne pondérée par ces effectifs :

   $$\dfrac{3\times16+5\times8}{8}=\dfrac{88}{8}=11$$

2.
   a. Pour ~x=14~, les moyennes sont ~46/3~, environ ~15.33~, et ~42/5=8.4~ : elles montent toutes les deux. Pour ~x=16~, celle du groupe A est ~44/3~, environ ~14.67~ : elle baisse.

      Cas général : la somme des points du groupe A est ~4*15=60~. Après le départ, sa moyenne est $\dfrac{60-x}{3}$.

      $$\begin{align*} \dfrac{60-x}{3} &> 15 \\ 60-x &> 45 \\ 15 &> x \end{align*}$$

      La somme des points du groupe B est ~28~. Après l'arrivée, sa moyenne est $\dfrac{28+x}{5}$.

      $$\begin{align*} \dfrac{28+x}{5} &> 7 \\ 28+x &> 35 \\ x &> 7 \end{align*}$$

      **Les deux moyennes montent si et seulement si ~7<x<15~.** La personne qui part est sous la moyenne de son ancien groupe et au-dessus de la moyenne du nouveau.

   b. Les augmentations des deux moyennes sont :

      $$\begin{align*} \dfrac{60-x}{3}-15 &= \dfrac{60-x-45}{3} = \dfrac{15-x}{3} \\ \dfrac{28+x}{5}-7 &= \dfrac{28+x-35}{5} = \dfrac{x-7}{5} \end{align*}$$

      On cherche quand elles sont égales. On multiplie les deux membres par ~15~ :

      $$\begin{align*} \dfrac{15-x}{3} &= \dfrac{x-7}{5} \\ 5(15-x) &= 3(x-7) \\ 75-5x &= 3x-21 \\ 96 &= 8x \\ x &= 12 \end{align*}$$

      **C'est le cas pour ~x=12~.** Les deux moyennes augmentent alors de ~(15-12)/3=1~ : c'est le départ de la question 1).

3. On note ~y~ le nombre de points de la personne qui passe du groupe B au groupe A. Le groupe A a alors ~5~ membres et le groupe B en a ~3~. Pour que la moyenne du groupe A monte, il faut :

   $$\begin{align*} \dfrac{60+y}{5} &> 15 \\ 60+y &> 75 \\ y &> 15 \end{align*}$$

   Pour que la moyenne du groupe B monte, il faut :

   $$\begin{align*} \dfrac{28-y}{3} &> 7 \\ 28-y &> 21 \\ 7 &> y \end{align*}$$

   Un nombre ne peut pas être à la fois plus grand que ~15~ et plus petit que ~7~. **Non, cette personne ne peut pas faire monter les deux moyennes.**

4. Au stade ~1~, la somme des durées était $100\times10=1\,000$ ans. Les ~20~ malades qui changent de stade représentent ~20*5=100~ ans. Au stade ~2~, la somme était ~80*2=160~ ans.

   $$\begin{align*} \dfrac{1\,000-100}{80} &= 11.25 \\ \dfrac{160+100}{100} &= 2.6 \end{align*}$$

   **La durée moyenne de survie passe de ~10~ à ~11.25~ ans au stade ~1~, et de ~2~ à ~2.6~ ans au stade ~2~.**

   Mais la somme des durées des ~180~ malades est la même avant et après :

   $$\begin{align*} 1\,000+160 &= 1\,160 \\ 900+260 &= 1\,160 \end{align*}$$

   Or $\dfrac{1\,160}{180}\approx6.44$. La durée moyenne de l'ensemble des malades est d'environ ~6.44~ ans, avant et après. **Non, aucun malade ne vit plus longtemps : l'examen a seulement changé le classement.** Quand les moyennes de deux groupes montent, il faut donc demander si les groupes contiennent les mêmes personnes.
