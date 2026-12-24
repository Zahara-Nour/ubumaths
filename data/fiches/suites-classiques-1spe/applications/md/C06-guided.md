Une personne emprunte ~12000~ € au taux annuel de ~5~ %. Elle rembourse en ~5~ ans, en versant à la fin de chaque année la même somme ~a~, en euros, appelée **annuité**. Chaque année, la banque ajoute d'abord les intérêts (~5~ % de la somme encore due), puis retire l'annuité versée.

Pour tout entier naturel ~n~, on note ~u_n~ la somme encore due après ~n~ annuités, avec la même règle de calcul même au-delà de ~5~ ans. Ainsi ~u_0=12000~.

1. La somme encore due.
   a. Exprimer ~u_1~ en fonction de ~a~.
   b. Justifier que, pour tout entier naturel ~n~, ~u_{n+1}=1.05u_n-a~.
2. Pour tout entier naturel ~n~, on pose ~v_n=u_n-20a~.
   a. Montrer que la suite ~(v_n)~ est géométrique de raison ~1.05~.
   b. Exprimer ~v_n~, puis ~u_n~, en fonction de ~n~ et de ~a~.
3. Le montant de l'annuité.
   a. Que doit valoir ~u_5~ ? En déduire que $a=\dfrac{600\times1.05^5}{1.05^5-1}$, puis donner ~a~ au centime près.
   b. Calculer la somme totale versée, puis le coût de l'emprunt.
4. Le programme suivant affiche, pour chaque année, les intérêts, la part de l'annuité qui rembourse l'emprunt et la somme encore due.

   ```python
   a = 600 * 1.05**5 / (1.05**5 - 1)
   C = 12000
   for k in range(1, 6):
       interets = .........
       rembourse = a - interets
       C = .........
       print(k, round(interets, 2),
             round(rembourse, 2), round(C, 2))
   ```

   a. Compléter les pointillés.
   b. Exécuter le programme et recopier les valeurs dans un tableau.
   c. Comment évolue la part des intérêts dans l'annuité ? Pourquoi ?
5. La banque arrondit l'annuité au centime. Que donne alors la formule de la question 2) b) pour ~u_5~ ? Interpréter.
