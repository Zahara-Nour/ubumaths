On calcule ce que donnerait le hasard seul : plus un résultat est rare par hasard, plus il est convaincant.

1. On suppose que la dame répond au hasard, et on note ~X~ le nombre de réponses justes. On répète ~8~ fois la même épreuve, « répondre pour une tasse ». Comme le contenu est tiré à pile ou face, la réponse est juste (succès) avec la probabilité $\dfrac{1}{2}$, fausse sinon, et les épreuves sont indépendantes. ~X~ compte les succès, donc ~X~ suit la loi $\mathcal{B}\left(8\,;\dfrac{1}{2}\right)$ :

   $$\begin{align*} P(X=8) &= \dfrac{1}{256}\approx 0.0039 \\ P(X\geqslant 7) &= \dfrac{8+1}{256}=\dfrac{9}{256}\approx 0.0352 \\ P(X\geqslant 6) &= \dfrac{28+8+1}{256}=\dfrac{37}{256}\approx 0.1445 \end{align*}$$

   Avec ~7~ réponses justes, la probabilité est inférieure à ~0.05~ ; avec ~6~, elle dépasse ~0.05~. **Il faut au moins ~7~ réponses justes sur ~8~.**

2. **Avec ~8~ tasses.** On note ~Y~ le nombre de réponses justes de cette dame. On répète ~8~ fois la même épreuve, de façon indépendante, avec la probabilité de succès ~0.8~ : ~Y~ suit la loi $\mathcal{B}(8\,;0.8)$. On la croit si $Y\geqslant 7$ :

   $$\begin{align*} P(Y\geqslant 7) &= 8\times0.8^7\times0.2+0.8^8 \\ &\approx 0.5033 \end{align*}$$

   **Avec ~20~ tasses.** Il faut d'abord un nouveau seuil. Si la dame répondait au hasard, le nombre ~S~ de réponses justes suivrait la loi $\mathcal{B}\left(20\,;\dfrac{1}{2}\right)$, pour les mêmes raisons qu'à la question 1). La calculatrice donne $P(S\geqslant 14)\approx 0.0577$ et $P(S\geqslant 15)\approx 0.0207$ : il faut au moins ~15~ réponses justes.

   Avec son talent, le nombre ~T~ de réponses justes suit la loi $\mathcal{B}(20\,;0.8)$, comme avec ~8~ tasses. La calculatrice donne $P(T\geqslant 15)\approx 0.8042$.

   **On croit la dame avec une probabilité d'environ ~0.5033~ avec ~8~ tasses, et d'environ ~0.8042~ avec ~20~ tasses.** Avec ~8~ tasses, on passe à côté de son talent presque une fois sur deux. Une expérience plus longue, tout aussi sévère avec le hasard, reconnaît mieux le talent.

3. Il y a $\binom{8}{4}=70$ façons de désigner ~4~ tasses parmi ~8~. Si la dame répond au hasard, elles sont équiprobables. Ce n'est plus une loi binomiale : les réponses ne sont pas indépendantes, puisque la dame doit désigner exactement ~4~ tasses.

   **Elle les trouve toutes.** Une seule façon convient, et on ne peut pas faire mieux. La probabilité est $\dfrac{1}{70}\approx 0.0143$, inférieure à ~0.05~ : **on croit la dame**.

   **Elle en trouve ~3~ sur ~4~.** Elle a choisi ~3~ des ~4~ bonnes tasses et ~1~ des ~4~ mauvaises : cela fait $\binom{4}{3}\times\binom{4}{1}=16$ façons. La probabilité de faire aussi bien ou mieux est :

   $$\dfrac{16+1}{70}=\dfrac{17}{70}\approx 0.2429$$

   Elle dépasse ~0.05~ : **on ne croit pas la dame**. Avec ce protocole, elle n'a pas droit à l'erreur.

4. **Non.** Le nombre $\dfrac{1}{70}\approx 0.0143$ a été calculé en **supposant** que la dame répond au hasard. C'est la probabilité d'avoir tout juste sachant qu'elle répond au hasard. Le journaliste parle de la probabilité qu'elle réponde au hasard sachant qu'elle a tout juste : il a échangé les deux évènements d'une probabilité conditionnelle, et l'expérience ne donne pas cette probabilité-là.

   Il aurait dû écrire : **« Si elle répondait au hasard, elle n'aurait que ~1.4~ % de chances d'avoir tout juste. »**
