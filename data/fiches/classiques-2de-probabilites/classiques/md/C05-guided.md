En 1904, les mathématiciens Appell, Darboux et Poincaré ont dénoncé, dans un rapport, un mauvais usage des probabilités dans l'affaire Dreyfus. L'affaire de cet exercice est imaginaire.

Une trace a été relevée. Elle correspond à coup sûr au coupable. Elle correspond aussi à une personne innocente prise au hasard, avec la probabilité $\dfrac{1}{10000}$. La ville compte ~200001~ habitants : un seul coupable et ~200000~ innocents. Un fichier donne une personne dont la trace correspond : elle est accusée.

Le procureur affirme : « Une personne innocente n'avait qu'une chance sur ~10000~ de correspondre. La probabilité que la personne accusée soit innocente est donc $\dfrac{1}{10000}$. »

**Le modèle.** Il n'y a aucun autre indice. On considère donc la personne accusée comme un habitant pris au hasard, dont on sait seulement que la trace correspond. On note $T$ l'évènement « la trace correspond » et $I$ l'évènement « la personne est innocente ».

1. Traduire les phrases.
   a. Quelle probabilité conditionnelle vaut $\dfrac{1}{10000}$ d'après l'énoncé : $P_I(T)$ ou $P_T(I)$ ?
   b. De quelle probabilité le procureur parle-t-il ? Quelle est son erreur ?
2. Le bon calcul.
   a. Recopier et compléter le tableau des effectifs attendus, en moyenne, dans la ville.

      | | $T$ | $\overline{T}$ | Total |
      | --- | --- | --- | --- |
      | Innocents | | | $200000$ |
      | Coupable | | | $1$ |
      | Total | | | $200001$ |

   b. En déduire $P_T(I)$. Comparer avec la réponse du procureur.
3. L'erreur inverse. La défense répond : « Environ ~21~ habitants correspondent. La trace ne sert donc à rien. »
   a. Quelle est la probabilité qu'un habitant pris au hasard soit le coupable ? Que devient-elle quand on sait que sa trace correspond ?
   b. Par combien a-t-elle été multipliée ? Que penser de l'affirmation de la défense ?
4. Avec une enquête. D'autres indices permettent de réduire les suspects au coupable et à ~N~ innocents, où ~N~ est un entier positif. Une personne prise au hasard parmi ces suspects correspond à la trace.
   a. Combien d'innocents correspondent, en moyenne ? Montrer que $P_T(I)=\dfrac{N}{N+10000}$.
   b. Calculer $P_T(I)$ pour ~N=10000~.
   c. Pour quelles valeurs de ~N~ a-t-on $P_T(I)\leqslant0.01$ ? Conclure.
5. Dans quel sens ? On ne demande aucun calcul.
   a. On note $A$ l'évènement « un trajet se termine par un accident » et $M$ l'évènement « le trajet reste à moins de ~50~ km de la maison ». La phrase « presque tous les accidents ont lieu à moins de ~50~ km de la maison » parle-t-elle de $P_A(M)$ ou de $P_M(A)$ ? Prouve-t-elle qu'il est plus dangereux de rouler près de chez soi ?
   b. On choisit un animal au hasard. On note $C$ l'évènement « c'est un chat » et $Q$ l'évènement « il a quatre pattes ». Que vaut $P_C(Q)$, si on admet que tous les chats ont quatre pattes ? Peut-on en déduire qu'un animal à quatre pattes est sûrement un chat ?
