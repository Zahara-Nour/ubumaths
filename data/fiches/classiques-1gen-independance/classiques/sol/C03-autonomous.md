L'idée : les frappes sont indépendantes, donc on multiplie les probabilités. Un mot précis est très rare. Mais si l'on recommence beaucoup, un évènement rare finit souvent par arriver.

1.
   a. Chaque lettre a la probabilité $\dfrac{1}{26}$, et les quatre frappes sont indépendantes :

      $$\left(\dfrac{1}{26}\right)^4=\dfrac{1}{456\,976}\approx2.2\times10^{-6}$$

      **La probabilité d'obtenir MATH est $\dfrac{1}{456\,976}$** : environ deux chances sur un million.

   b. **Non.** Chaque lettre de XQZK a aussi la probabilité $\dfrac{1}{26}$ : ce mot a exactement la même probabilité que MATH. **On remarque MATH parce que ce mot a un sens pour nous.**

2. On note $p=\dfrac{1}{456\,976}$ la probabilité d'écrire MATH en un essai.
   a. À chaque essai, le singe n'écrit pas MATH avec la probabilité ~1-p~. Les ~n~ essais sont indépendants : on multiplie ~n~ facteurs égaux à ce nombre. **La probabilité de ne jamais écrire MATH en ~n~ essais est $(1-p)^n$.**
   b. À la calculatrice, pour $n=1\,000\,000$ :

      $$\left(1-\dfrac{1}{456\,976}\right)^{1\,000\,000}\approx0.112$$

      « Écrire MATH au moins une fois » est l'évènement contraire, et ~1-0.112=0.888~. **En un million d'essais, le singe écrit MATH au moins une fois avec la probabilité ~0.888~ environ.**

   c. Une journée compte ~24*3600=86400~ secondes. On divise :

      $$\dfrac{1\,000\,000}{86\,400}\approx11.6$$

      **Il faut un peu moins de ~12~ jours.**

3. La probabilité d'écrire MATH au moins une fois en ~n~ essais est $1-(1-p)^n$. Elle augmente avec ~n~ : plus on fait d'essais, plus on a de chances. On cherche donc deux milliers consécutifs qui encadrent la probabilité voulue.
   a. À la calculatrice :

      | Nombre d'essais | Probabilité |
      | --- | --- |
      | $300\,000$ | $0.4813$ |
      | $316\,000$ | $0.4992$ |
      | $317\,000$ | $0.5003$ |

      **Il faut $317\,000$ essais, en nombre entier de milliers.** Si l'on cherche à l'unité près, on trouve que $316\,752$ essais suffisent, mais pas $316\,751$.

   b. On continue :

      | Nombre d'essais | Probabilité |
      | --- | --- |
      | $2\,000\,000$ | $0.98743$ |
      | $2\,104\,000$ | $0.98999$ |
      | $2\,105\,000$ | $0.99001$ |

      **Il faut $2\,105\,000$ essais, en nombre entier de milliers.** À l'unité près, on trouve $2\,104\,450$ essais. À un essai par seconde, cela fait un peu plus de ~24~ jours.

   c. La suite de terme général $(1-p)^n$ est géométrique, et sa raison ~1-p~ est comprise entre ~0~ et ~1~. Elle est décroissante et se rapproche de ~0~, mais elle n'est jamais égale à ~0~. **En insistant assez, le singe est presque sûr de réussir, sans que ce soit jamais une certitude.**

4.
   a. On multiplie ~36~ facteurs égaux à $\dfrac{1}{26}$. **La probabilité est $\dfrac{1}{26^{36}}$, avec $26^{36}\approx8.7\times10^{50}$.**
   b. Un milliard s'écrit $10^9$. On multiplie le nombre de singes, le nombre d'essais par seconde et le nombre de secondes :

      $$10^9\times10^9\times4.4\times10^{17}=4.4\times10^{35}$$

      **Ils ont fait environ $4.4\times10^{35}$ essais.**

   c. On multiplie ce nombre d'essais par la probabilité de réussir un essai :

      $$\dfrac{4.4\times10^{35}}{8.7\times10^{50}}\approx5.1\times10^{-16}$$

      La probabilité que l'un des singes ait écrit la phrase, même une seule fois, ne dépasse pas $5.1\times10^{-16}$ environ. C'est moins d'une chance sur un million de milliards. **Non, les singes n'ont aucune chance raisonnable d'avoir écrit la phrase** : c'est possible en théorie, mais cela n'arrive jamais en pratique. Un livre entier est encore bien plus improbable.

      Remarque : la calculatrice ne permet pas de calculer $1-\dfrac{1}{26^{36}}$. Elle affiche ~1~, car la différence est trop petite pour elle. C'est pour cela que l'on utilise la propriété admise.
