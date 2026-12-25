Tout le monde connaît $(a+b)^2=a^2+2ab+b^2$. On cherche une formule pour $(a+b)^n$, où ~n~ est un entier, $n\geqslant1$, et où ~a~ et ~b~ sont deux réels. On l'appelle la **formule du binôme de Newton** :

$$\begin{align*} (a+b)^n &= \dbinom{n}{0}b^n+\dbinom{n}{1}ab^{n-1}+\ldots \\ &+\dbinom{n}{k}a^kb^{n-k}+\ldots+\dbinom{n}{n}a^n \end{align*}$$

Le nombre placé devant $a^kb^{n-k}$ s'appelle le **coefficient** de ce terme.

1. S'échauffer.
   a. Développer $(a+b)^3$ à partir de $(a+b)^2$.
   b. Vérifier la formule du binôme pour ~n=2~ et ~n=3~.
2. Une preuve par dénombrement. On écrit $(a+b)^n=(a+b)\times(a+b)\times\ldots\times(a+b)$, avec ~n~ facteurs. Quand on développe sans rien regrouper, on choisit dans chaque facteur soit ~a~, soit ~b~, et on multiplie les lettres choisies.
   a. Combien de produits obtient-on ? À quelle condition un produit est-il égal à $a^kb^{n-k}$ ?
   b. En déduire la formule du binôme.
3. Une preuve par récurrence. On suppose la formule vraie pour un entier $n\geqslant1$, et on développe $(a+b)^{n+1}=a(a+b)^n+b(a+b)^n$.
   a. Soit ~k~ un entier de ~1~ à ~n~. Montrer que le coefficient de $a^kb^{n+1-k}$ est $\dbinom{n}{k-1}+\dbinom{n}{k}$.
   b. Terminer la preuve.
4. S'en servir.
   a. Développer $(x+2)^5$.
   b. Quel est le coefficient de $x^3$ dans le développement de $(2x-1)^6$ ?
   c. Calculer $11^4$ et $11^5$. Comparer leurs chiffres aux lignes ~4~ et ~5~ du triangle de Pascal, et expliquer.
   d. Écrire $1.01^{10}=(0.01+1)^{10}$ et calculer à la main la somme des quatre premiers termes de la formule. Comparer avec la calculatrice.
5. Des sommes de coefficients.
   a. Calculer $\dbinom{n}{0}+\dbinom{n}{1}+\ldots+\dbinom{n}{n}$. Que compte cette somme, pour un ensemble à ~n~ éléments ?
   b. En choisissant $a=-1$ et ~b=1~, montrer qu'un ensemble à ~n~ éléments, avec $n\geqslant1$, a autant de parties dont le nombre d'éléments est pair que de parties dont le nombre d'éléments est impair.
   c. On pose $f(x)=(1+x)^n$. Écrire $f'(x)$ de deux façons, puis montrer que :

      $$\dbinom{n}{1}+2\dbinom{n}{2}+\ldots+n\times\dbinom{n}{n}=n\,2^{n-1}$$

      En déduire le nombre moyen d'éléments d'une partie, toutes les parties étant équiprobables.
6. Un nombre presque entier.
   a. On pose $S=(2+\sqrt{3})^{10}+(2-\sqrt{3})^{10}$. Développer les deux puissances et montrer que ~S~ est un entier.
   b. Calculer ~S~.
   c. On donne $\sqrt{3}>1.73$. Montrer que $0<(2-\sqrt{3})^{10}<10^{-5}$. Que peut-on dire des premiers chiffres après la virgule de $(2+\sqrt{3})^{10}$ ?
