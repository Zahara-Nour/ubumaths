Un atelier fabrique des grands sacs et des petits sacs en cuir. Il manque de cuir, de temps et de fermoirs. Combien de sacs de chaque sorte faut-il fabriquer pour gagner le plus d'argent ?

| | grand sac | petit sac | disponible |
| --- | --- | --- | --- |
| cuir (feuilles) | $2$ | $1$ | $60$ |
| travail (heures) | $1$ | $1$ | $40$ |
| fermoirs | $1$ | $0$ | $25$ |
| bénéfice (€) | $50$ | $30$ | |

On note ~x~ le nombre de grands sacs et ~y~ le nombre de petits sacs. Une fabrication est représentée par le point $(x\,;y)$.

**Un premier outil : une droite partage le plan en deux.** On cherche tous les points dont les coordonnées vérifient $x+2y\leqslant8$.

*Exemple.* On isole ~y~ : $2y\leqslant-x+8$, donc $y\leqslant-0.5x+4$. On trace la droite d'équation $y=-0.5x+4$. Pour une abscisse ~x~ donnée, le point de la droite a pour ordonnée ~-0.5x+4~. Les points cherchés ont une ordonnée plus petite, ou égale : **ce sont les points de la droite et ceux qui sont au-dessous.** Ils forment un **demi-plan**, en bleu sur la figure. Il continue au-delà du cadre.

```figure
fenetre: -1.5 ; 9.5 ; -1.5 ; 5.5
taille: moyenne
axes: oui
grille: 1
description: Une droite descendante passe par les points de coordonnées (0 ; 4) et (8 ; 0). La partie du plan située au-dessous est colorée en bleu.
---
zone(point(-1.5, -1.5, visible=faux), point(9.5, -1.5, visible=faux), point(9.5, -0.75, visible=faux), point(-1.5, 4.75, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25)
droite(point(0, 4, visible=faux), point(8, 0, visible=faux), couleur="bleu", epaisseur=3)
texte(7.2, 2, "x + 2y = 8", couleur="bleu")
```

*Contrôle.* Pour le point $(0\,;0)$, on a $0+2\times0=0$ et $0\leqslant8$ : il est du bon côté. Pour le point $(6\,;3)$, on a $6+2\times3=12$ et ~12>8~ : il est de l'autre côté.

*Droite verticale.* Les points tels que $x\leqslant5$ sont ceux de la droite verticale d'équation ~x=5~ et ceux qui sont à sa gauche.

*Plusieurs inégalités.* Les points qui vérifient plusieurs inégalités sont dans tous les demi-plans à la fois. Avec $x\geqslant0$, $y\geqslant0$ et $x+2y\leqslant8$, on obtient le triangle de sommets $(0\,;0)$, $(8\,;0)$ et $(0\,;4)$.

**Un second outil : les droites de même bénéfice.**

*Exemple.* Un autre atelier fabrique ~x~ bracelets et ~y~ ceintures. Un bracelet demande ~1~ h de travail et rapporte ~3~ €. Une ceinture demande ~2~ h et rapporte ~4~ €. On dispose de ~8~ h. Les points possibles vérifient $x\geqslant0$, $y\geqslant0$ et $x+2y\leqslant8$ : ils forment un triangle de sommets $(0\,;0)$, $(8\,;0)$ et $(0\,;4)$. Le bénéfice, en euros, est ~3x+4y~.

Le bénéfice vaut ~12~ € quand ~3x+4y=12~, c'est-à-dire $y=-0.75x+3$. Il vaut ~24~ € quand $y=-0.75x+6$. Ces deux droites ont la même pente, ~-0.75~ : elles sont parallèles. **Plus le bénéfice est grand, plus la droite est haute.**

```figure
fenetre: -1.5 ; 9.5 ; -1.5 ; 7
taille: moyenne
axes: oui
grille: 1
description: Le triangle de sommets (0 ; 0), (8 ; 0) et (0 ; 4) est coloré. Deux droites parallèles, marquées 12 € et 24 €, descendent ; la plus haute touche le triangle au seul point (8 ; 0).
---
polygone(point(0, 0, visible=faux), point(8, 0, visible=faux), point(0, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2)
droite(point(0, 3, visible=faux), point(4, 0, visible=faux), couleur="orange", trait="tirets", epaisseur=2)
droite(point(0, 6, visible=faux), point(8, 0, visible=faux), couleur="orange", epaisseur=3)
point(8, 0, couleur="noir", etiquette="aucune")
texte(1, 0.7, "12 €", couleur="orange")
texte(4.8, 3.6, "24 €", couleur="orange")
```

On fait donc glisser la droite vers le haut, sans changer sa pente, tant qu'elle touche le triangle. Le dernier contact est ici le sommet $(8\,;0)$, avec un bénéfice de ~24~ €.

*Pourquoi un sommet ?* Au dernier contact, aucun point de la région n'est au-dessus de la droite : le contact est donc sur le bord. Supposons que la droite touche un côté entre ses deux extrémités. Elle ne peut pas le traverser, car une extrémité serait alors au-dessus d'elle. Le côté entier est donc sur la droite, avec ses deux sommets. Dans tous les cas, **le plus grand bénéfice est atteint en un sommet**, et parfois sur tout un côté.

Il suffit donc de calculer le bénéfice aux sommets :

| sommet | $(0\,;0)$ | $(8\,;0)$ | $(0\,;4)$ |
| --- | --- | --- | --- |
| bénéfice (€) | $0$ | $24$ | $16$ |

*Attention aux nombres entiers.* On ne vend pas une moitié de ceinture. La réponse convient si les coordonnées du sommet sont entières. C'est le cas ici : ~8~ bracelets et aucune ceinture.

1. Revenir aux sacs.
   a. Écrire les inégalités que doivent vérifier ~x~ et ~y~. Dans un repère, avec ~1~ cm pour ~5~ sacs sur chaque axe, représenter la région des points qui les vérifient toutes. Calculer les coordonnées de ses sommets.
   b. Déterminer la fabrication qui rapporte le plus, et ce bénéfice.
2. Une démonstration sans graphique.
   a. Trouver deux nombres ~m~ et ~n~ tels que, pour tous les nombres ~x~ et ~y~ : $50x+30y=m(x+y)+n(2x+y)$.
   b. En déduire une démonstration du résultat de la question 1) b), qui n'utilise ni graphique ni sommet. Montrer aussi qu'aucune autre fabrication ne rapporte autant.
3. Le prix du grand sac change. Un petit sac rapporte toujours ~30~ €.
   a. Quelle est la meilleure fabrication si un grand sac rapporte ~70~ € ?
   b. Et s'il rapporte ~60~ € ? Donner toutes les réponses possibles.
4. Une ressource de plus. Un grand sac rapporte de nouveau ~50~ €, et un petit sac ~30~ €.
   a. L'atelier peut obtenir une seule chose de plus : une heure de travail, une feuille de cuir ou un fermoir. Dans chaque cas, de combien le plus grand bénéfice augmente-t-il ?
   b. Quel lien peut-on faire avec la question 2) ?
