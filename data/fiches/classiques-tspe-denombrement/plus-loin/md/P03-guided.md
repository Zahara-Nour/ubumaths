À un guichet, une entrée coûte ~5~ €. Une file de ~2n~ clients attend, avec $n\geqslant1$ : ~n~ clients ont un seul billet, de ~5~ €, et les ~n~ autres ont un seul billet, de ~10~ €. La caisse est vide au départ. Chaque client qui paie avec ~10~ € doit recevoir un billet de ~5~ €. Dans combien d'ordres la file peut-elle passer sans que le caissier soit bloqué ?

**Le code.** On écrit une lettre par client, dans l'ordre de la file : M (« monte ») s'il paie avec un billet de ~5~ €, D (« descend ») s'il paie avec un billet de ~10~ €. Une file est donc un mot formé de ~n~ lettres M et de ~n~ lettres D.

On trace le chemin correspondant : il part de la hauteur ~0~, monte de ~1~ pour chaque M et descend de ~1~ pour chaque D. La hauteur est le nombre de billets de ~5~ € dans la caisse. On dit que la file **passe** si la hauteur n'est jamais négative ; sinon, elle est **bloquée**. On note $c(n)$ le nombre de files de ~2n~ clients qui passent : ce sont les **nombres de Catalan**.

1. **Des files courtes.**
   a. Calculer les hauteurs successives pour les files MMDD et MDDM. Laquelle passe ?
   b. Écrire la liste des files qui passent pour ~n=1~, ~n=2~, puis ~n=3~. En déduire $c(1)$, $c(2)$ et $c(3)$.
   c. Expliquer pourquoi il y a en tout $\dbinom{2n}{n}$ files de ~2n~ clients, bloquées ou non.
2. **Un outil nouveau : la réflexion.** On trace maintenant le chemin en entier, même pour une file bloquée. Ce chemin descend sous la hauteur ~0~ : comme il varie de ~1~ à chaque pas, il passe par la hauteur $-1$. On repère son **premier** passage à $-1$. On garde le début du chemin jusqu'à ce passage ; dans toute la suite, on remplace chaque M par un D et chaque D par un M. La suite du chemin est ainsi remplacée par son symétrique par rapport à la droite de hauteur $-1$. Le nouveau chemin s'appelle le **chemin réfléchi**.

   Sur la figure, la file est MDDMMMDD (en bleu). La fin du chemin réfléchi est en pointillés orange.

   ```figure
   fenetre: -1 ; 8.5 ; -4.5 ; 2.5
   grille: oui
   description: Un chemin bleu part de la hauteur 0, monte une fois, descend deux fois et touche la hauteur -1, puis monte trois fois et descend deux fois ; il finit à la hauteur 0. En pointillés orange, après le premier passage à -1, la suite du chemin est remplacée par son symétrique, qui finit à la hauteur -2.
   ---
   segment(point(0, 0, visible=faux), point(8, 0, visible=faux), couleur="noir", epaisseur=2)
   segment(point(0, -1, visible=faux), point(8, -1, visible=faux), couleur="gris", epaisseur=2)
   segment(point(0, 0, visible=faux), point(1, 1, visible=faux), couleur="bleu", epaisseur=3)
   segment(point(1, 1, visible=faux), point(2, 0, visible=faux), couleur="bleu", epaisseur=3)
   segment(point(2, 0, visible=faux), point(3, -1, visible=faux), couleur="bleu", epaisseur=3)
   segment(point(3, -1, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=3)
   segment(point(4, 0, visible=faux), point(5, 1, visible=faux), couleur="bleu", epaisseur=3)
   segment(point(5, 1, visible=faux), point(6, 2, visible=faux), couleur="bleu", epaisseur=3)
   segment(point(6, 2, visible=faux), point(7, 1, visible=faux), couleur="bleu", epaisseur=3)
   segment(point(7, 1, visible=faux), point(8, 0, visible=faux), couleur="bleu", epaisseur=3)
   segment(point(3, -1, visible=faux), point(4, -2, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
   segment(point(4, -2, visible=faux), point(5, -3, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
   segment(point(5, -3, visible=faux), point(6, -4, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
   segment(point(6, -4, visible=faux), point(7, -3, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
   segment(point(7, -3, visible=faux), point(8, -2, visible=faux), couleur="orange", trait="pointilles", epaisseur=3)
   texte(-0.5, 0, "0", couleur="noir")
   texte(-0.5, -1, "-1", couleur="noir")
   ```

   a. Après combien de clients le chemin bleu atteint-il $-1$ pour la première fois ? Écrire le mot du chemin réfléchi. À quelle hauteur finit-il ?
   b. Montrer que le chemin réfléchi d'une file bloquée finit toujours à la hauteur $-2$. En déduire qu'il contient ~n-1~ lettres M et ~n+1~ lettres D.
   c. Réciproquement, on prend un chemin de ~2n~ pas, formé de ~n-1~ lettres M et de ~n+1~ lettres D. Expliquer pourquoi il passe par la hauteur $-1$, puis pourquoi il est le chemin réfléchi d'une file bloquée et d'une seule.
   d. En déduire le nombre de files bloquées, puis que :

      $$c(n)=\dbinom{2n}{n}-\dbinom{2n}{n+1}$$

3. **Une formule et une probabilité.**
   a. Montrer que $\dbinom{2n}{n+1}=\dfrac{n}{n+1}\dbinom{2n}{n}$. En déduire que :

      $$c(n)=\dfrac{1}{n+1}\dbinom{2n}{n}$$

   b. Vérifier cette formule pour ~n=3~, puis calculer $c(4)$, $c(5)$ et $c(6)$.
   c. Les clients se rangent au hasard : tous les ordres de M et de D sont équiprobables. Quelle est la probabilité que la file passe ? La calculer pour ~20~ clients. Que devient-elle quand ~n~ tend vers $+\infty$ ?
4. **Une relation entre les nombres de Catalan.** On pose $c(0)=1$ : une file vide passe. On prend une file de ~2n+2~ clients qui passe, avec $n\geqslant0$, et on la coupe au **premier retour** à la hauteur ~0~ après le départ.
   a. Expliquer pourquoi cette file s'écrit M, puis X, puis D, puis Y, où X et Y sont deux files qui passent, éventuellement vides, et où le D est le premier retour à ~0~.
   b. On suppose que X compte ~2k~ clients. Combien Y en compte-t-elle ? En déduire que :

      $$\begin{align*} c(n+1) &= c(0)\times c(n) \\ &+c(1)\times c(n-1) \\ &+\ldots+c(n)\times c(0) \end{align*}$$

   c. Retrouver $c(4)$ avec cette relation.
5. **Les mêmes nombres ailleurs.**
   a. Une écriture formée de parenthèses est correcte si chaque parenthèse ouverte est refermée plus loin, comme `(())()`. L'écriture `())(` ne l'est pas. Expliquer pourquoi il y a $c(n)$ écritures correctes avec ~n~ paires de parenthèses. Les écrire toutes pour ~n=3~.
   b. On découpe un polygone convexe en triangles en traçant des diagonales qui ne se coupent pas à l'intérieur du polygone. Les sommets sont numérotés. On note $t(m)$ le nombre de découpages d'un polygone à ~m~ côtés, donc $t(3)=1$. On convient que $t(2)=1$ : un segment n'a rien à découper. À l'aide de dessins, trouver $t(4)$ et $t(5)$.
   c. Soit ~n~ un entier naturel. On fixe un côté d'un polygone à ~n+3~ côtés. Dans un découpage, ce côté appartient à un seul triangle. Ce triangle laisse ~k~ sommets d'un côté et ~n-k~ de l'autre. Montrer que :

      $$\begin{align*} t(n+3) &= t(2)\times t(n+2) \\ &+t(3)\times t(n+1) \\ &+\ldots+t(n+2)\times t(2) \end{align*}$$

      En déduire que $t(n+2)=c(n)$ pour tout entier naturel ~n~. De combien de façons peut-on découper un hexagone ?
6. **Un programme.** La fonction `catalan(m)` renvoie la liste des nombres $c(0)$, $c(1)$, …, $c(m)$, calculés avec la relation de la question 4). Compléter les pointillés, puis exécuter `catalan(10)`.

   ```python
   def catalan(m):
       c = [1]
       for n in range(m):
           somme = 0
           for k in range(n + 1):
               somme = somme + ......
           c.append(somme)
       return c

   print(catalan(10))
   ```
