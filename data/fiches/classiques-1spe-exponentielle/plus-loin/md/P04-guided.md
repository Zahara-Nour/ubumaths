La calculatrice affiche $\mathrm{e}\approx2.718281828$. Ces décimales sont-elles celles d'une fraction ?

**Rationnel, irrationnel.** Un nombre positif est **rationnel** s'il peut s'écrire $\dfrac{p}{q}$, où ~p~ et ~q~ sont des entiers et ~q>=1~. *Exemples.* $0.75=\dfrac{3}{4}$ et $0.333\ldots=\dfrac{1}{3}$ sont rationnels. Un nombre qui ne peut s'écrire sous cette forme pour aucun choix de ~p~ et ~q~ est **irrationnel** : c'est le cas de $\sqrt{2}$.

**Factorielle.** Pour un entier ~n>=1~, le nombre ~n!~ (lire « factorielle ~n~ ») est le produit de tous les entiers de ~1~ à ~n~. Par convention, $0!=1$. *Exemple.* $4!=1\times2\times3\times4=24$.

On pose $S_n=1+\dfrac{1}{1!}+\dfrac{1}{2!}+\ldots+\dfrac{1}{n!}$. On **admet** que $S_n$ est très proche de $\mathrm{e}$ : pour tout entier ~n>=1~,

$$0<\mathrm{e}-S_n\leqslant\dfrac{3}{(n+1)!}$$

1. Un entier caché.
   a. Calculer $S_4$ sous forme de fraction, puis vérifier que $4!\times S_4=65$.
   b. Soit ~k~ un entier compris entre ~0~ et ~n~. Expliquer pourquoi $\dfrac{n!}{k!}$ est un entier. On pourra commencer par $\dfrac{6!}{4!}$.
   c. En déduire que $n!\times S_n$ est un entier pour tout ~n>=1~.
2. Avec ~n=4~.
   a. En multipliant l'encadrement admis par ~4!~, démontrer que :

      $$0<24\,\mathrm{e}-65\leqslant\dfrac{3}{5}$$

   b. En déduire que $24\,\mathrm{e}$ n'est pas un entier.
   c. Expliquer pourquoi $\mathrm{e}$ ne peut pas être une fraction de dénominateur ~6~. Quels autres dénominateurs peut-on écarter de la même façon ?
3. Tous les dénominateurs à la fois.

   **Le raisonnement par l'absurde.** Pour démontrer qu'une affirmation est fausse, on suppose qu'elle est vraie et on en tire des conséquences, jusqu'à une contradiction, c'est-à-dire une impossibilité. La supposition de départ était donc fausse.

   *Exemple.* Démontrons qu'il n'existe pas d'entier plus grand que tous les autres. Supposons qu'il en existe un, noté ~N~. Alors ~N+1~ est un entier plus grand que ~N~ : c'est une contradiction. Un tel entier n'existe donc pas.

   On suppose que $\mathrm{e}$ est rationnel : $\mathrm{e}=\dfrac{p}{q}$, où ~p~ et ~q~ sont des entiers et ~q>=1~. On choisit un entier ~n~ tel que ~n>=3~ et ~n>=q~.

   a. Expliquer pourquoi $n!\times\mathrm{e}$ est alors un entier.
   b. Démontrer que :

      $$0<n!\times\mathrm{e}-n!\times S_n\leqslant\dfrac{3}{n+1}<1$$

   c. Trouver la contradiction et conclure.
4. Raisonner par l'absurde pour démontrer que $1+\mathrm{e}$, $\dfrac{\mathrm{e}}{2}$ et $\dfrac{1}{\mathrm{e}}$ sont irrationnels.
5. Comparer à la calculatrice $\dfrac{193}{71}$ et $\mathrm{e}$. Une calculatrice qui n'affiche que quatre décimales permet-elle de savoir si ces deux nombres sont égaux ? Et la question 3) ?
