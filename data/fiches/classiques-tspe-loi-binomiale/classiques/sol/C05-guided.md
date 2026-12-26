On calcule ce que donnerait le hasard seul : plus un résultat est rare par hasard, plus il est convaincant.

1.
   a. On répète ~8~ fois la même épreuve, « répondre pour une tasse ». Comme le contenu est tiré à pile ou face, la réponse est juste avec la probabilité $\dfrac{1}{2}$, quelle qu'elle soit. Chaque épreuve a donc deux issues : réponse juste (succès, de probabilité $\dfrac{1}{2}$) ou fausse. Les tirages à pile ou face sont indépendants, donc les épreuves aussi. ~X~ compte les succès : **~X~ suit la loi $\mathcal{B}\left(8\,;\dfrac{1}{2}\right)$**.
   b. Pour tout entier ~k~ de ~0~ à ~8~, $P(X=k)=\binom{8}{k}\left(\dfrac{1}{2}\right)^8=\dfrac{1}{256}\binom{8}{k}$. Donc :

      $$\begin{align*} P(X=8) &= \dfrac{1}{256}\approx 0.0039 \\ P(X\geqslant 7) &= \dfrac{8+1}{256}=\dfrac{9}{256}\approx 0.0352 \\ P(X\geqslant 6) &= \dfrac{28+8+1}{256}=\dfrac{37}{256}\approx 0.1445 \end{align*}$$

   c. Avec ~7~ réponses justes, le hasard ferait aussi bien ou mieux avec une probabilité d'environ ~3.5~ %, inférieure à ~5~ % : on croit la dame. Avec ~6~ réponses justes, cette probabilité est d'environ ~14.5~ % : on ne la croit pas. **Il faut au moins ~7~ réponses justes sur ~8~.**

2.
   a. On note ~Y~ le nombre de réponses justes de cette dame. On répète ~8~ fois la même épreuve, de façon indépendante, avec la probabilité de succès ~0.8~ : ~Y~ suit la loi $\mathcal{B}(8\,;0.8)$. On croit la dame si $Y\geqslant 7$ :

      $$\begin{align*} P(Y\geqslant 7) &= 8\times0.8^7\times0.2+0.8^8 \\ &\approx 0.5033 \end{align*}$$

      **On croit la dame avec une probabilité d'environ ~0.5033~.** Elle a un vrai talent, et pourtant l'expérience passe à côté presque une fois sur deux : ~8~ tasses, c'est trop peu.
   b. Comme à la question 1) a), ~S~ suit la loi $\mathcal{B}\left(20\,;\dfrac{1}{2}\right)$. La calculatrice donne $P(S\geqslant 14)\approx 0.0577$ et $P(S\geqslant 15)\approx 0.0207$. La première probabilité dépasse ~0.05~, la seconde non. **Il faut au moins ~15~ réponses justes sur ~20~.**
   c. On note ~T~ le nombre de réponses justes de la dame qui a ce talent. Comme à la question 2) a), ~T~ suit la loi $\mathcal{B}(20\,;0.8)$. La calculatrice donne $P(T\geqslant 15)\approx 0.8042$.

      **On croit maintenant la dame environ ~80~ % du temps, au lieu de ~50~ %.** La règle est tout aussi sévère avec le hasard, mais une expérience plus longue reconnaît mieux le talent.

3.
   a. Dans une loi binomiale, les épreuves sont indépendantes. Ici, il y a ~4~ tasses de chaque sorte et la dame en désigne ~4~. Si l'on sait que ~7~ tasses sont bien classées, **la huitième l'est forcément aussi**. Les épreuves ne sont pas indépendantes : ce n'est pas un schéma de Bernoulli.
   b. Désigner ~4~ tasses parmi ~8~, c'est choisir une combinaison :

      $$\binom{8}{4}=\dfrac{8\times7\times6\times5}{4\times3\times2\times1}=70$$

      **Il y a ~70~ façons.** Si la dame répond au hasard, elles sont équiprobables, et une seule est entièrement juste. **La probabilité est $\dfrac{1}{70}\approx 0.0143$.**
   c. Il faut choisir ~3~ des ~4~ bonnes tasses, et ~1~ des ~4~ mauvaises : cela fait $\binom{4}{3}\times\binom{4}{1}=4\times4=16$ façons. **La probabilité est $\dfrac{16}{70}\approx 0.2286$.**

      Pour appliquer la règle, il faut la probabilité de faire **aussi bien ou mieux**, donc d'avoir ~3~ ou ~4~ bonnes tasses :

      $$\dfrac{16+1}{70}=\dfrac{17}{70}\approx 0.2429$$

      Elle dépasse largement ~0.05~ : **on ne croit pas la dame**. Une seule tasse mal choisie en laisse aussi une bonne de côté : cela fait deux tasses mal classées. Avec ce protocole, la dame n'a pas droit à l'erreur.

4. S'il y a ~m~ tasses de chaque sorte, une personne qui répond au hasard a tout juste avec la probabilité $\dfrac{1}{\binom{2m}{m}}$. On essaie les petites valeurs :

   | tasses | choix possibles | tout juste par hasard |
   | --- | --- | --- |
   | $2$ | $2$ | $0.5$ |
   | $4$ | $6$ | $\dfrac{1}{6}\approx 0.1667$ |
   | $6$ | $20$ | $\dfrac{1}{20}=0.05$ |

   Avec ~2~ ou ~4~ tasses, la probabilité dépasse ~5~ %. Avec ~6~ tasses, elle vaut exactement ~5~ %, ce que la règle accepte. **Il faut au moins ~6~ tasses**, ~3~ de chaque sorte, et c'est tout juste au seuil.

5. Le nombre $\dfrac{1}{70}\approx 0.0143$ a été calculé en **supposant** que la dame répond au hasard. C'est la probabilité d'avoir tout juste sachant qu'elle répond au hasard. Le journaliste parle de la probabilité qu'elle réponde au hasard sachant qu'elle a tout juste : il a échangé les deux évènements d'une probabilité conditionnelle. L'expérience ne donne pas cette probabilité-là.

   **Phrase correcte : « Si elle répondait au hasard, elle n'aurait que ~1.4~ % de chances d'avoir tout juste. »** On décide de la croire parce que le hasard expliquerait mal ce résultat, mais ce n'est pas une preuve.
