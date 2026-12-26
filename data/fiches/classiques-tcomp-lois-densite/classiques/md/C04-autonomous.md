Ada et Basile se donnent rendez-vous entre 12 h et 13 h, sans préciser l'heure. Chacun arrive à un instant au hasard, attend l'autre ~15~ minutes, puis s'en va. Quelle est la probabilité qu'ils se rencontrent ?

On note ~X~ l'heure d'arrivée d'Ada et ~Y~ celle de Basile, en minutes après midi. On suppose que ~X~ et ~Y~ sont indépendantes et suivent la loi uniforme sur $[0\,;60]$. Le point $M(X\,;Y)$ est alors un point au hasard dans un carré de côté ~60~.

```figure
fenetre: -9 ; 68 ; -11 ; 68
taille: moyenne
description: Un carré vide de côté 60, quadrillé de 5 en 5. En abscisse, l'arrivée d'Ada, X, de 0 à 60 ; en ordonnée, l'arrivée de Basile, Y, de 0 à 60.
---
pour i de 1 a 11:
    segment(point(5*i, 0, visible=faux), point(5*i, 60, visible=faux), couleur="gris", epaisseur=0.5)
    segment(point(0, 5*i, visible=faux), point(60, 5*i, visible=faux), couleur="gris", epaisseur=0.5)
polygone(point(0, 0, visible=faux), point(60, 0, visible=faux), point(60, 60, visible=faux), point(0, 60, visible=faux), couleur="noir", epaisseur=2)
texte(0, -3.5, "0", couleur="noir")
texte(15, -3.5, "15", couleur="noir")
texte(30, -3.5, "30", couleur="noir")
texte(45, -3.5, "45", couleur="noir")
texte(60, -3.5, "60", couleur="noir")
texte(-4, 15, "15", couleur="noir")
texte(-4, 30, "30", couleur="noir")
texte(-4, 45, "45", couleur="noir")
texte(-4, 60, "60", couleur="noir")
texte(30, -8.5, "X : arrivée d'Ada", couleur="noir")
texte(17, 64.5, "Y : arrivée de Basile", couleur="noir")
```

On admet que la probabilité que ~M~ tombe dans une partie du carré est égale à l'aire de cette partie divisée par l'aire du carré.

1. Traduire la rencontre par une condition sur ~X~ et ~Y~. Reproduire le carré, y colorier la partie qui correspond à la rencontre, puis calculer la probabilité cherchée.
2. Ils décident de s'attendre ~a~ minutes au lieu de ~15~, où ~a~ est un nombre de $[0\,;60]$. Exprimer la probabilité de rencontre en fonction de ~a~. Combien de minutes doivent-ils s'attendre pour avoir une chance sur deux de se rencontrer ? Et pour ~90~ % de chances ? Arrondir au dixième.
3. On note ~D~ le temps qui sépare les deux arrivées, en minutes : c'est l'écart entre ~X~ et ~Y~. Déterminer la fonction de répartition de ~D~ sur $[0\,;60]$, une densité, puis son espérance. Interpréter.
4. On revient à une attente de ~15~ minutes. On note $g(x)$ la probabilité que Basile rencontre Ada quand elle arrive ~x~ minutes après midi. Exprimer $g(x)$ en fonction de ~x~, en distinguant trois cas. On admet que la probabilité de rencontre est la valeur moyenne de ~g~ sur $[0\,;60]$ : retrouver ainsi le résultat de la question 1).
