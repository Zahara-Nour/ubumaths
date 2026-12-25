Dans l'espace, l'alignement vient de l'intersection de deux plans. Dans un seul plan, on le démontre en calculant avec des vecteurs d'origine $O$.

1.
   a. Les droites $(AA')$ et $(BB')$ sont distinctes et se coupent en $O$ : elles définissent un plan. Il contient $A$, $A'$, $B$ et $B'$ : **ces quatre points sont dans un même plan**.

      Dans l'espace, deux droites prises au hasard ne sont en général ni sécantes ni parallèles. Ici, $(AB)$ et $(A'B')$ sont coplanaires : elles sont sécantes ou parallèles. Il est donc naturel de supposer qu'elles se coupent.

   b. $K$ est sur $(AB)$, qui est contenue dans $\mathcal{P}$, donc $K$ est dans $\mathcal{P}$. $K$ est aussi sur $(A'B')$, qui est contenue dans $\mathcal{P}'$, donc $K$ est dans $\mathcal{P}'$. **C'est vrai aussi pour $L$ et $M$**, avec les droites $(BC)$ et $(B'C')$, puis $(CA)$ et $(C'A')$.

   c. Les plans $\mathcal{P}$ et $\mathcal{P}'$ sont différents et ont au moins le point $K$ en commun : leur intersection est **une droite**. D'après la question 1) b), les points $K$, $L$ et $M$ sont tous les trois sur cette droite : **ils sont alignés**.

   ```figure
   fenetre: -3 ; 10 ; -8.2 ; 1.2
   taille: grande
   description: Trois droites passant par un point O, dessinées en perspective. Le triangle ABC, en bleu, et le triangle A'B'C', en orange, ont leurs sommets sur ces trois droites. Les côtés prolongés se coupent en K, L et M, qui sont sur une droite verte.
   ---
   O = point(0, 0, etiquette="haut")
   A = point(-0.8, -2.7, etiquette="gauche")
   B = point(1.2, -3.7, etiquette="bas-gauche")
   C = point(3.8, -2.5, etiquette="haut")
   A' = point(-1.8, -6.08, etiquette="bas-gauche")
   B' = point(2.1, -6.48, etiquette="bas")
   C' = point(5.32, -3.5, etiquette="bas-droite")
   K = point(7.95, -7.08, etiquette="droite", couleur="vert")
   L = point(9, -0.1, etiquette="droite", couleur="vert")
   M = point(8.67, -2.29, etiquette="droite", couleur="vert")
   D1 = point(7.84, -7.77, visible=faux)
   D2 = point(9.1, 0.6, visible=faux)
   segment(D1, D2, couleur="vert", epaisseur=2)
   segment(B, K, couleur="bleu", trait="pointilles")
   segment(B', K, couleur="orange", trait="pointilles")
   segment(C, L, couleur="bleu", trait="pointilles")
   segment(C', L, couleur="orange", trait="pointilles")
   segment(C, M, couleur="bleu", trait="pointilles")
   segment(C', M, couleur="orange", trait="pointilles")
   segment(O, A', couleur="gris")
   segment(O, B', couleur="gris")
   segment(O, C', couleur="gris")
   segment(A, B, couleur="bleu", epaisseur=2)
   segment(B, C, couleur="bleu", epaisseur=2)
   segment(A, C, couleur="bleu", trait="tirets", epaisseur=2)
   segment(A', B', couleur="orange", epaisseur=2)
   segment(B', C', couleur="orange", epaisseur=2)
   segment(A', C', couleur="orange", trait="tirets", epaisseur=2)
   ```

2.
   a. Les deux triangles sont dans le même plan : on a $\mathcal{P}=\mathcal{P}'$. L'intersection est le plan tout entier, et non plus une droite : dire que $K$, $L$ et $M$ sont dans cette intersection **n'apprend plus rien**.

   b. Comme $\overrightarrow{OA}=\dfrac{1}{2}\overrightarrow{OA'}$ et $\overrightarrow{OB}=\dfrac{1}{3}\overrightarrow{OB'}$ :

      $$\begin{align*} \overrightarrow{OK} &= 4\overrightarrow{OA}-3\overrightarrow{OB} \\ &= 2\overrightarrow{OA'}-\overrightarrow{OB'} \end{align*}$$

      Les points $O$, $A$ et $B$ ne sont pas alignés, car $(AA')$ et $(BB')$ sont distinctes. Comme ~4+(-3)=1~, l'outil donne : $K$ est sur $(AB)$. De même, $O$, $A'$ et $B'$ ne sont pas alignés et ~2+(-1)=1~ : $K$ est sur $(A'B')$.

      Ces deux droites sont distinctes, sinon $(AA')$ et $(BB')$ seraient confondues. Elles n'ont donc qu'un point commun : **$K$ est l'intersection de $(AB)$ et $(A'B')$**.

   c. On remplace $\overrightarrow{OB}$ par $\dfrac{1}{3}\overrightarrow{OB'}$, $\overrightarrow{OC}$ par $\dfrac{2}{3}\overrightarrow{OC'}$ et $\overrightarrow{OA}$ par $\dfrac{1}{2}\overrightarrow{OA'}$ :

      $$\begin{align*} \overrightarrow{OL} &= -\overrightarrow{OB}+2\overrightarrow{OC} \\ &= -\dfrac{1}{3}\overrightarrow{OB'}+\dfrac{4}{3}\overrightarrow{OC'} \end{align*}$$

      $$\begin{align*} \overrightarrow{OM} &= -2\overrightarrow{OA}+3\overrightarrow{OC} \\ &= -\overrightarrow{OA'}+2\overrightarrow{OC'} \end{align*}$$

      Dans chaque écriture, la somme des coefficients est ~1~ : pour $\overrightarrow{OL}$, ~-1+2=1~ et $-\dfrac{1}{3}+\dfrac{4}{3}=1$ ; pour $\overrightarrow{OM}$, ~-2+3=1~ et ~-1+2=1~. Donc **$L$ est l'intersection de $(BC)$ et $(B'C')$, et $M$ celle de $(CA)$ et $(C'A')$**.

   d. On soustrait :

      $$\begin{align*} \overrightarrow{KL} &= \overrightarrow{OL}-\overrightarrow{OK} \\ &= -4\overrightarrow{OA}+2\overrightarrow{OB}+2\overrightarrow{OC} \end{align*}$$

      $$\begin{align*} \overrightarrow{KM} &= \overrightarrow{OM}-\overrightarrow{OK} \\ &= -6\overrightarrow{OA}+3\overrightarrow{OB}+3\overrightarrow{OC} \end{align*}$$

      On a donc $\overrightarrow{KM}=\dfrac{3}{2}\overrightarrow{KL}$ : ces vecteurs sont colinéaires, et **les points $K$, $L$ et $M$ sont alignés**.

   ```figure
   fenetre: -0.8 ; 7 ; -2 ; 6
   taille: grande
   description: Dans le plan, trois droites passant par O. Le triangle ABC, en bleu, et le triangle A'B'C', en orange, ont leurs sommets sur ces trois droites. Les côtés prolongés se coupent en K, L et M, qui sont sur une droite verte.
   ---
   O = point(0, 0, etiquette="bas-gauche")
   A = point(2, 2, etiquette="haut-gauche")
   B = point(2, 1, etiquette="haut-gauche")
   C = point(3, 1, etiquette="bas")
   A' = point(4, 4, etiquette="haut-droite")
   B' = point(6, 3, etiquette="droite")
   C' = point(4.5, 1.5, etiquette="bas-droite")
   K = point(2, 5, etiquette="haut-droite", couleur="vert")
   L = point(4, 1, etiquette="bas-gauche", couleur="vert")
   M = point(5, -1, etiquette="droite", couleur="vert")
   D1 = point(1.7, 5.6, visible=faux)
   D2 = point(5.3, -1.6, visible=faux)
   segment(D1, D2, couleur="vert", epaisseur=2)
   segment(A, K, couleur="bleu", trait="pointilles")
   segment(A', K, couleur="orange", trait="pointilles")
   segment(C, L, couleur="bleu", trait="pointilles")
   segment(C', L, couleur="orange", trait="pointilles")
   segment(C, M, couleur="bleu", trait="pointilles")
   segment(C', M, couleur="orange", trait="pointilles")
   segment(O, A', couleur="gris")
   segment(O, B', couleur="gris")
   segment(O, C', couleur="gris")
   segment(A, B, couleur="bleu", epaisseur=2)
   segment(B, C, couleur="bleu", epaisseur=2)
   segment(C, A, couleur="bleu", epaisseur=2)
   segment(A', B', couleur="orange", epaisseur=2)
   segment(B', C', couleur="orange", epaisseur=2)
   segment(C', A', couleur="orange", epaisseur=2)
   ```

3.
   a. On réduit au même dénominateur :

      $$\begin{align*} \alpha-\beta &= \dfrac{a(1-b)-b(1-a)}{(1-a)(1-b)} \\ &= \dfrac{a-b}{(1-a)(1-b)} \end{align*}$$

      Comme $a\neq b$, ce nombre n'est pas nul : $\alpha\neq\beta$. Le même calcul avec les autres lettres donne $\beta\neq\gamma$ et $\gamma\neq\alpha$ : **les trois nombres sont deux à deux distincts**.

   b. On divise par $\alpha-\beta$, qui n'est pas nul :

      $$\overrightarrow{OK}=\dfrac{\alpha}{\alpha-\beta}\overrightarrow{OA}-\dfrac{\beta}{\alpha-\beta}\overrightarrow{OB}$$

      La somme des coefficients est $\dfrac{\alpha-\beta}{\alpha-\beta}=1$, et $O$, $A$ et $B$ ne sont pas alignés : d'après l'outil, **$K$ est sur $(AB)$**.

   c. On a $\overrightarrow{OA}=\dfrac{1}{a}\overrightarrow{OA'}$ et $\dfrac{\alpha}{a}=\dfrac{1}{1-a}$. Or :

      $$1+\alpha=\dfrac{1-a+a}{1-a}=\dfrac{1}{1-a}$$

      Donc $\alpha\overrightarrow{OA}=(1+\alpha)\overrightarrow{OA'}$. De même, $\beta\overrightarrow{OB}=(1+\beta)\overrightarrow{OB'}$. On obtient :

      $$(\alpha-\beta)\overrightarrow{OK}=(1+\alpha)\overrightarrow{OA'}-(1+\beta)\overrightarrow{OB'}$$

      On divise encore par $\alpha-\beta$. La somme des coefficients est :

      $$\dfrac{(1+\alpha)-(1+\beta)}{\alpha-\beta}=1$$

      Donc **$K$ est aussi sur $(A'B')$** : c'est bien l'intersection de $(AB)$ et $(A'B')$, comme dans le théorème.

   d. On remplace $a$ et $b$ par $b$ et $c$, puis par $c$ et $a$. Les trois égalités sont :

      $$\begin{align*} (\alpha-\beta)\overrightarrow{OK} &= \alpha\overrightarrow{OA}-\beta\overrightarrow{OB} \\ (\beta-\gamma)\overrightarrow{OL} &= \beta\overrightarrow{OB}-\gamma\overrightarrow{OC} \\ (\gamma-\alpha)\overrightarrow{OM} &= \gamma\overrightarrow{OC}-\alpha\overrightarrow{OA} \end{align*}$$

      Quand on les ajoute, tout se simplifie à droite :

      $$(\alpha-\beta)\overrightarrow{OK}+(\beta-\gamma)\overrightarrow{OL}+(\gamma-\alpha)\overrightarrow{OM}=\vec{0}$$

      On remplace $\overrightarrow{OL}$ par $\overrightarrow{OK}+\overrightarrow{KL}$ et $\overrightarrow{OM}$ par $\overrightarrow{OK}+\overrightarrow{KM}$. Le coefficient de $\overrightarrow{OK}$ devient $(\alpha-\beta)+(\beta-\gamma)+(\gamma-\alpha)=0$. Il reste :

      $$(\beta-\gamma)\overrightarrow{KL}+(\gamma-\alpha)\overrightarrow{KM}=\vec{0}$$

      Comme $\beta-\gamma\neq0$, on peut écrire $\overrightarrow{KL}=-\dfrac{\gamma-\alpha}{\beta-\gamma}\overrightarrow{KM}$. Ces vecteurs sont colinéaires : **les points $K$, $L$ et $M$ sont alignés**. Le théorème est démontré, dans le plan comme dans l'espace.

      Contrôle avec la question 2) : $\alpha=-2$, $\beta=-\dfrac{3}{2}$ et $\gamma=-3$, donc $\dfrac{3}{2}\overrightarrow{KL}-\overrightarrow{KM}=\vec{0}$. C'est bien l'égalité trouvée.

4.
   a. On a $\overrightarrow{A'B'}=\overrightarrow{OB'}-\overrightarrow{OA'}=a\overrightarrow{OB}-a\overrightarrow{OA}=a\overrightarrow{AB}$ : les droites $(AB)$ et $(A'B')$ sont **parallèles**. Elles sont distinctes, comme à la question 2) b) : elles n'ont aucun point commun, et $K$ n'existe pas.

   b. Comme $a=b$, on a $\beta=\alpha$. En changeant les signes dans l'égalité de $M$, on obtient :

      $$\begin{align*} (\alpha-\gamma)\overrightarrow{OL} &= \alpha\overrightarrow{OB}-\gamma\overrightarrow{OC} \\ (\alpha-\gamma)\overrightarrow{OM} &= \alpha\overrightarrow{OA}-\gamma\overrightarrow{OC} \end{align*}$$

      On soustrait la seconde égalité de la première :

      $$(\alpha-\gamma)\overrightarrow{ML}=\alpha\overrightarrow{AB}$$

      Les nombres $\alpha-\gamma$ et $\alpha$ ne sont pas nuls : $\overrightarrow{ML}$ et $\overrightarrow{AB}$ sont colinéaires et non nuls. **La droite $(ML)$ est parallèle à $(AB)$**, donc aussi à $(A'B')$. Les trois droites qui devaient passer par $K$ ont toutes la même direction.
