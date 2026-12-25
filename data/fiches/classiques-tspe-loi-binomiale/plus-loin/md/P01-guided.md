Une coquille dans une page, une panne, un accident : à chaque essai, l'évènement est rare, mais il y a beaucoup d'essais. Combien de fois se produit-il ? La loi binomiale répond, avec des calculs lourds. On va la remplacer par une loi plus simple, qui porte le nom du mathématicien français Siméon Denis Poisson (1781-1840).

1. **Observer.** Soit ~n~ un entier, $n\geqslant3$. On répète ~n~ fois, de façon identique et indépendante, une épreuve dont le succès a la probabilité $\dfrac{2}{n}$. On note $X_n$ le nombre de succès. Plus ~n~ est grand, plus il y a d'essais, et plus le succès est rare à chaque essai.
   a. Quelle est la loi de $X_n$ ?
   b. Avec la calculatrice, compléter les colonnes ~n=10~ et ~n=1000~ de ce tableau, qui donne $P(X_n=k)$ (arrondir à $10^{-4}$ près).

      | $k$ | $n=10$ | $n=100$ | $n=1000$ |
      | --- | --- | --- | --- |
      | $0$ | | $0.1326$ | |
      | $1$ | | $0.2707$ | |
      | $2$ | | $0.2734$ | |
      | $3$ | | $0.1823$ | |
      | $4$ | | $0.0902$ | |

   c. Que semblent devenir ces probabilités quand ~n~ devient très grand ?
2. **Aucun succès.** Dans la suite, $\lambda$ (« lambda ») est un réel strictement positif fixé. Pour tout entier $n>\lambda$, la variable aléatoire $X_n$ suit la loi $\mathcal{B}\left(n\,;\dfrac{\lambda}{n}\right)$. La question 1) est le cas $\lambda=2$.
   a. Justifier que $0<\dfrac{\lambda}{n}<1$, puis exprimer $P(X_n=0)$ en fonction de ~n~ et de $\lambda$.
   b. Pour ~h>-1~ et $h\neq0$, écrire $\dfrac{\ln(1+h)}{h}$ comme un taux de variation de la fonction $\ln$ en ~1~. En déduire que :

      $$\lim\limits_{h \to 0} \dfrac{\ln(1+h)}{h}=1$$

   c. On pose $h=-\dfrac{\lambda}{n}$. Montrer que :

      $$\ln\left(P(X_n=0)\right)=-\lambda\times\dfrac{\ln(1+h)}{h}$$

   d. En déduire que :

      $$\lim\limits_{n \to +\infty} P(X_n=0)=e^{-\lambda}$$

3. **D'un nombre de succès au suivant.** Soit ~k~ un entier naturel fixé. On prend un entier ~n~ tel que $n>k$ et $n>\lambda$.
   a. On rappelle que $\binom{n}{k}=\dfrac{n!}{k!(n-k)!}$. Montrer que :

      $$\dfrac{P(X_n=k+1)}{P(X_n=k)}=\dfrac{n-k}{k+1}\times\dfrac{\lambda}{n-\lambda}$$

   b. Déterminer la limite de $\dfrac{n-k}{n-\lambda}$ quand ~n~ tend vers $+\infty$. En déduire que le quotient de la question 3) a) tend vers $\dfrac{\lambda}{k+1}$.
   c. Démontrer par récurrence que, pour tout entier naturel ~k~ :

      $$\lim\limits_{n \to +\infty} P(X_n=k)=e^{-\lambda}\times\dfrac{\lambda^k}{k!}$$

4. **Une loi nouvelle.** On dit qu'une variable aléatoire ~Y~ suit la **loi de Poisson** de paramètre $\lambda$ si ses valeurs sont tous les entiers naturels ~0~, ~1~, ~2~, … et si, pour tout entier naturel ~k~ :

   $$P(Y=k)=e^{-\lambda}\times\dfrac{\lambda^k}{k!}$$

   Contrairement à une variable binomiale, ~Y~ peut prendre une infinité de valeurs. On admet que la somme $P(Y=0)+P(Y=1)+\ldots+P(Y=m)$ tend vers ~1~ quand l'entier ~m~ tend vers $+\infty$ : on peut donc encore utiliser l'évènement contraire. On admet aussi que $\lambda$ est la valeur moyenne de ~Y~ : c'est le nombre moyen d'évènements.

   a. Pour $\lambda=2$, calculer $P(Y=k)$ pour ~k~ de ~0~ à ~4~ (arrondir à $10^{-4}$ près). Comparer avec le tableau de la question 1).
   b. D'après la question 3), par quelle loi peut-on remplacer la loi $\mathcal{B}\left(n\,;\dfrac{\lambda}{n}\right)$ quand ~n~ est grand ?
5. **Les coups de pied de cheval.** En 1898, Ladislaus von Bortkiewicz publie ~200~ relevés. Chacun donne le nombre de soldats tués par un coup de pied de cheval, en un an, dans un corps d'armée prussien.

   | Nombre de morts | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | Nombre de relevés | $109$ | $65$ | $22$ | $3$ | $1$ |

   a. Calculer le nombre moyen de morts par relevé.
   b. On choisit ce nombre pour $\lambda$, et ~Y~ suit la loi de Poisson de paramètre $\lambda$. Calculer les effectifs théoriques $200\times P(Y=k)$ pour ~k~ de ~0~ à ~4~ (arrondir à ~0.1~ près). Comparer avec le relevé.
   c. Pourquoi une loi de Poisson convient-elle à cette situation ? A-t-on eu besoin de connaître le nombre de soldats ?
6. **Les coquilles d'un livre.** Un livre de ~300~ pages contient ~300~ coquilles. Chacune a la même probabilité de se trouver sur chacune des pages, indépendamment des autres. On ouvre le livre à une page fixée à l'avance, et on note ~T~ le nombre de coquilles de cette page.
   a. Justifier que ~T~ suit la loi $\mathcal{B}\left(300\,;\dfrac{1}{300}\right)$. Quel est le paramètre $\lambda$ de la loi de Poisson qui la remplace ?
   b. Calculer la probabilité que la page n'ait aucune coquille, avec la loi exacte de ~T~, puis avec la loi de Poisson (arrondir à $10^{-4}$ près).
   c. Faire de même pour la probabilité que la page ait au moins ~3~ coquilles. Montrer que la loi de Poisson donne $1-\dfrac{5}{2e}$.
   d. Il y a autant de coquilles que de pages. À combien de pages sans coquille peut-on s'attendre, environ ?
