La **règle de L'Hôpital** porte le nom du marquis de L'Hôpital, auteur du premier manuel de calcul différentiel (1696), qui la devait à Jean Bernoulli. Elle utilise les dérivées pour étudier certains quotients.

Sources : G. de L'Hôpital, Analyse des infiniment petits pour l'intelligence des lignes courbes, 1696 ; correspondance de Jean Bernoulli, publiée en 1955.

**Limite en un nombre.** Soit ~a~ un nombre et ~q~ une fonction définie près de ~a~, mais pas forcément en ~a~. Si $q(x)$ se rapproche autant qu'on veut d'un nombre ~L~ quand ~x~ se rapproche de ~a~ sans être égal à ~a~, on dit que ~L~ est la **limite** de ~q~ en ~a~, et on écrit :

$$\lim_{x\to a}q(x)=L$$

Par exemple, $\lim_{x\to3}(x^2+1)=10$. Un nombre dérivé est une limite : en posant ~x=a+h~ dans le taux de variation, on obtient :

$$f'(a)=\lim_{x\to a}\dfrac{f(x)-f(a)}{x-a}$$

**Limite d'un quotient.** On admet la propriété suivante : si $f(x)$ se rapproche de ~L~ et si $g(x)$ se rapproche d'un nombre ~M~ **différent de ~0~**, alors $\dfrac{f(x)}{g(x)}$ se rapproche de $\dfrac{L}{M}$.

**La forme $\dfrac{0}{0}$.** Si $f(x)$ et $g(x)$ se rapprochent tous les deux de ~0~, cette propriété ne s'applique plus et tout est possible. Quand ~x~ se rapproche de ~0~, les quotients $\dfrac{5x}{x}$ et $\dfrac{x^2}{x}$ sont tous deux de cette forme ; pourtant le premier vaut toujours ~5~, et le second, égal à ~x~, se rapproche de ~0~. On dit que $\dfrac{0}{0}$ est une **forme indéterminée**.

1. La règle simple. Soit ~f~ et ~g~ deux fonctions dérivables sur un intervalle contenant ~a~, telles que ~f(a)=g(a)=0~ et $g'(a)\neq0$. On admet que ~g(x)~ ne s'annule pas quand ~x~ est assez proche de ~a~ et différent de ~a~.
   a. En divisant le numérateur et le dénominateur par ~x-a~, démontrer que, pour ces nombres ~x~ :

      $$\dfrac{f(x)}{g(x)}=\dfrac{f(x)-f(a)}{x-a}\div\dfrac{g(x)-g(a)}{x-a}$$

   b. En déduire la règle : $\lim_{x\to a}\dfrac{f(x)}{g(x)}=\dfrac{f'(a)}{g'(a)}$.
2. Premiers exemples.
   a. Vérifier que $\dfrac{x^2+x-6}{x^2-4}$ est de la forme $\dfrac{0}{0}$ en ~2~, puis déterminer sa limite en ~2~ avec la règle.
   b. Contrôler ce résultat sans la règle, en factorisant le numérateur et le dénominateur par ~x-2~.
   c. Déterminer $\lim_{x\to1}\dfrac{\sqrt{x}-1}{x^3-1}$.
   d. Soit ~n~ et ~m~ deux entiers strictement positifs. Déterminer $\lim_{x\to1}\dfrac{x^n-1}{x^m-1}$.
3. Un piège. Déterminer la limite en ~1~ de $\dfrac{x+1}{x+2}$. Quel nombre obtient-on si l'on remplace le numérateur et le dénominateur par leurs dérivées ? Pourquoi la règle ne s'applique-t-elle pas ?
4. La règle générale. Quand $g'(a)=0$, la règle simple ne dit rien. Soit ~f~ et ~g~ deux fonctions dérivables sur un intervalle contenant ~a~, telles que ~f(a)=g(a)=0~. On suppose que ~g~ et ~g'~ ne s'annulent pas près de ~a~, sauf peut-être en ~a~.

   On admet le **théorème de Rolle** : si une fonction dérivable prend la même valeur en deux nombres, alors sa dérivée s'annule en au moins un nombre strictement compris entre les deux. (Entre deux points de même hauteur, la courbe a une tangente horizontale.)

   On choisit un nombre ~x~ proche de ~a~ et différent de ~a~. Ce nombre est **fixé** : ~f(x)~ et ~g(x)~ sont donc des constantes. On considère la fonction ~k~ de la variable ~t~ définie par :

   $$k(t)=f(t)\times g(x)-g(t)\times f(x)$$

   a. Calculer $k(a)$ et $k(x)$.
   b. Calculer $k'(t)$. En déduire qu'il existe un nombre ~c~ strictement compris entre ~a~ et ~x~ tel que :

      $$\dfrac{f(x)}{g(x)}=\dfrac{f'(c)}{g'(c)}$$

   c. On suppose que $\dfrac{f'(t)}{g'(t)}$ a pour limite ~L~ quand ~t~ se rapproche de ~a~. De quel nombre se rapproche ~c~ quand ~x~ se rapproche de ~a~ ? En déduire que $\lim_{x\to a}\dfrac{f(x)}{g(x)}=L$.
5. La règle générale en action.
   a. Soit ~f(x)=x^3-3x+2~ et ~g(x)=x^2-2x+1~. Vérifier que ~f(1)=g(1)=0~ et que ~f'(1)=g'(1)=0~. Simplifier $\dfrac{f'(x)}{g'(x)}$ pour $x\neq1$, puis en déduire $\lim_{x\to1}\dfrac{f(x)}{g(x)}$.
   b. Développer ~(x-1)^2*(x+2)~, puis contrôler ce résultat sans la règle.
   c. Soit $f(x)=2\sqrt{x}-x-1$ et ~g(x)=(x-1)^2~, pour ~x>0~. En utilisant l'égalité $x-1=(\sqrt{x}-1)(\sqrt{x}+1)$, démontrer que, pour $x\neq1$ :

      $$\dfrac{f'(x)}{g'(x)}=-\dfrac{1}{2\sqrt{x}(1+\sqrt{x})}$$

   d. En déduire $\lim_{x\to1}\dfrac{2\sqrt{x}-x-1}{(x-1)^2}$.
