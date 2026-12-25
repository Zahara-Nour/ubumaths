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

1. **Le temps qu'il fait.** Dans ce modèle, chaque jour est sec ou pluvieux. Après un jour sec, le lendemain est sec avec la probabilité ~0.8~. Après un jour de pluie, le lendemain est sec avec la probabilité ~0.4~.
   a. Dessiner le graphe et écrire la matrice de transition ~T~, dans l'ordre sec, pluie.
   b. Aujourd'hui, il fait sec. On note ~s_n~ la probabilité qu'il fasse sec dans ~n~ jours ; ainsi ~s_0=1~. Calculer ~s_1~ et ~s_2~.
   c. Montrer que, pour tout entier naturel ~n~, ~s_{n+1}=0.4s_n+0.4~.
   d. Trouver la suite constante, égale à un nombre ~k~, qui vérifie cette relation. Montrer que la suite ~(s_n-k)~ est géométrique, puis exprimer ~s_n~ en fonction de ~n~. Quelle est la limite de ~(s_n)~ ?
   e. On suppose maintenant qu'il pleut aujourd'hui, et on note ~r_n~ la probabilité qu'il fasse sec dans ~n~ jours ; ainsi ~r_0=0~. La suite ~(r_n)~ vérifie la même relation que ~(s_n)~ : pourquoi ? Calculer ~r_1~, ~r_2~ et ~r_3~, puis exprimer ~r_n~ en fonction de ~n~. Comparer les limites de ~(s_n)~ et de ~(r_n)~.
   f. Calculer $\begin{pmatrix} 0.8 & 0.2 \end{pmatrix}\times T$, puis $\begin{pmatrix} 0.4 & 0.6 \end{pmatrix}\times T$. On range ces deux résultats, dans cet ordre, dans les deux lignes d'une matrice notée ~T^2~. Que signifie le nombre de la ligne 2, colonne 1 de ~T^2~ ?
2. **Trois opérateurs.** Trois opérateurs téléphoniques, A, B et C, se partagent des clients. Dans ce modèle, chaque client choisit une fois par an, selon la matrice de transition ~K~ (dans l'ordre A, B, C) :

   $$K=\begin{pmatrix} 0.8 & 0.1 & 0.1 \\ 0.2 & 0.7 & 0.1 \\ 0.2 & 0.2 & 0.6 \end{pmatrix}$$

   On choisit un client au hasard. On note ~a_n~, ~b_n~ et ~c_n~ les probabilités qu'il soit chez A, chez B et chez C après ~n~ années : ce sont aussi les parts de marché des opérateurs. Au départ, la distribution est $\begin{pmatrix} 0.2 & 0.3 & 0.5 \end{pmatrix}$.
   a. Que signifie le nombre ~0.7~ de la matrice ~K~ ? Calculer la distribution après un an.
   b. Montrer que, pour tout entier naturel ~n~, ~a_{n+1}=0.6a_n+0.2~ et ~c_{n+1}=0.5c_n+0.1~. On pourra utiliser ~a_n+b_n+c_n=1~.
   c. Exprimer ~a_n~ et ~c_n~ en fonction de ~n~, puis en déduire ~b_n~.
   d. Déterminer les limites des suites ~(a_n)~, ~(b_n)~ et ~(c_n)~. Vérifier que ces trois limites forment une distribution invariante.
   e. On suppose que cette distribution invariante est atteinte. Quelle part de l'ensemble des clients quitte A chaque année ? Quelle part arrive chez A ? Les clients sont-ils figés, comme les parts de marché ?
3. **Toujours une limite ?** Une lampe clignote : à chaque seconde, si elle est allumée, elle s'éteint ; si elle est éteinte, elle s'allume.
   a. Écrire la matrice de transition ~L~, dans l'ordre allumée, éteinte. Vérifier que $\begin{pmatrix} 0.5 & 0.5 \end{pmatrix}$ est une distribution invariante.
   b. Au départ, la lampe est allumée : la distribution est $\begin{pmatrix} 1 & 0 \end{pmatrix}$. Donner les distributions des quatre étapes suivantes. La probabilité que la lampe soit allumée après ~n~ secondes a-t-elle une limite ?
   c. Quand une chaîne de Markov a une distribution invariante, s'en approche-t-elle toujours ?
