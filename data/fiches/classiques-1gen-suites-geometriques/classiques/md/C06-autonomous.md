Au début d'une épidémie, personne n'est protégé. Le nombre $R_0$ est le nombre moyen de personnes qu'un malade contamine. On étudie une maladie **imaginaire** pour laquelle $R_0=3$. Il y a ~10~ premiers malades : c'est la génération ~0~. Les malades d'une génération contaminent la suivante en ~5~ jours. On note ~c(n)~ le nombre de nouveaux malades de la génération ~n~. Ainsi, ~c(0)=10~.

La figure montre les deux premières générations issues d'un seul malade.

```figure
fenetre: -1.6 ; 9.6 ; -5.2 ; 4.2
taille: moyenne
description: Un point rouge est relié à trois points orange. Chaque point orange est relié à trois points bleus. De gauche à droite : génération 0, génération 1, génération 2.
---
segment(point(0, 0, visible=faux), point(4, 2.7, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(0, 0, visible=faux), point(4, -2.7, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, 2.7, visible=faux), point(8, 3.6, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, 2.7, visible=faux), point(8, 2.7, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, 2.7, visible=faux), point(8, 1.8, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, 0, visible=faux), point(8, 0.9, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, 0, visible=faux), point(8, 0, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, 0, visible=faux), point(8, -0.9, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, -2.7, visible=faux), point(8, -1.8, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, -2.7, visible=faux), point(8, -2.7, visible=faux), couleur="gris", epaisseur=1.5)
segment(point(4, -2.7, visible=faux), point(8, -3.6, visible=faux), couleur="gris", epaisseur=1.5)
point(0, 0, etiquette="aucune", couleur="rouge")
point(4, 2.7, etiquette="aucune", couleur="orange")
point(4, 0, etiquette="aucune", couleur="orange")
point(4, -2.7, etiquette="aucune", couleur="orange")
point(8, 3.6, etiquette="aucune", couleur="bleu")
point(8, 2.7, etiquette="aucune", couleur="bleu")
point(8, 1.8, etiquette="aucune", couleur="bleu")
point(8, 0.9, etiquette="aucune", couleur="bleu")
point(8, 0, etiquette="aucune", couleur="bleu")
point(8, -0.9, etiquette="aucune", couleur="bleu")
point(8, -1.8, etiquette="aucune", couleur="bleu")
point(8, -2.7, etiquette="aucune", couleur="bleu")
point(8, -3.6, etiquette="aucune", couleur="bleu")
texte(0, -4.6, "génération 0")
texte(4, -4.6, "génération 1")
texte(8, -4.6, "génération 2")
```

1. Le démarrage.
   a. Quelle est la nature de la suite ~c~ ? Exprimer ~c(n)~ en fonction de ~n~.
   b. Combien y a-t-il de nouveaux malades au bout de ~30~ jours ?
   c. À la calculatrice, trouver la première génération qui compte au moins un million de nouveaux malades. Au bout de combien de jours est-ce ?
2. Calculer ~c(15)~. Comparer avec la population de la France, environ ~69~ millions d'habitants. Pourquoi ce modèle cesse-t-il d'être vrai au bout d'un certain temps ?
3. Après des mesures, chaque malade ne contamine plus que ~0.8~ personne en moyenne. Il y a alors $1\,000$ malades. On note ~d(n)~ le nombre de nouveaux malades, ~n~ générations plus tard. Ainsi, $d(0)=1\,000$. Au bout de combien de jours une génération compte-t-elle moins de ~10~ nouveaux malades pour la première fois ?
4. Une part ~x~ de la population est protégée : ces personnes sont vaccinées ou déjà guéries. On suppose que leur protection est totale. Un malade ne contamine plus alors, en moyenne, que $R_0\times(1-x)$ personnes. L'épidémie recule quand ce nombre est plus petit que ~1~.
   a. Avec $R_0=3$, à partir de quelle part de personnes protégées l'épidémie recule-t-elle ?
   b. Pour la rougeole, $R_0$ est proche de ~15~. Répondre à la même question. Que remarque-t-on ?
