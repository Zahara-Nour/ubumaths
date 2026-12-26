En 1885, le psychologue allemand Hermann Ebbinghaus publie une expérience menée sur lui-même. Il apprend par cœur des listes de syllabes sans signification. Plus tard, il les réapprend et mesure la part de travail **économisée** : ~100~ % s'il se souvient de tout, ~0~ % s'il doit tout recommencer. Voici ses résultats.

| Temps écoulé | Travail économisé (%) |
| --- | --- |
| $20$ min | $58.2$ |
| $1$ h | $44.2$ |
| $1$ jour | $33.7$ |
| $2$ jours | $27.8$ |
| $6$ jours | $25.4$ |
| $31$ jours | $21.1$ |

1. Lire le tableau.
   a. Au départ, le travail économisé est de ~100~ %. Combien de points a-t-on perdus au bout d'une heure ? Est-ce plus de la moitié ?
   b. Combien de points perd-on entre le jour ~6~ et le jour ~31~ ?
   c. Décrire en une phrase la vitesse de l'oubli.
2. Un modèle exponentiel ? On lit souvent que l'oubli est exponentiel. On essaie donc la fonction $f(x)=100\times a^x$, où ~x~ est le nombre de jours écoulés et ~a~ un nombre positif.
   a. Trouver ~a~ pour que ~f(1)=33.7~.
   b. Avec ce nombre ~a~, calculer ~f(2)~ et ~f(6)~. Arrondir au dixième.
   c. Comparer avec les mesures. Ce modèle convient-il ?
3. Le taux d'oubli par jour. C'est le pourcentage perdu chaque jour, **par rapport à ce qu'il restait la veille**. Arrondir les taux à ~0.1~ % près.
   a. Calculer le taux d'oubli entre le jour ~1~ et le jour ~2~.
   b. Calculer le taux moyen par jour entre le jour ~2~ et le jour ~6~, puis entre le jour ~6~ et le jour ~31~.
   c. Si l'oubli était exponentiel, que dirait-on de ces trois taux ? Conclure.
4. Réviser. On **invente** un modèle simplifié. Après la leçon, Inès oublie ~30~ % par jour. À chaque révision, elle remonte à ~100~ %, et son taux d'oubli est divisé par ~2~. Dans le tableau, ~x~ est le nombre de jours écoulés depuis la leçon ou depuis la dernière révision.

   | Moment | Taux d'oubli par jour | Ce qu'il reste (%) |
   | --- | --- | --- |
   | Après la leçon | $30$ % | $100\times0.7^x$ |
   | Après la 1re révision | $15$ % | $100\times0.85^x$ |
   | Après la 2e révision | $7.5$ % | $100\times0.925^x$ |
   | Après la 3e révision | $3.75$ % | $100\times0.9625^x$ |

   a. Sans aucune révision, combien reste-t-il à Inès ~7~ jours après la leçon ? Arrondir à ~0.1~ % près.
   b. Inès révise juste avant de passer sous ~80~ %. Calculer $100\times0.7^{0.6}$ et $100\times0.7^{0.7}$. Pourquoi fait-elle sa première révision au bout de ~0.6~ jour environ ? Trouver de même, au dixième de jour, combien de temps elle peut attendre après chacune des trois révisions.
   c. Que remarque-t-on sur ces quatre durées ? Quel conseil peut-on en tirer ?
5. À quoi bon réviser ?
   a. Inès a fait trois révisions. Combien lui reste-t-il ~7~ jours après la troisième ? Comparer avec la question 4) a).
   b. Donner deux limites du modèle de la question 4).
