Le temps de demain, l'opérateur téléphonique d'un client : un système passe au hasard d'un état à un autre. Le mathématicien russe Andreï Markov étudie de telles suites d'états au début du vingtième siècle. En 1913, il les applique à la suite des voyelles et des consonnes dans *Eugène Onéguine*, un roman en vers de Pouchkine.

**Chaîne de Markov.** Un système peut se trouver dans plusieurs **états**. À chaque étape, il change d'état ou il y reste, au hasard. C'est une chaîne de Markov si les probabilités de ces passages ne dépendent que de l'état présent : ni du passé, ni du numéro de l'étape.

Exemple : chaque matin, une machine marche ou est en panne. Si elle marche, elle marche encore le lendemain avec la probabilité ~0.9~. Si elle est en panne, elle marche le lendemain avec la probabilité ~0.3~.

**Graphe.** Chaque état est un rond. Chaque flèche porte la probabilité de passer de l'état de départ à l'état d'arrivée ; une boucle signifie que le système reste dans le même état. Les probabilités des flèches qui partent d'un même état ont pour somme ~1~.

```figure
fenetre: -4.3 ; 4.3 ; -1.08 ; 1.08
taille: moyenne
description: Deux ronds, « marche » et « panne ». Flèche de marche vers panne : 0.1. Flèche de panne vers marche : 0.3. Boucle sur marche : 0.9. Boucle sur panne : 0.7.
---
cercle(point(-1.85, 0, visible=faux), rayon=0.9, couleur="bleu")
cercle(point(1.85, 0, visible=faux), rayon=0.9, couleur="orange")
texte(-1.85, 0, "marche")
texte(1.85, 0, "panne")
vecteur(point(-0.985, 0.25, visible=faux), point(0.985, 0.25, visible=faux), couleur="bleu")
vecteur(point(0.985, -0.25, visible=faux), point(-0.985, -0.25, visible=faux), couleur="orange")
texte(0, 0.5, "0.1", couleur="bleu")
texte(0, -0.5, "0.3", couleur="orange")
arc(point(-3, 0, visible=faux), rayon=0.55, debut=49.889, fin=288.111, couleur="bleu")
vecteur(point(-2.829, -0.523, visible=faux), point(-2.646, -0.421, visible=faux), couleur="bleu")
texte(-3.97, 0, "0.9", couleur="bleu")
arc(point(3, 0, visible=faux), rayon=0.55, debut=229.889, fin=468.111, couleur="orange")
vecteur(point(2.829, 0.523, visible=faux), point(2.646, 0.421, visible=faux), couleur="orange")
texte(3.97, 0, "0.7", couleur="orange")
```

**Matrice de transition.** C'est le tableau de ces probabilités. Une ligne correspond à un état de départ, une colonne à un état d'arrivée. Ici, dans l'ordre marche, panne :

$$M=\begin{pmatrix} 0.9 & 0.1 \\ 0.3 & 0.7 \end{pmatrix}$$

Par exemple, ~0.3~ (ligne 2, colonne 1) est la probabilité de passer de la panne à la marche.

**Distribution.** C'est la ligne formée des probabilités de chaque état, à une étape donnée. Leur somme est ~1~. Si, ce matin, la machine marche avec la probabilité ~0.6~, la distribution est $\begin{pmatrix} 0.6 & 0.4 \end{pmatrix}$.

**Produit d'une ligne par une matrice.** D'après la formule des probabilités totales, la machine marche demain avec la probabilité :

$$0.6\times0.9+0.4\times0.3=0.66$$

On a multiplié chaque nombre de la ligne par le nombre de même rang de la colonne 1 de ~M~, puis on a ajouté. La colonne 2 donne de même la probabilité de la panne : $0.6\times0.1+0.4\times0.7=0.34$. On écrit :

$$\begin{pmatrix} 0.6 & 0.4 \end{pmatrix}\times M=\begin{pmatrix} 0.66 & 0.34 \end{pmatrix}$$

Ainsi, **distribution d'une étape × matrice = distribution de l'étape suivante**.

**Distribution invariante.** C'est une distribution que ce produit ne change pas. Ici, $\begin{pmatrix} 0.75 & 0.25 \end{pmatrix}$ est invariante, car $0.75\times0.9+0.25\times0.3=0.75$ et $0.75\times0.1+0.25\times0.7=0.25$.

1. **Le temps qu'il fait.** Dans ce modèle, chaque jour est sec ou pluvieux. Après un jour sec, le lendemain est sec avec la probabilité ~0.8~. Après un jour de pluie, le lendemain est sec avec la probabilité ~0.4~. On note ~s_n~ la probabilité qu'il fasse sec dans ~n~ jours s'il fait sec aujourd'hui, et ~r_n~ cette probabilité s'il pleut aujourd'hui. Écrire la matrice de transition, puis exprimer ~s_n~ et ~r_n~ en fonction de ~n~. Le temps d'aujourd'hui a-t-il une influence sur les prévisions à long terme ?
2. **Trois opérateurs.** Trois opérateurs téléphoniques, A, B et C, se partagent des clients. Dans ce modèle, chaque client choisit une fois par an, selon la matrice de transition ~K~ (dans l'ordre A, B, C) :

   $$K=\begin{pmatrix} 0.8 & 0.1 & 0.1 \\ 0.2 & 0.7 & 0.1 \\ 0.2 & 0.2 & 0.6 \end{pmatrix}$$

   On choisit un client au hasard. On note ~a_n~, ~b_n~ et ~c_n~ les probabilités qu'il soit chez A, chez B et chez C après ~n~ années : ce sont aussi les parts de marché des opérateurs. Au départ, la distribution est $\begin{pmatrix} 0.2 & 0.3 & 0.5 \end{pmatrix}$.
   a. Déterminer les limites des trois parts de marché, et vérifier qu'elles forment une distribution invariante. On pourra commencer par ~a_n~ et ~c_n~, en utilisant ~a_n+b_n+c_n=1~.
   b. Une fois cette distribution atteinte, les clients changent-ils encore d'opérateur ? Expliquer, pour A, pourquoi sa part de marché ne change plus.
3. **Toujours une limite ?** Imaginer une chaîne de Markov à deux états qui a une distribution invariante, mais dont la distribution n'a pas de limite pour un certain état de départ. On pourra penser à une lampe qui clignote.
