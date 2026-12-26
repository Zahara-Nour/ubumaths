Un bassin carré est entouré d'une bordure de dalles. Le bassin mesure ~n~ mètres de côté, où ~n~ est un entier. Les dalles sont des carrés de ~1~ m de côté. La bordure a l'épaisseur d'une seule dalle et fait tout le tour du bassin, coins compris. Combien de dalles faut-il ?

```figure
fenetre: -0.2 ; 14.2 ; -1.2 ; 5.2
taille: grande
description: Trois bassins carrés bleus de 1, 2 et 3 mètres de côté, dessinés côte à côte. Chacun est entouré d'une bordure de dalles carrées orange, d'une seule épaisseur.
---
pour i de 0 a 2:
    polygone(point(0+i, 0, visible=faux), point(0+i+1, 0, visible=faux), point(0+i+1, 0+1, visible=faux), point(0+i, 0+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(0+i, 2, visible=faux), point(0+i+1, 2, visible=faux), point(0+i+1, 2+1, visible=faux), point(0+i, 2+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour j de 1 a 1:
    polygone(point(0, j, visible=faux), point(0+1, j, visible=faux), point(0+1, j+1, visible=faux), point(0, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(2, j, visible=faux), point(2+1, j, visible=faux), point(2+1, j+1, visible=faux), point(2, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour i de 1 a 1:
    pour j de 1 a 1:
        polygone(point(0+i, j, visible=faux), point(0+i+1, j, visible=faux), point(0+i+1, j+1, visible=faux), point(0+i, j+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
texte(1.5, -0.7, "n = 1")
pour i de 0 a 3:
    polygone(point(4+i, 0, visible=faux), point(4+i+1, 0, visible=faux), point(4+i+1, 0+1, visible=faux), point(4+i, 0+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(4+i, 3, visible=faux), point(4+i+1, 3, visible=faux), point(4+i+1, 3+1, visible=faux), point(4+i, 3+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour j de 1 a 2:
    polygone(point(4, j, visible=faux), point(4+1, j, visible=faux), point(4+1, j+1, visible=faux), point(4, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(7, j, visible=faux), point(7+1, j, visible=faux), point(7+1, j+1, visible=faux), point(7, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour i de 1 a 2:
    pour j de 1 a 2:
        polygone(point(4+i, j, visible=faux), point(4+i+1, j, visible=faux), point(4+i+1, j+1, visible=faux), point(4+i, j+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
texte(6.0, -0.7, "n = 2")
pour i de 0 a 4:
    polygone(point(9+i, 0, visible=faux), point(9+i+1, 0, visible=faux), point(9+i+1, 0+1, visible=faux), point(9+i, 0+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(9+i, 4, visible=faux), point(9+i+1, 4, visible=faux), point(9+i+1, 4+1, visible=faux), point(9+i, 4+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour j de 1 a 3:
    polygone(point(9, j, visible=faux), point(9+1, j, visible=faux), point(9+1, j+1, visible=faux), point(9, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
    polygone(point(13, j, visible=faux), point(13+1, j, visible=faux), point(13+1, j+1, visible=faux), point(13, j+1, visible=faux), couleur="noir", remplissage="orange", opacite_fond=0.6)
pour i de 1 a 3:
    pour j de 1 a 3:
        polygone(point(9+i, j, visible=faux), point(9+i+1, j, visible=faux), point(9+i+1, j+1, visible=faux), point(9+i, j+1, visible=faux), couleur="noir", remplissage="bleu", opacite_fond=0.6)
texte(11.5, -0.7, "n = 3")
```

1. Observer.
   a. Compter les dalles pour ~n=1~, pour ~n=2~ et pour ~n=3~.
   b. Dessiner le bassin de ~4~ m de côté avec sa bordure. Combien y a-t-il de dalles ?
2. Quatre façons de compter. Quatre élèves proposent chacun une formule pour le nombre de dalles autour d'un bassin de ~n~ mètres de côté.

   | Élève | Formule |
   | --- | --- |
   | Ali | $4(n+1)$ |
   | Bruna | $2(n+2)+2n$ |
   | Chloé | $(n+2)^2-n^2$ |
   | Driss | $4(n+2)$ |

   a. Voici comment trois d'entre eux ont compté. Retrouver qui a parlé : Ali, Bruna ou Chloé ?

      - Premier élève : « Je compte deux côtés entiers, avec leurs coins. J'ajoute les deux autres côtés, sans les coins. »
      - Deuxième élève : « Je compte le grand carré, bassin et bordure ensemble. J'enlève le bassin. »
      - Troisième élève : « Je tourne autour du bassin. Je coupe la bordure en quatre bandes de même longueur, avec un seul coin dans chaque bande. »

   b. Montrer que les formules d'Ali, de Bruna et de Chloé sont toutes égales à ~4n+4~.
   c. Driss compte quatre côtés entiers, avec leurs coins. Quelle est son erreur ? Comment corriger sa formule ?
3. Une suite. On note ~u(n)~ le nombre de dalles autour du bassin de ~n~ mètres de côté. Ainsi, ~u(n)=4n+4~.
   a. Calculer ~u(n+1)-u(n)~. Quelle est la nature de la suite ~u~ ? Expliquer sur la figure d'où viennent les dalles ajoutées quand le côté du bassin augmente de ~1~ m.
   b. Combien de dalles faut-il pour un bassin de ~25~ m de côté ?
   c. Dans un repère, placer les points de coordonnées $(n\,;u(n))$ pour ~n~ allant de ~1~ à ~6~. Que remarque-t-on ?
4. On dispose de ~150~ dalles.
   a. Quel est le côté du plus grand bassin que l'on peut entourer ?
   b. Combien de dalles reste-t-il alors ?
   c. Avec ~202~ dalles, peut-on entourer un bassin en utilisant toutes les dalles ?
5. L'eau et les dalles. L'aire du bassin est ~n^2~ mètres carrés.
   a. Calculer cette aire pour ~n~ allant de ~1~ à ~5~. La suite des aires est-elle arithmétique ?
   b. Comparer l'aire du bassin et le nombre de dalles pour ~n=4~, puis pour ~n=5~. Que se passe-t-il ensuite, quand ~n~ continue d'augmenter ?
