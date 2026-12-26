L'idée : les frappes sont indépendantes, donc on multiplie les probabilités. Un mot précis est très rare. Mais si l'on recommence beaucoup, un évènement rare finit souvent par arriver.

1.
   a. À chaque frappe, A et B ont la probabilité $\dfrac{1}{2}$. Les frappes sont indépendantes : ces probabilités sont les mêmes à chaque niveau.

      ```probtree
      A:1/2
        A:1/2
          A:1/2
          B:1/2
        B:1/2
          A:1/2
          B:1/2
      B:1/2
        A:1/2
          A:1/2
          B:1/2
        B:1/2
          A:1/2
          B:1/2
      ```

   b. On multiplie le long du chemin qui donne ABA :

      $$\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{8}$$

      Le chemin qui donne AAA a la même probabilité. **Les mots ABA et AAA ont tous les deux la probabilité $\dfrac{1}{8}$.** AAA semble moins « au hasard », mais il n'est pas plus rare.

   c. Le contraire de « au moins un A » est « aucun A », c'est-à-dire BBB, de probabilité $\dfrac{1}{8}$. **La probabilité d'obtenir au moins un A est $1-\dfrac{1}{8}=\dfrac{7}{8}$.**

2.
   a. Chaque lettre a la probabilité $\dfrac{1}{26}$, et les frappes sont indépendantes. **La probabilité d'obtenir LE est $\dfrac{1}{26}\times\dfrac{1}{26}=\dfrac{1}{676}$.**
   b. On multiplie quatre fois :

      $$\left(\dfrac{1}{26}\right)^4=\dfrac{1}{456\,976}\approx2.2\times10^{-6}$$

      **La probabilité d'obtenir MATH est $\dfrac{1}{456\,976}$** : environ deux chances sur un million.

   c. **Non.** Chaque lettre de XQZK a aussi la probabilité $\dfrac{1}{26}$ : ce mot a exactement la même probabilité que MATH. **On remarque MATH parce que ce mot a un sens pour nous.** Pour le singe, tous les mots de quatre lettres se valent.

3.
   a. À chaque essai, le singe n'écrit pas MATH avec la probabilité ~1-p~. Pour ne jamais l'écrire, il doit échouer aux ~n~ essais. Les essais sont indépendants : on multiplie ~n~ facteurs égaux à ~1-p~. **On obtient $(1-p)^n$.**
   b. À la calculatrice, pour $n=1\,000\,000$ :

      $$\left(1-\dfrac{1}{456\,976}\right)^{1\,000\,000}\approx0.112$$

      « Écrire MATH au moins une fois » est l'évènement contraire, et ~1-0.112=0.888~. **En un million d'essais, le singe écrit MATH au moins une fois avec la probabilité ~0.888~ environ**, soit près de ~89~ fois sur ~100~.

   c. Une journée compte ~24*3600=86400~ secondes. On divise :

      $$\dfrac{1\,000\,000}{86\,400}\approx11.6$$

      **Il faut un peu moins de ~12~ jours.**

4.
   a. Pour chaque nombre d'essais ~n~, on calcule $1-(1-p)^n$ :

      | Nombre d'essais | Probabilité d'écrire MATH au moins une fois |
      | --- | --- |
      | $100\,000$ | $0.19654$ |
      | $1\,000\,000$ | $0.88789$ |
      | $3\,000\,000$ | $0.99859$ |
      | $5\,000\,000$ | $0.99998$ |

   b. On trouve environ ~0.4999997~ pour $316\,751$ essais, et environ ~0.5000008~ pour $316\,752$ essais. La probabilité augmente avec le nombre d'essais. **C'est donc à partir de $316\,752$ essais que le singe a plus d'une chance sur deux d'avoir écrit MATH.**
   c. On passe d'un terme au suivant en multipliant toujours par ~1-p~. **La suite est géométrique, de raison ~1-p~.** Cette raison est comprise entre ~0~ et ~1~ : la suite est décroissante et **se rapproche de ~0~**.

      La probabilité d'écrire MATH au moins une fois se rapproche donc de ~1~. Mais $(1-p)^n$ n'est jamais égal à ~0~. **En insistant assez, le singe est presque sûr de réussir, sans que ce soit jamais une certitude.**

5.
   a. On multiplie ~36~ facteurs égaux à $\dfrac{1}{26}$. **La probabilité est $\dfrac{1}{26^{36}}$, avec $26^{36}\approx8.7\times10^{50}$.**
   b. Un milliard s'écrit $10^9$. On multiplie le nombre de singes, le nombre d'essais par seconde et le nombre de secondes :

      $$10^9\times10^9\times4.4\times10^{17}=4.4\times10^{35}$$

      **Ils ont fait environ $4.4\times10^{35}$ essais.**

   c. On multiplie ce nombre d'essais par la probabilité de réussir un essai :

      $$\dfrac{4.4\times10^{35}}{8.7\times10^{50}}\approx5.1\times10^{-16}$$

      **La probabilité que l'un des singes ait écrit la phrase, même une seule fois, ne dépasse pas $5.1\times10^{-16}$ environ** : moins d'une chance sur un million de milliards. Écrire la phrase est possible en théorie, mais cela n'arrive jamais en pratique. Un livre entier est encore bien plus improbable.

      Remarque : la calculatrice ne permet pas de calculer $1-\dfrac{1}{26^{36}}$. Elle affiche ~1~, car la différence est trop petite pour elle. C'est pour cela que l'on utilise la propriété admise.
