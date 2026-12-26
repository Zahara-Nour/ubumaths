Au XIXe siècle, Ernst Weber remarque que la plus petite différence perceptible entre deux poids n'est pas fixe : elle est proportionnelle au poids. En 1860, Gustav Fechner en tire une loi de la **sensation**, c'est-à-dire de ce que l'on ressent. Ce qui provoque la sensation (un poids, une lumière) s'appelle le **stimulus**.

On prend ici une valeur simplifiée, ~5~ %. À partir d'un objet de masse ~x~, on remarque un ajout s'il est au moins égal à $0.05x$. Ce nombre est le **seuil**. Les masses sont en grammes.

1. Le seuil.
   a. Calculer le seuil à partir de ~100~ g, puis à partir de ~1~ kg.
   b. On ajoute ~60~ g à un sac de ~2~ kg. Le remarque-t-on ? Et si le sac pèse ~500~ g ?
2. L'échelle des sensations. On part de $m_0=100$. Pour tout entier naturel ~n~, $m_{n+1}$ est la plus petite masse que l'on distingue de $m_n$ en plus lourd. On dit que $m_n$ est à l'échelon ~n~.
   a. Montrer que la suite $(m_n)$ est géométrique. Exprimer $m_n$ en fonction de ~n~.
   b. Quel est le premier échelon où la masse atteint ou dépasse ~200~ g ?
   c. On prolonge l'échelle à toutes les masses : pour ~x>=100~, on pose $E(x)=\dfrac{\ln\left(\frac{x}{100}\right)}{\ln(1.05)}$. Vérifier que $E(m_n)=n$. Le nombre ~E(x)~ est le **niveau de sensation**, en échelons. Combien d'échelons y a-t-il, à ~0.1~ près, de ~100~ g à ~200~ g ? de ~200~ g à ~400~ g ? de ~100~ g à ~1~ kg ?
3. La loi de Fechner. On étudie la fonction ~E~ sur $[100\,;+\infty[$.
   a. Calculer ~E(100)~. Montrer que $E(1.05x)=E(x)+1$. Soit ~c>=1~ : montrer que ~E(cx)-E(x)~ ne dépend que de ~c~. Compléter la phrase : « Quand le stimulus est multiplié par un même nombre, la sensation… »
   b. Calculer $E'(x)$ et $E''(x)$. En déduire les variations de ~E~ et sa convexité. Interpréter.
   c. Calculer $E'(100)$ et $E'(1\,000)$, avec trois chiffres significatifs. Comparer et interpréter.
   d. Quelle masse est à l'échelon ~60~ ? Arrondir au gramme.
4. L'éclat des étoiles. Dans l'Antiquité, on rangeait les étoiles visibles à l'œil nu en six classes, de la **magnitude** ~1~, les plus brillantes, à la magnitude ~6~, à peine visibles. C'est une échelle de sensations. Aujourd'hui, on la définit par un calcul, et on la prolonge à tous les réels. L'éclat ~y>0~ d'un astre est l'énergie lumineuse que l'on en reçoit. On note $y_0$ l'éclat d'une étoile de magnitude ~0~. La magnitude d'un astre d'éclat ~y~ est :

   $$M(y)=-\dfrac{5}{\ln(100)}\ln\left(\dfrac{y}{y_0}\right)$$

   a. Que devient la magnitude quand l'éclat est divisé par ~100~ ? Que signifie le signe « moins » de la formule ?
   b. Une étoile a une magnitude de moins qu'une autre. Par combien son éclat est-il multiplié, au centième près ?
   c. L'étoile Sirius a pour magnitude ~-1.46~. Combien de fois est-elle plus éclatante qu'une étoile de magnitude ~6~ ?
   d. Le Soleil a pour magnitude ~-26.7~ et la pleine Lune ~-12.7~. Combien de fois le Soleil est-il plus éclatant que la pleine Lune ?
   e. Deux étoiles de magnitude ~3~ sont si proches que l'œil les confond : leurs éclats s'ajoutent. Un élève annonce une magnitude de ~6~. A-t-il raison ?
5. Une loi discutée. Au XXe siècle, Stanley Stevens propose une autre loi. Selon lui, un stimulus ~x>0~ donne la sensation $F(x)=k\,x^a$, où ~k>0~ et ~a>0~ sont des constantes. On pose $x^a=\mathrm{e}^{a\ln(x)}$.
   a. Calculer le quotient de ~F(2x)~ par ~F(x)~. Dépend-il de ~x~ ?
   b. Des volontaires ont noté leur sensation. Les données sont fictives.

      | Stimulus $x$ | Sensation |
      | --- | --- |
      | $1$ | $10$ |
      | $2$ | $13.2$ |
      | $4$ | $17.4$ |
      | $8$ | $23.0$ |
      | $16$ | $30.3$ |

      Calculer les différences, puis les quotients, entre deux sensations successives. Quelle loi convient le mieux, celle de Fechner ou celle de Stevens ?
   c. Déterminer ~k~, puis une valeur approchée de ~a~ au centième. Quelle sensation prévoit-on, à l'unité près, pour un stimulus de ~32~ ?
   d. Exprimer $\ln(F(x))$ en fonction de $\ln(x)$. Si l'on place les points d'abscisse $\ln(x)$ et d'ordonnée $\ln(F(x))$, que remarque-t-on ?
