L'idée est de compter, à chaque étape, les malades et les non malades parmi les personnes positives. L'hypothèse d'indépendance dit combien de personnes restent positives au test suivant.

1. Les six faces sont équiprobables. « Pair » a pour probabilité $\dfrac{3}{6}=\dfrac{1}{2}$, et « au moins ~4~ » aussi. Les deux sont réalisés par ~4~ et ~6~, avec la probabilité $\dfrac{2}{6}=\dfrac{1}{3}$. Or $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$, et $\dfrac{1}{3}\neq\dfrac{1}{4}$. **Ces deux évènements ne sont pas indépendants.** Parmi les trois résultats pairs, deux sont au moins ~4~ : quand on sait que le résultat est pair, la probabilité de « au moins ~4~ » passe de $\dfrac{1}{2}$ à $\dfrac{2}{3}$.

2.
   a. Sur ~10000~ personnes, on attend ~100~ malades, dont $100\times0.9=90$ positifs, et ~9900~ non malades, dont $9900\times0.1=990$ positifs.

      | | $T_1$ | $\overline{T_1}$ | total |
      | --- | --- | --- | --- |
      | $M$ | $90$ | $10$ | $100$ |
      | $\overline{M}$ | $990$ | $8910$ | $9900$ |
      | total | $1080$ | $8920$ | $10000$ |

      Donc $P_{T_1}(M)=\dfrac{90}{1080}=\dfrac{1}{12}$. **Après un test positif, la probabilité d'être malade est $\dfrac{1}{12}\approx0.083$.** Les non malades sont si nombreux que leurs erreurs dominent.

   b. Avec l'hypothèse, on multiplie à chaque test les malades positifs par ~0.9~ et les non malades positifs par ~0.1~.

      | tests positifs | malades | non malades |
      | --- | --- | --- |
      | $1$ | $90$ | $990$ |
      | $2$ | $81$ | $99$ |
      | $3$ | $72.9$ | $9.9$ |

      Après deux tests, la probabilité est $\dfrac{81}{81+99}=\dfrac{81}{180}=\dfrac{9}{20}$. Après trois tests :

      $$\begin{align*} \dfrac{72.9}{72.9+9.9} &= \dfrac{729}{828} \\ &= \dfrac{81}{92} \\ &\approx 0.880 \end{align*}$$

      **La probabilité d'être malade est $\dfrac{9}{20}=0.45$ après deux tests positifs, et $\dfrac{81}{92}\approx0.880$ après trois.**

3.
   a. On a $P(T_1)=\dfrac{1080}{10000}=0.108$. Le second test a les mêmes qualités et il est passé par les mêmes personnes, donc $P(T_2)=0.108$ aussi. Parmi les ~1080~ personnes positives au premier test, $81+99=180$ le sont au second : $P_{T_1}(T_2)=\dfrac{180}{1080}=\dfrac{1}{6}\approx0.167$. Ce n'est pas $P(T_2)$. **Dans toute la population, $T_1$ et $T_2$ ne sont pas indépendants.**

      Voici l'arbre des deux tests. Au troisième niveau, la probabilité de $T_2$ dépend de ~M~, mais pas du premier test : c'est l'hypothèse.

      ```probtree
      M:0.01
        T_1:0.9
          T_2:0.9
          \overline{T_2}:0.1
        \overline{T_1}:0.1
          T_2:0.9
          \overline{T_2}:0.1
      \overline{M}:0.99
        T_1:0.1
          T_2:0.1
          \overline{T_2}:0.9
        \overline{T_1}:0.9
          T_2:0.1
          \overline{T_2}:0.9
      ```

      Sans calcul : un premier test positif rend la maladie plus probable, et le second test est plus souvent positif chez les malades. **Le second test est donc plus souvent positif après un premier test positif.** L'indépendance est vraie parmi les malades et parmi les non malades, pas quand on les mélange.

   b. Le second test répète le premier : les ~90~ malades et les ~990~ non malades sont tous positifs une deuxième fois. **La probabilité d'être malade reste $\dfrac{90}{1080}=\dfrac{1}{12}$ : le second test n'apprend rien.** Refaire un test n'est utile que s'il ne répète pas les erreurs du premier.

4.
   a. *Les deux tests positifs.* C'est le cas de ~81~ malades, donc $100-81=19$ malades ne sont pas déclarés positifs. C'est aussi le cas de ~99~ non malades.

      *Au moins un test positif.* Une personne n'est pas déclarée positive si ses deux tests sont négatifs. Parmi les malades : $100\times0.1\times0.1=1$. Parmi les non malades : $9900\times0.9\times0.9=8019$, donc $9900-8019=1881$ sont déclarés positifs.

      | | malades non déclarés positifs | non malades déclarés positifs |
      | --- | --- | --- |
      | les deux | $19$ | $99$ |
      | au moins un | $1$ | $1881$ |

   b. Si la maladie est sans gravité et le traitement pénible, on veut éviter de traiter des personnes qui ne sont pas malades : **la première règle est préférable**. Si la maladie est grave, se soigne bien quand on la découvre tôt, et si un résultat positif conduit seulement à un examen sans danger, on veut manquer le moins de malades possible : **la seconde règle est préférable**. D'autres exemples conviennent.

   c. **Oui, deux tests apprennent plus qu'un seul, si leurs erreurs sont indépendantes** parmi les malades et parmi les non malades. S'ils se trompent toujours ensemble, le second ne sert à rien. Et le choix de la règle dépend du risque que l'on accepte : manquer des malades, ou inquiéter des personnes qui ne le sont pas.
