Une personne reçoit un test de dépistage positif. Elle en fait un second, positif aussi. Peut-elle être sûre d'être malade ? Tout dépend d'une hypothèse, l'**indépendance**, qu'il faut d'abord comprendre.

**La notion : deux évènements indépendants.** Soit ~A~ et ~B~ deux évènements de probabilités non nulles. Ils sont **indépendants** quand savoir que ~A~ est réalisé ne change pas la probabilité de ~B~ :

$$P_A(B)=P(B)$$

On sait que $P(A\cap B)=P(A)\times P_A(B)$. Dire que ~A~ et ~B~ sont indépendants revient donc à dire que :

$$P(A\cap B)=P(A)\times P(B)$$

*Exemple.* On lance un dé équilibré : on suppose que les six faces sont équiprobables. Soit ~A~ « le résultat est pair » et ~B~ « le résultat est au moins ~5~ ».

- ~A~ est réalisé par ~2~, ~4~ et ~6~ : $P(A)=\dfrac{3}{6}=\dfrac{1}{2}$.
- ~B~ est réalisé par ~5~ et ~6~ : $P(B)=\dfrac{2}{6}=\dfrac{1}{3}$.
- $A\cap B$ est réalisé seulement par ~6~ : $P(A\cap B)=\dfrac{1}{6}$.

Or $\dfrac{1}{2}\times\dfrac{1}{3}=\dfrac{1}{6}$ : ~A~ et ~B~ sont indépendants. On le voit aussi directement. Parmi les trois résultats pairs, un seul est au moins ~5~, donc $P_A(B)=\dfrac{1}{3}$. C'est bien $P(B)$ : savoir que le résultat est pair n'apprend rien sur ~B~.

**La maladie et le test.** Les données sont imaginaires. Une maladie touche ~1~ % d'une population. Un test a une sensibilité de ~0.9~ : parmi les malades, il est positif ~9~ fois sur ~10~. Il a une spécificité de ~0.9~ : parmi les non malades, il est négatif ~9~ fois sur ~10~. On choisit une personne au hasard dans cette population. On note ~M~ « la personne est malade » et $T_1$ « son premier test est positif ».

On raisonne sur ~10000~ personnes, avec les effectifs attendus **en moyenne** : ils ne sont pas toujours entiers.

**L'hypothèse sur le second test.** Le second test a la même sensibilité et la même spécificité que le premier. On note $T_2$ « le second test est positif ». On suppose que ses erreurs sont indépendantes de celles du premier, **parmi les malades, et aussi parmi les non malades**. Voici ce que cela veut dire.

- Parmi les malades, le second test est positif ~9~ fois sur ~10~, que le premier ait été positif ou négatif. Par exemple, sur ~50~ malades déjà positifs une fois, on attend $50\times0.9=45$ seconds tests positifs.
- Parmi les non malades, le second test est positif ~1~ fois sur ~10~, que le premier ait été positif ou négatif. Par exemple, sur ~50~ non malades déjà positifs une fois, on attend $50\times0.1=5$ seconds tests positifs.

1. S'entraîner avec le dé. Les évènements « le résultat est pair » et « le résultat est au moins ~4~ » sont-ils indépendants ? Expliquer ce que la première information change pour la seconde.
2. Des tests positifs à la suite. On ne fait passer le test suivant qu'aux personnes dont tous les tests précédents sont positifs.
   a. Calculer la probabilité que la personne soit malade quand son premier test est positif.
   b. Calculer cette probabilité après deux tests positifs, puis après trois. On garde la même hypothèse pour le troisième test.
3. L'hypothèse à la loupe.
   a. On imagine que les ~10000~ personnes passent toutes les deux tests. Dans toute la population, $T_1$ et $T_2$ sont-ils indépendants ? Expliquer le résultat sans calcul.
   b. On suppose, dans cette question seulement, qu'une même cause trompe toujours les deux tests chez les mêmes personnes : le second test donne toujours le même résultat que le premier. Que devient la probabilité d'être malade après deux tests positifs ? Commenter.
4. Quelle règle choisir ? On reprend l'hypothèse de départ, et les ~10000~ personnes passent les deux tests. On hésite entre deux règles : déclarer une personne positive si **les deux** tests sont positifs, ou si **au moins un** test est positif.
   a. Pour chaque règle, calculer le nombre de malades qui ne sont pas déclarés positifs et le nombre de non malades déclarés positifs.
   b. Décrire une situation où la première règle est préférable, et une autre où la seconde l'est.
   c. Deux tests valent-ils mieux qu'un ?
