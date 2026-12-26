Une entreprise imagine un drone de livraison. Pendant une mission, chaque moteur tombe en panne avec la même probabilité ~p~. Faut-il ajouter des moteurs pour que le drone soit plus sûr ? Toutes les données de cet exercice sont inventées. On suppose d'abord que les pannes des moteurs sont indépendantes.

On étudie trois modèles :

- le modèle X a deux moteurs, et un seul suffit pour voler ;
- le modèle Y a deux moteurs, et les deux sont nécessaires pour voler ;
- le modèle Z a quatre moteurs, et il en faut au moins deux en marche pour voler.

Un drone tombe s'il n'a plus assez de moteurs en marche.

1. Le premier prototype est fragile : ~p=0.1~. Calculer la probabilité que le modèle X tombe, puis la probabilité que le modèle Y tombe. Comparer ces deux modèles à un drone à un seul moteur.
2. On garde ~p=0.1~. Calculer la probabilité que le modèle Z tombe. Est-il plus sûr que le modèle X ?
3. Maintenant, ~p~ est un nombre quelconque, avec ~0<p<1~. On note ~f(p)~ la probabilité que le modèle X tombe et ~g(p)~ la probabilité que le modèle Z tombe.
   a. Exprimer ~f(p)~ en fonction de ~p~, et montrer que ~g(p)=4p^3*(1-p)+p^4~.
   b. Vérifier que $f(p)-g(p)=p^2(1-p)(1-3p)$.
   c. Pour quelles valeurs de ~p~ le modèle Z est-il plus sûr que le modèle X ?
4. On revient au modèle X, avec de bons moteurs : ~p=0.001~.
   a. Si les pannes sont indépendantes, quelle est la probabilité que le drone tombe ?
   b. En réalité, une seule batterie alimente les deux moteurs. Elle lâche avec la probabilité ~0.0001~, et les deux moteurs s'arrêtent alors en même temps. Si la batterie tient, les pannes des moteurs sont indépendantes, comme avant. Calculer la probabilité que le drone tombe. La comparer à celle de la question 4) a).
   c. On note $M_1$ l'évènement « le moteur ~1~ s'arrête » et $M_2$ l'évènement « le moteur ~2~ s'arrête », quelle que soit la cause. Ces évènements sont-ils indépendants ? Que conseiller à l'entreprise ?
