Une entreprise imagine un drone de livraison. Pendant une mission, chaque moteur tombe en panne avec la même probabilité ~p~. Faut-il ajouter des moteurs pour que le drone soit plus sûr ? Toutes les données de cet exercice sont inventées. On suppose d'abord que les pannes des moteurs sont indépendantes.

1. Deux moteurs. Le premier prototype est fragile : ~p=0.1~. On note $M_1$ l'évènement « le moteur ~1~ tombe en panne » et $M_2$ l'évènement « le moteur ~2~ tombe en panne ».
   a. Représenter la situation par un arbre.
   b. Modèle X : le drone vole encore avec un seul moteur. Il tombe donc si les deux moteurs sont en panne. Calculer la probabilité qu'il tombe.
   c. Modèle Y : le drone a besoin de ses deux moteurs. Il tombe donc si l'un au moins est en panne. Calculer la probabilité qu'il tombe. Est-il plus sûr qu'un drone à un seul moteur ?
2. Quatre moteurs. On garde ~p=0.1~. Modèle Z : le drone a quatre moteurs, et il lui en faut au moins deux en marche pour voler. Il tombe donc si trois ou quatre moteurs sont en panne.
   a. Calculer la probabilité que les quatre moteurs tombent en panne.
   b. Un seul moteur reste en marche : combien de chemins de l'arbre correspondent à cette situation ? En déduire la probabilité que trois moteurs exactement tombent en panne.
   c. Calculer la probabilité que le modèle Z tombe. Est-il plus sûr que le modèle X ?
3. Toujours mieux ? Maintenant, ~p~ est un nombre quelconque, avec ~0<p<1~. Le modèle X tombe avec la probabilité ~f(p)=p^2~. Le modèle Z tombe avec la probabilité ~g(p)=4p^3*(1-p)+p^4~.
   a. Calculer ~f(0.4)~ et ~g(0.4)~. Quel modèle est le plus sûr si ~p=0.4~ ?
   b. Développer $p^2(1-p)(1-3p)$, puis vérifier que cette expression est égale à ~f(p)-g(p)~.
   c. En déduire les valeurs de ~p~ pour lesquelles le modèle Z est plus sûr que le modèle X.
4. Et si les pannes ne sont pas indépendantes ? On revient au modèle X, avec de bons moteurs : ~p=0.001~.
   a. Si les pannes sont indépendantes, quelle est la probabilité que le drone tombe ?
   b. En réalité, une seule batterie alimente les deux moteurs. Elle lâche avec la probabilité ~0.0001~ : on note ~B~ cet évènement. Les deux moteurs s'arrêtent alors en même temps. Si la batterie tient, les pannes des moteurs sont indépendantes, comme avant. Construire un arbre et calculer la probabilité que le drone tombe. La comparer à celle de la question 4) a).
   c. Désormais, $M_1$ et $M_2$ signifient « le moteur ~1~ s'arrête » et « le moteur ~2~ s'arrête », quelle que soit la cause. Montrer que $P(M_1)=0.0010999$. Les évènements $M_1$ et $M_2$ sont-ils indépendants ? Conclure.
