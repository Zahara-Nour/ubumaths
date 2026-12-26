Dans un pont suspendu, la route s'appelle le **tablier**. Des câbles verticaux, les **suspentes**, l'accrochent à un grand câble porteur, tendu entre deux pylônes. Le tablier est bien plus lourd que les câbles et son poids est réparti régulièrement : les physiciens montrent que le câble porteur a alors la forme d'une parabole.

On étudie un pont **imaginaire**. Ses pylônes sont distants de ~400~ m. En haut des pylônes, le câble est à ~45~ m au-dessus du tablier. Au milieu du pont, à son point le plus bas, il est à ~5~ m au-dessus du tablier. Sur la figure, les hauteurs sont agrandies.

```figure
fenetre: -23 ; 27 ; -6.2 ; 26
taille: grande
description: Un pont suspendu vu de face. Le tablier est horizontal. Les deux pylônes sont distants de 400 m. Le câble porteur part du haut d'un pylône, à 45 m au-dessus du tablier, descend jusqu'à 5 m au-dessus du tablier au milieu du pont, puis remonte jusqu'en haut de l'autre pylône. Sept suspentes verticales relient le câble au tablier. L'origine O du repère est sur le tablier, sous le point le plus bas du câble.
---
segment(point(-15, 0, visible=faux), point(-15, 13.75, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(-10, 0, visible=faux), point(-10, 7.5, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(-5, 0, visible=faux), point(-5, 3.75, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(0, 0, visible=faux), point(0, 2.5, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(5, 0, visible=faux), point(5, 3.75, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(10, 0, visible=faux), point(10, 7.5, visible=faux), couleur="orange", epaisseur=1.5)
segment(point(15, 0, visible=faux), point(15, 13.75, visible=faux), couleur="orange", epaisseur=1.5)
pour i de -20 a 19:
    segment(point(i, 0.05*i*i+2.5, visible=faux), point(i+1, 0.05*(i+1)*(i+1)+2.5, visible=faux), couleur="bleu", epaisseur=2.5)
segment(point(-20, -2, visible=faux), point(-20, 22.5, visible=faux), couleur="noir", epaisseur=3)
segment(point(20, -2, visible=faux), point(20, 22.5, visible=faux), couleur="noir", epaisseur=3)
segment(point(-22.5, 0, visible=faux), point(26, 0, visible=faux), couleur="noir", epaisseur=1.5)
segment(point(25.2, 0.45, visible=faux), point(26, 0, visible=faux), couleur="noir", epaisseur=1.5)
segment(point(25.2, -0.45, visible=faux), point(26, 0, visible=faux), couleur="noir", epaisseur=1.5)
segment(point(0, 2.5, visible=faux), point(0, 25, visible=faux), couleur="noir", epaisseur=1)
segment(point(-0.45, 24.2, visible=faux), point(0, 25, visible=faux), couleur="noir", epaisseur=1)
segment(point(0.45, 24.2, visible=faux), point(0, 25, visible=faux), couleur="noir", epaisseur=1)
segment(point(-20, -3.6, visible=faux), point(20, -3.6, visible=faux), couleur="gris", epaisseur=1)
segment(point(-20, -3.95, visible=faux), point(-20, -3.25, visible=faux), couleur="gris", epaisseur=1)
segment(point(20, -3.95, visible=faux), point(20, -3.25, visible=faux), couleur="gris", epaisseur=1)
segment(point(21.4, 0, visible=faux), point(21.4, 22.5, visible=faux), couleur="gris", epaisseur=1)
segment(point(21.049999999999997, 0, visible=faux), point(21.75, 0, visible=faux), couleur="gris", epaisseur=1)
segment(point(21.049999999999997, 22.5, visible=faux), point(21.75, 22.5, visible=faux), couleur="gris", epaisseur=1)
segment(point(0.9, 0, visible=faux), point(0.9, 2.5, visible=faux), couleur="gris", epaisseur=1)
segment(point(0.55, 0, visible=faux), point(1.25, 0, visible=faux), couleur="gris", epaisseur=1)
segment(point(0.55, 2.5, visible=faux), point(1.25, 2.5, visible=faux), couleur="gris", epaisseur=1)
texte(0, -5, "400 m")
texte(24.4, 11, "45 m")
texte(3, 1.1, "5 m")
texte(-1.1, -1.4, "O")
texte(26, -1.6, "x")
texte(-1.4, 24.5, "y")
```

Pour décrire le câble par une fonction, on choisit un repère : celui de la figure. Son origine $O$ est sur le tablier, sous le point le plus bas du câble. L'axe des abscisses suit le tablier. On note ~f(x)~ la hauteur du câble au-dessus du tablier, en mètres, à l'abscisse ~x~, avec ~x~ dans $[-200\,;200]$.

1. Exprimer ~f(x)~ en fonction de ~x~. Dresser le tableau de variation de ~f~.
2. On pose une suspente tous les ~50~ m, de ~x=-150~ à ~x=150~. Calculer la longueur totale des ~7~ suspentes.
3. On fixe des projecteurs sur le câble, à ~30~ m au-dessus du tablier. À quelle distance horizontale du pylône le plus proche chaque projecteur se trouve-t-il ? Arrondir à ~1~ m.
4. Une ingénieure préfère mesurer les distances depuis le pylône de gauche. Pour elle, ~x~ est la distance à ce pylône, en mètres, avec ~x~ dans $[0\,;400]$. La hauteur du câble est alors ~g(x)=0.001x^2-0.4x+45~. Avec cette fonction, retrouver par le calcul le point le plus bas du câble. On pourra commencer par résoudre l'équation ~g(x)=45~.
