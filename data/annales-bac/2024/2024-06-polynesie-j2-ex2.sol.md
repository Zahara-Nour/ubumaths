*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse b).**

   L'équation est de la forme $y'=ay+b$ avec $a=-3$ et $b=7$. La fonction constante égale à $\dfrac{7}{3}$ est une solution, car $-3\times\dfrac{7}{3}+7=0$. Les solutions sont donc les fonctions :

   $$x\mapsto C\,\mathrm{e}^{-3x}+\dfrac{7}{3},\quad\text{où }C\in\mathbb{R}.$$

   La condition $f(0)=1$ donne $C+\dfrac{7}{3}=1$, d'où $C=-\dfrac{4}{3}$. Pour tout réel $x$ :

   $$f(x)=-\dfrac{4}{3}\,\mathrm{e}^{-3x}+\dfrac{7}{3}.$$
2. **Réponse c) : $5\leqslant I\leqslant10$.**

   La fonction $f$ est continue et positive sur $[1\,;\,5]$. L'intégrale $I$ est donc l'aire, en unités d'aire, du domaine situé entre l'axe des abscisses et la courbe, entre $x=1$ et $x=5.$ On encadre cette aire par des rectangles de largeur $1$, à l'aide du graphique.

   | Intervalle | $f(x)$ est au moins | $f(x)$ est au plus |
   | :---: | :---: | :---: |
   | $[1\,;\,2]$ | $3$ | $3{,}5$ |
   | $[2\,;\,3]$ | $1{,}5$ | $3$ |
   | $[3\,;\,4]$ | $1$ | $2$ |
   | $[4\,;\,5]$ | $0{,}5$ | $1$ |

   En ajoutant les aires des rectangles, on obtient $6\leqslant I\leqslant9{,}5$. Donc $5\leqslant I\leqslant10$.
3. **Réponse b) : $8{,}3$.**

   La fonction $g$ est une primitive de $g'$ sur $\mathbb{R}$, donc :

   $$\displaystyle\int_0^2g'(x)\,\mathrm{d}x=g(2)-g(0)$$

   Or $g(2)=2^2\times\ln\left(2^2+4\right)=4\ln(8)$ et $g(0)=0.$ L'intégrale vaut donc $4\ln(8)$. À la calculatrice, $4\ln(8)\approx8{,}3$.
4. **Réponse d) : $\dbinom{31}{5}$.**

   Dans un groupe, l'ordre des élèves ne compte pas et un élève ne peut pas être choisi deux fois. Un groupe de 5 élèves est donc une combinaison de 5 éléments parmi 31. Il y en a $\dbinom{31}{5}$.
5. **Réponse a) : $\dbinom{20}{3}\times\dbinom{11}{2}$.**

   Pour former un tel groupe, on choisit d'abord 3 élèves parmi les 20 qui suivent la spécialité SES : il y a $\dbinom{20}{3}$ façons de le faire.

   On choisit ensuite les 2 autres élèves parmi les $10+1=11$ qui ne suivent pas la spécialité SES : il y a $\dbinom{11}{2}$ façons de le faire.

   D'après le principe multiplicatif, le nombre de groupes est le produit $\dbinom{20}{3}\times\dbinom{11}{2}$.
