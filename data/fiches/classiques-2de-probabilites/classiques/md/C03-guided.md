Ce problème vient du livre *Calcul des probabilités* de Joseph Bertrand (1889). Trois coffrets ont chacun deux tiroirs, avec une pièce dans chaque tiroir. Le coffret 1 contient deux pièces d'or. Le coffret 2 contient deux pièces d'argent. Le coffret 3 contient une pièce d'or et une pièce d'argent.

On choisit un coffret au hasard, puis l'un de ses tiroirs au hasard : la pièce est en or. Quelle est la probabilité que l'autre pièce du coffret soit en or ?

Voici une réponse tentante : « Ce n'est pas le coffret 2. Il reste deux coffrets, donc la probabilité est $\dfrac{1}{2}$. » On va voir qu'elle est fausse.

1. Compter les pièces.
   a. Montrer que chacune des six pièces a la probabilité $\dfrac{1}{6}$ d'être tirée.
   b. Parmi les pièces d'or, combien sont dans le coffret 1 ? Répondre au problème.
2. Avec un arbre. On note $C_1$, $C_2$ et $C_3$ les évènements « le coffret 1 (2, 3) est choisi », et $R$ l'évènement « la pièce tirée est en or ».
   a. Représenter la situation par un arbre pondéré.
   b. Calculer $P(C_1\cap R)$ et $P(C_3\cap R)$. Chaque chemin de l'arbre est une issue : en additionnant les probabilités des chemins qui réalisent $R$, calculer $P(R)$.
   c. Calculer $P_R(C_1)$ et $P_R(C_3)$. Retrouver la réponse au problème.
   d. Les coffrets 1 et 3 étaient aussi probables au départ. Pourquoi ne le sont-ils plus quand on voit une pièce d'or ?
3. Avec des effectifs. On imagine ~600~ parties, réparties comme le prévoit le modèle.
   a. Recopier et compléter le tableau.

      | | $C_1$ | $C_2$ | $C_3$ | Total |
      | --- | --- | --- | --- | --- |
      | En or | | | | |
      | En argent | | | | |
      | Total | | | | $600$ |

   b. Retrouver $P_R(C_1)$.
4. Un raisonnement par l'absurde, comme celui de Bertrand. On suppose que la réponse tentante est juste : après une pièce d'or, l'autre pièce est en or une fois sur deux. De même, après une pièce d'argent, l'autre est en argent une fois sur deux.
   a. Sur les ~600~ parties, combien se feraient avec un coffret aux deux pièces identiques ?
   b. Combien y en a-t-il en réalité ? Conclure.
5. Une variante. Il y a maintenant un coffret à deux pièces d'or et ~m~ coffrets à une pièce d'or et une pièce d'argent. On choisit un coffret, puis un tiroir, au hasard : la pièce est en or.
   a. On prend ~m=9~. Quelle est la probabilité d'avoir choisi le coffret à deux pièces d'or ? La comparer à sa valeur avant d'ouvrir le tiroir.
   b. Montrer que, pour ~m~ quelconque, cette probabilité est $\dfrac{2}{m+2}$.
   c. À partir de quelle valeur de ~m~ est-elle inférieure à ~0.01~ ?
