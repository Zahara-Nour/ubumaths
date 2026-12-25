L'idée est de compter, à chaque étape, les malades et les non malades parmi les personnes positives. L'hypothèse d'indépendance dit combien de personnes restent positives au test suivant.

1.
   a. Les six faces sont équiprobables. ~C~ est réalisé par ~4~, ~5~ et ~6~, et $A\cap C$ par ~4~ et ~6~. Donc $P(C)=\dfrac{3}{6}=\dfrac{1}{2}$ et $P(A\cap C)=\dfrac{2}{6}=\dfrac{1}{3}$.

   b. $P(A)\times P(C)=\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$, et $\dfrac{1}{3}\neq\dfrac{1}{4}$. **~A~ et ~C~ ne sont pas indépendants.**

   c. Parmi les trois résultats pairs, deux sont au moins ~4~ : $P_A(C)=\dfrac{2}{3}$. C'est plus que $P(C)=\dfrac{1}{2}$. **Savoir que le résultat est pair rend ~C~ plus probable.**

2.
   a. Sur ~10000~ personnes, ~1~ % sont malades : ~100~ malades et ~9900~ non malades. Le test est positif pour $100\times0.9=90$ malades et pour $9900\times0.1=990$ non malades.

      | | $T_1$ | $\overline{T_1}$ | total |
      | --- | --- | --- | --- |
      | $M$ | $90$ | $10$ | $100$ |
      | $\overline{M}$ | $990$ | $8910$ | $9900$ |
      | total | $1080$ | $8920$ | $10000$ |

   b. Parmi les ~1080~ personnes positives, ~90~ sont malades.

      $$\begin{align*} P_{T_1}(M) &= \dfrac{90}{1080} \\ &= \dfrac{1}{12} \\ &\approx 0.083 \end{align*}$$

      **Après un test positif, la probabilité d'être malade est $\dfrac{1}{12}$.**

   c. Les non malades sont ~99~ fois plus nombreux que les malades. **Une petite proportion d'un très grand groupe donne ici plus de personnes (~990~) qu'une grande proportion d'un petit groupe (~90~).**

3.
   a. Parmi les malades, le second test est positif ~9~ fois sur ~10~, même pour ceux qui ont déjà été positifs : $90\times0.9=81$. De même, parmi les non malades : $990\times0.1=99$. **On attend ~81~ malades et ~99~ non malades.**

   b. Il y a $81+99=180$ personnes deux fois positives, dont ~81~ malades : $\dfrac{81}{180}=\dfrac{9}{20}=0.45$. **Après deux tests positifs, la probabilité d'être malade est $\dfrac{9}{20}$.** C'est encore moins d'une chance sur deux.

   c. On attend $81\times0.9=72.9$ malades et $99\times0.1=9.9$ non malades trois fois positifs, en moyenne.

      $$\begin{align*} \dfrac{72.9}{72.9+9.9} &= \dfrac{729}{828} \\ &= \dfrac{81}{92} \\ &\approx 0.880 \end{align*}$$

      **Après trois tests positifs, la probabilité d'être malade est $\dfrac{81}{92}$, soit environ ~0.88~.**

4.
   a. $P(T_1)=\dfrac{1080}{10000}=0.108$. **Le second test a la même sensibilité et la même spécificité, et il est passé par les mêmes personnes.** On attend donc aussi ~1080~ seconds tests positifs : $P(T_2)=0.108$.

   b. Parmi les ~1080~ personnes positives au premier test, $81+99=180$ le sont aussi au second. Donc $P_{T_1}(T_2)=\dfrac{180}{1080}=\dfrac{1}{6}\approx0.167$. Ce n'est pas $P(T_2)=0.108$. **Dans toute la population, $T_1$ et $T_2$ ne sont pas indépendants.**

      On retrouve ce résultat avec un arbre. Au troisième niveau, la probabilité de $T_2$ dépend de ~M~, mais pas du premier test : c'est l'hypothèse.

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

      Les chemins qui réalisent $T_1$ et $T_2$ sont le premier de chaque moitié de l'arbre. On ajoute leurs probabilités :

      $$\begin{align*} P(T_1\cap T_2) &= 0.01\times0.9\times0.9 \\ &+ 0.99\times0.1\times0.1 \\ &= 0.0081+0.0099 \\ &= 0.018 \end{align*}$$

      On a bien $\dfrac{0.018}{0.108}=\dfrac{1}{6}$.

   c. **Un premier test positif rend la maladie plus probable** : la probabilité d'être malade passe de $\dfrac{1}{100}$ à $\dfrac{1}{12}$. Or le second test est plus souvent positif chez les malades. Il est donc plus souvent positif après un premier test positif. L'indépendance est vraie parmi les malades et parmi les non malades, pas quand on les mélange.

5.
   a. Le second test répète le premier. **Les ~90~ malades et les ~990~ non malades sont tous positifs une deuxième fois.**

   b. La probabilité est $\dfrac{90}{1080}=\dfrac{1}{12}$, comme après un seul test. **Le second test n'apprend rien.** Refaire un test n'est utile que s'il ne répète pas les erreurs du premier.

6.
   a. Règle 1. D'après la question 3) a), ~81~ malades sont positifs aux deux tests : il en manque $100-81=19$. Et ~99~ non malades sont positifs aux deux tests. **La règle 1 donne ~19~ malades manqués et ~99~ faux positifs.**

   b. Règle 2. Un malade est manqué si ses deux tests sont négatifs. Parmi les ~10~ malades négatifs au premier test, ~1~ sur ~10~ est aussi négatif au second : $10\times0.1=1$.

      Un non malade n'est pas déclaré positif si ses deux tests sont négatifs : $8910\times0.9=8019$. Les autres sont des faux positifs : $9900-8019=1881$.

      **La règle 2 donne ~1~ malade manqué et ~1881~ faux positifs.**

      | | malades manqués | faux positifs |
      | --- | --- | --- |
      | un seul test | $10$ | $990$ |
      | règle 1 | $19$ | $99$ |
      | règle 2 | $1$ | $1881$ |

   c. Pour la maladie grave, manquer un malade est le plus grand risque, et un faux positif passe seulement un examen sans danger : **on choisit la règle 2**. Pour la maladie sans gravité au traitement pénible, on veut éviter de traiter des personnes qui ne sont pas malades : **on choisit la règle 1**.

   d. **Oui, deux tests apprennent plus qu'un seul, si leurs erreurs sont indépendantes** parmi les malades et parmi les non malades. S'ils se trompent toujours ensemble, le second ne sert à rien. Et aucune règle n'est la meilleure partout : la règle 1 fait moins de faux positifs, la règle 2 manque moins de malades. Le choix dépend du risque que l'on accepte.
