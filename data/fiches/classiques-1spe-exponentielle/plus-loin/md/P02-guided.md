Quand ~x~ est grand, qui gagne : $\mathrm{e}^x$ ou $x^{10}$ ? Un tableau de valeurs donne une idée ; seule une démonstration permet de conclure pour toutes les puissances.

1. Premier duel.
   a. Compléter le tableau à la calculatrice (deux chiffres après le point, en écriture scientifique).

      | $x$ | $x^{10}$ | $\mathrm{e}^x$ |
      | --- | --- | --- |
      | $2$ | $\ldots$ | $\ldots$ |
      | $10$ | $\ldots$ | $\ldots$ |
      | $35$ | $\ldots$ | $\ldots$ |
      | $36$ | $\ldots$ | $\ldots$ |
      | $50$ | $\ldots$ | $\ldots$ |

   b. Que penserait-on en s'arrêtant à ~x=10~ ? Que suggère la suite du tableau ?
2. Contre ~x^2~. Dans cette question, ~x>=0~.
   a. Étudier les variations de $f(x)=\mathrm{e}^x-x$ sur $[0\,;+\infty[$. En déduire que $\mathrm{e}^x>x$.
   b. En dérivant $g(x)=\mathrm{e}^x-\dfrac{x^2}{2}$, démontrer que $\mathrm{e}^x>\dfrac{x^2}{2}$.
   c. Démontrer de la même façon que $\mathrm{e}^x>\dfrac{x^3}{6}$. En déduire que, pour tout ~x>0~ :

      $$\dfrac{\mathrm{e}^x}{x^2}>\dfrac{x}{6}$$

   d. **Une définition.** On dit qu'une fonction **tend vers $+\infty$** quand ~x~ tend vers $+\infty$ si, quel que soit le nombre ~A>0~ choisi, même énorme, la fonction dépasse ~A~ dès que ~x~ est assez grand, et reste ensuite au-dessus de ~A~.

      *Exemple.* La fonction carré tend vers $+\infty$. Pour ~A=10000~, on a ~x^2>10000~ dès que ~x>100~. Pour ~A>0~ quelconque, on a ~x^2>A~ dès que $x>\sqrt{A}$. Au contraire, $x\mapsto5-\dfrac{1}{x}$ augmente sans cesse pour ~x>0~, mais ne dépasse jamais ~5~ : elle ne tend pas vers $+\infty$.

      Soit ~A>0~. Démontrer que $\dfrac{\mathrm{e}^x}{x^2}>A$ dès que ~x>=6A~. Conclure.
3. Contre toutes les puissances. Soit ~n>=1~ un entier et ~x>0~.
   a. Dans l'inégalité $\mathrm{e}^t>t$, vraie pour ~t>=0~, on prend $t=\dfrac{x}{n+1}$. En élevant les deux membres à la puissance ~n+1~, démontrer que :

      $$\mathrm{e}^x>\dfrac{x^{n+1}}{(n+1)^{n+1}}$$

   b. En déduire que :

      $$\dfrac{\mathrm{e}^x}{x^n}>\dfrac{x}{(n+1)^{n+1}}$$

      Soit ~A>0~. À partir de quelle valeur de ~x~ est-on sûr que $\dfrac{\mathrm{e}^x}{x^n}>A$ ? Conclure.
   c. Démontrer que $0<x^n\,\mathrm{e}^{-x}<\dfrac{(n+1)^{n+1}}{x}$. Que devient $x^n\,\mathrm{e}^{-x}$ quand ~x~ devient très grand ?
4. Retour à ~x^{10}~.
   a. À partir de quelle valeur de ~x~ la question 3) garantit-elle que $\mathrm{e}^x>x^{10}$ ?
   b. Soit $h(x)=\dfrac{\mathrm{e}^x}{x^{10}}$ pour ~x>0~. Démontrer que $h'(x)=\dfrac{(x-10)\,\mathrm{e}^x}{x^{11}}$. En déduire que $\mathrm{e}^x>x^{10}$ dès que ~x>=36~. Comparer avec la question a).
