Une région compte ~1000~ milliers d'habitants, et ce total ne change pas. Chaque année, ~8~ % des ruraux partent vivre en ville et ~2~ % des citadins partent vivre à la campagne. La campagne va-t-elle se vider ?

On étudie ce modèle. Pour tout entier naturel ~n~, on note ~r_n~ le nombre de ruraux et ~v_n~ le nombre de citadins, en milliers, après ~n~ années. On donne ~r_0=700~ et ~v_0=300~.

1. D'une année à la suivante.
   a. Calculer ~r_1~ et ~v_1~.
   b. Exprimer $r_{n+1}$ en fonction de ~r_n~ et ~v_n~. En déduire que $r_{n+1}=0.9r_n+20$ pour tout entier naturel ~n~.
2. Une expression de ~r_n~.
   a. Déterminer le nombre ~c~ tel que la suite constante égale à ~c~ vérifie cette relation.
   b. Pour tout entier naturel ~n~, on pose $w_n=r_n-c$. Montrer que la suite ~(w_n)~ est géométrique. Préciser sa raison et son premier terme.
   c. En déduire ~r_n~ en fonction de ~n~.
3. À long terme.
   a. Étudier le sens de variation de la suite ~(r_n)~.
   b. Déterminer la limite de la suite ~(r_n)~, puis celle de la suite ~(v_n)~. Interpréter.
4. Deux seuils.
   a. Après combien d'années les citadins deviennent-ils plus nombreux que les ruraux ?
   b. Écrire un programme Python qui affiche le premier entier ~n~ pour lequel il reste au plus ~210~ milliers de ruraux. Quel résultat affiche-t-il ?
5. L'exode s'arrête-t-il ?
   a. On suppose que les deux populations sont égales à leurs limites. Combien de personnes quittent la campagne en une année ? Combien quittent la ville ? Conclure.
   b. On suppose maintenant que ~r_0=50~. Exprimer ~r_n~ en fonction de ~n~, puis décrire l'évolution du nombre de ruraux.
6. La région veut garder ~400~ milliers de ruraux à long terme. Elle cherche à faire passer de ~2~ % à une autre valeur ~t~ la part des citadins qui partent chaque année à la campagne. On reprend ~r_0=700~.
   a. Montrer que $r_{n+1}=(0.92-t)r_n+1000t$ pour tout entier naturel ~n~.
   b. Pour quelle valeur de ~t~ la suite constante égale à ~400~ vérifie-t-elle cette relation ? Donner la valeur exacte, puis un pourcentage arrondi au dixième.
   c. Vérifier que, pour cette valeur de ~t~, la suite ~(r_n)~ tend vers ~400~.
