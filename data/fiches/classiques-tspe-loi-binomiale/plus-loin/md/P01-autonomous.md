Une coquille dans une page, une panne, un accident : à chaque essai, l'évènement est rare, mais il y a beaucoup d'essais. Pour compter ces évènements, on va remplacer la loi binomiale par une loi plus simple, qui porte le nom du mathématicien français Siméon Denis Poisson (1781-1840).

Soit $\lambda$ (« lambda ») un réel strictement positif fixé. Pour tout entier $n>\lambda$, la variable aléatoire $X_n$ suit la loi $\mathcal{B}\left(n\,;\dfrac{\lambda}{n}\right)$. Plus ~n~ est grand, plus il y a d'essais, et plus le succès est rare à chaque essai. Pour $\lambda=2$, la calculatrice donne ces valeurs de $P(X_n=k)$ :

| $k$ | $n=10$ | $n=100$ | $n=1000$ |
| --- | --- | --- | --- |
| $0$ | $0.1074$ | $0.1326$ | $0.1351$ |
| $1$ | $0.2684$ | $0.2707$ | $0.2707$ |
| $2$ | $0.3020$ | $0.2734$ | $0.2709$ |
| $3$ | $0.2013$ | $0.1823$ | $0.1806$ |
| $4$ | $0.0881$ | $0.0902$ | $0.0902$ |

1. **Les limites.** Démontrer que, pour tout entier naturel ~k~ fixé :

   $$\lim\limits_{n \to +\infty} P(X_n=k)=e^{-\lambda}\times\dfrac{\lambda^k}{k!}$$

   On pourra d'abord traiter le cas ~k=0~ : calculer le logarithme de $P(X_n=0)$, poser $h=-\dfrac{\lambda}{n}$ et utiliser un taux de variation de la fonction $\ln$ en ~1~. On pourra ensuite étudier le quotient $\dfrac{P(X_n=k+1)}{P(X_n=k)}$, puis raisonner par récurrence sur ~k~.
2. **Les coups de pied de cheval.** On dit qu'une variable aléatoire ~Y~ suit la **loi de Poisson** de paramètre $\lambda$ si ses valeurs sont tous les entiers naturels ~0~, ~1~, ~2~, … et si, pour tout entier naturel ~k~ :

   $$P(Y=k)=e^{-\lambda}\times\dfrac{\lambda^k}{k!}$$

   Contrairement à une variable binomiale, ~Y~ peut prendre une infinité de valeurs. On admet que la somme $P(Y=0)+P(Y=1)+\ldots+P(Y=m)$ tend vers ~1~ quand l'entier ~m~ tend vers $+\infty$ : on peut donc encore utiliser l'évènement contraire. On admet aussi que $\lambda$ est la valeur moyenne de ~Y~ : c'est le nombre moyen d'évènements. D'après la question 1), quand ~n~ est grand, cette loi peut remplacer la loi $\mathcal{B}\left(n\,;\dfrac{\lambda}{n}\right)$.

   En 1898, Ladislaus von Bortkiewicz publie ~200~ relevés. Chacun donne le nombre de soldats tués par un coup de pied de cheval, en un an, dans un corps d'armée prussien.

   | Nombre de morts | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | Nombre de relevés | $109$ | $65$ | $22$ | $3$ | $1$ |

   Comparer ce relevé avec les effectifs $200\times P(Y=k)$ que donne une loi de Poisson dont le paramètre est le nombre moyen de morts par relevé. Expliquer pourquoi une telle loi convient à cette situation.
3. **Les coquilles d'un livre.** Un livre de ~300~ pages contient ~300~ coquilles. Chacune a la même probabilité de se trouver sur chacune des pages, indépendamment des autres. On note ~T~ le nombre de coquilles d'une page fixée à l'avance. Calculer la probabilité que cette page n'ait aucune coquille, puis la probabilité qu'elle en ait au moins ~3~ : d'abord avec la loi exacte de ~T~, ensuite avec une loi de Poisson (arrondir à $10^{-4}$ près). À combien de pages sans coquille peut-on s'attendre, environ ?
