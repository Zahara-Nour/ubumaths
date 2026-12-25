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

1. S'entraîner avec le dé. On garde l'évènement ~A~ de l'exemple. Soit ~C~ « le résultat est au moins ~4~ ».
   a. Calculer ~P(C)~ et $P(A\cap C)$.
   b. Les évènements ~A~ et ~C~ sont-ils indépendants ?
   c. Calculer $P_A(C)$. Savoir que le résultat est pair rend-il ~C~ plus probable ou moins probable ?
2. Un seul test.
   a. Recopier et compléter le tableau.

      | | $T_1$ | $\overline{T_1}$ | total |
      | --- | --- | --- | --- |
      | $M$ | $\ldots$ | $\ldots$ | $\ldots$ |
      | $\overline{M}$ | $\ldots$ | $\ldots$ | $\ldots$ |
      | total | $\ldots$ | $\ldots$ | $10000$ |

   b. Le premier test est positif. Calculer la probabilité que la personne soit malade.
   c. Le test se trompe seulement ~1~ fois sur ~10~. Pourquoi cette probabilité est-elle si petite ?
3. Un second test. On le fait passer seulement aux personnes dont le premier test est positif.
   a. Parmi elles, combien de malades ont un second test positif ? Combien de non malades ?
   b. Les deux tests sont positifs. Calculer la probabilité que la personne soit malade.
   c. On fait passer un troisième test aux personnes deux fois positives, avec la même hypothèse. Il est positif lui aussi. Calculer la probabilité que la personne soit malade.
4. Indépendants, mais pour qui ? On imagine maintenant que les ~10000~ personnes passent toutes les deux tests.
   a. Calculer $P(T_1)$. Pourquoi a-t-on $P(T_2)=P(T_1)$ ?
   b. Calculer $P_{T_1}(T_2)$. Dans toute la population, $T_1$ et $T_2$ sont-ils indépendants ?
   c. Expliquer pourquoi un premier test positif rend le second plus souvent positif.
5. Et si l'hypothèse est fausse ? On suppose, dans cette question seulement, qu'une même cause trompe toujours les deux tests chez les mêmes personnes. Le second test donne alors toujours le même résultat que le premier.
   a. Parmi les personnes dont le premier test est positif, combien de malades et combien de non malades ont un second test positif ?
   b. Calculer la probabilité d'être malade quand les deux tests sont positifs. Qu'apprend le second test ?
6. Quelle règle choisir ? On reprend l'hypothèse de départ : les erreurs sont indépendantes. Les ~10000~ personnes passent les deux tests. Un **malade manqué** est un malade que la règle ne déclare pas positif. Un **faux positif** est un non malade que la règle déclare positif.
   a. Règle 1 : « positif si les deux tests sont positifs ». Calculer le nombre de malades manqués et le nombre de faux positifs.
   b. Règle 2 : « positif si au moins un des deux tests est positif ». Calculer ces deux nombres.
   c. Quelle règle choisir pour une maladie grave, qui se soigne bien si on la découvre tôt, quand un résultat positif conduit seulement à un examen sans danger ? Et pour une maladie sans gravité dont le traitement est pénible ?
   d. Deux tests valent-ils mieux qu'un ? Répondre en deux ou trois phrases.
