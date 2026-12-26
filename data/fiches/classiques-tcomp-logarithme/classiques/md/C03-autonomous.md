Au XIXe siècle, Ernst Weber remarque que la plus petite différence perceptible entre deux poids n'est pas fixe : elle est proportionnelle au poids. En 1860, Gustav Fechner en tire une loi de la **sensation**, c'est-à-dire de ce que l'on ressent. Ce qui provoque la sensation (un poids, une lumière) s'appelle le **stimulus**.

On prend ici une valeur simplifiée, ~5~ %. À partir d'un objet de masse ~x~, on remarque un ajout s'il est au moins égal à $0.05x$. Ce nombre est le **seuil**. Les masses sont en grammes.

1. On ajoute ~60~ g à un sac. Le remarque-t-on si le sac pèse ~2~ kg ? s'il pèse ~500~ g ? On pose ensuite $m_0=100$ et, pour tout entier naturel ~n~, on note $m_{n+1}$ la plus petite masse que l'on distingue de $m_n$ en plus lourd. On dit que $m_n$ est à l'échelon ~n~. Exprimer $m_n$ en fonction de ~n~. Quel est le premier échelon où la masse atteint ou dépasse ~200~ g ?
2. On prolonge l'échelle à toutes les masses ~x>=100~ : le **niveau de sensation**, en échelons, est $E(x)=\dfrac{\ln\left(\frac{x}{100}\right)}{\ln(1.05)}$.
   a. Vérifier que $E(m_n)=n$. Soit ~c>=1~ : montrer que ~E(cx)-E(x)~ ne dépend que de ~c~. En déduire l'effet sur la sensation d'un stimulus multiplié par un même nombre : c'est la loi de Fechner.
   b. Étudier les variations et la convexité de ~E~ sur $[100\,;+\infty[$. Comparer $E'(100)$ et $E'(1\,000)$, puis interpréter.
   c. Quelle masse est à l'échelon ~60~ ? Arrondir au gramme.
3. Dans l'Antiquité, on rangeait les étoiles visibles à l'œil nu en six classes, de la **magnitude** ~1~, les plus brillantes, à la magnitude ~6~, à peine visibles. Aujourd'hui, on définit la magnitude par un calcul, et on la prolonge à tous les réels. L'éclat ~y>0~ d'un astre est l'énergie lumineuse que l'on en reçoit. On note $y_0$ l'éclat d'une étoile de magnitude ~0~. La magnitude d'un astre d'éclat ~y~ est :

   $$M(y)=-\dfrac{5}{\ln(100)}\ln\left(\dfrac{y}{y_0}\right)$$

   a. Que devient la magnitude quand l'éclat est divisé par ~100~ ?
   b. L'étoile Sirius a pour magnitude ~-1.46~, le Soleil ~-26.7~ et la pleine Lune ~-12.7~. Combien de fois Sirius est-elle plus éclatante qu'une étoile de magnitude ~6~ ? Combien de fois le Soleil est-il plus éclatant que la pleine Lune ?
   c. Deux étoiles de magnitude ~3~ sont si proches que l'œil les confond : leurs éclats s'ajoutent. Quelle est la magnitude de l'ensemble ?
4. Au XXe siècle, Stanley Stevens propose une autre loi. Selon lui, un stimulus ~x>0~ donne la sensation $F(x)=k\,x^a$, où ~k>0~ et ~a>0~ sont des constantes. On pose $x^a=\mathrm{e}^{a\ln(x)}$. Des volontaires ont noté leur sensation. Les données sont fictives.

   | Stimulus $x$ | Sensation |
   | --- | --- |
   | $1$ | $10$ |
   | $2$ | $13.2$ |
   | $4$ | $17.4$ |
   | $8$ | $23.0$ |
   | $16$ | $30.3$ |

   Quelle loi convient le mieux à ces données, celle de Fechner ou celle de Stevens ? Déterminer ~k~, puis une valeur approchée de ~a~ au centième. Quelle sensation prévoit-on, à l'unité près, pour un stimulus de ~32~ ? Montrer que $\ln(F(x))$ est une fonction affine de $\ln(x)$, et dire comment le voir sur un graphique.
