« Payez en plusieurs fois, seulement ~10~ % de plus ! » Quel est le vrai taux d'un tel crédit ?

On emprunte une somme de ~M~ euros. On la rembourse en ~n~ **mensualités** de ~m~ euros : on verse ~m~ euros chaque mois, la première fois dans un mois. Ici $n\geqslant1$, ~M>0~ et ~m>0~. Chaque mois, la dette augmente de ~t~ fois elle-même : ce sont les intérêts. Elle diminue ensuite de ~m~ euros. Le **taux mensuel** du crédit est le nombre ~t>0~ pour lequel la dette est nulle juste après la dernière mensualité. Le **taux annuel** ~T~ est le taux d'augmentation, en ~12~ mois, d'une dette sur laquelle on ne verse rien : c'est ainsi qu'est calculé le taux affiché dans un contrat de crédit.

On note $D_k$ la dette, en euros, juste après la ~k~-ième mensualité, avec $D_0=M$. On pose ~q=1+t~ et $v=\dfrac{1}{q}$.

1. Exprimer $D_1$, $D_2$ et $D_3$ en fonction de ~q~, ~M~ et ~m~. On admet que les calculs continuent de la même façon jusqu'à $D_n$. Montrer que ~t~ est le taux mensuel du crédit si et seulement si :

   $$v+v^2+\ldots+v^n=\dfrac{M}{m}$$

2. Démontrer que cette équation, d'inconnue ~v~, a une solution dans $]0\,;1[$ si et seulement si ~nm>M~, et que cette solution est alors unique. Interpréter la condition ~nm>M~.
3. Écrire en Python une fonction `taux(M, n, m)` qui renvoie le taux mensuel et le taux annuel du crédit. L'utiliser pour un achat de ~1200~ € payé « ~10~ % de plus », en ~6~ mensualités de ~220~ €, en ~12~ mensualités de ~110~ €, puis en ~24~ mensualités de ~55~ €.
4. Un magasin propose de payer un achat de ~400~ € en quatre fois : ~108~ € le jour de l'achat (~100~ € et ~8~ € de frais), puis ~100~ € dans un mois, dans deux mois et dans trois mois. « Seulement ~2~ % de frais ! » Calculer le taux annuel de ce crédit. Le pourcentage de frais permet-il de comparer deux crédits ?
