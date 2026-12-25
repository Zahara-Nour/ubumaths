Dans l'espace, l'alignement vient de l'intersection de deux plans. Dans un seul plan, on le démontre en calculant avec des vecteurs d'origine $O$.

1. Le point $K$ est sur $(AB)$, qui est contenue dans $\mathcal{P}$, donc $K$ est dans $\mathcal{P}$. Il est aussi sur $(A'B')$, qui est contenue dans $\mathcal{P}'$, donc $K$ est dans $\mathcal{P}'$. De même, $L$ est sur $(BC)$ et sur $(B'C')$, et $M$ est sur $(CA)$ et sur $(C'A')$ : ces deux points sont aussi dans les deux plans.

   Or $\mathcal{P}$ et $\mathcal{P}'$ sont différents et ont au moins un point commun : leur intersection est une droite. Les points $K$, $L$ et $M$ sont tous les trois sur cette droite : **ils sont alignés**.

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

2. Les deux triangles sont dans le même plan : on a $\mathcal{P}=\mathcal{P}'$. L'intersection est le plan tout entier, et non plus une droite : dire que $K$, $L$ et $M$ y sont n'apprend plus rien.

   **Le point $K$.** Les points $O$, $A$ et $B$ ne sont pas alignés, car $(AA')$ et $(BB')$ sont distinctes ; de même pour $O$, $A'$ et $B'$. Comme $K$ est sur $(AB)$ et sur $(A'B')$, l'outil donne deux réels $s$ et $t$ tels que :

   $$\begin{align*} \overrightarrow{OK} &= s\overrightarrow{OA}+(1-s)\overrightarrow{OB} \\ \overrightarrow{OK} &= t\overrightarrow{OA'}+(1-t)\overrightarrow{OB'} \\ &= 2t\overrightarrow{OA}+3(1-t)\overrightarrow{OB} \end{align*}$$

   Les vecteurs $\overrightarrow{OA}$ et $\overrightarrow{OB}$ ne sont pas colinéaires : les coefficients sont égaux. Donc $s=2t$ et $1-s=3(1-t)$. En remplaçant, $1-2t=3-3t$, d'où $t=2$ et $s=4$ :

   $$\overrightarrow{OK}=4\overrightarrow{OA}-3\overrightarrow{OB}$$

   **Le point $L$.** De même, avec $s\overrightarrow{OB}+(1-s)\overrightarrow{OC}$ et $t\overrightarrow{OB'}+(1-t)\overrightarrow{OC'}$, on obtient $s=3t$ et $1-s=\dfrac{3}{2}(1-t)$. Donc $2-6t=3-3t$, d'où $t=-\dfrac{1}{3}$ et $s=-1$ :

   $$\overrightarrow{OL}=-\overrightarrow{OB}+2\overrightarrow{OC}$$

   **Le point $M$.** Avec $s\overrightarrow{OA}+(1-s)\overrightarrow{OC}$ et $t\overrightarrow{OA'}+(1-t)\overrightarrow{OC'}$, on obtient $s=2t$ et $1-s=\dfrac{3}{2}(1-t)$. Donc $2-4t=3-3t$, d'où $t=-1$ et $s=-2$ :

   $$\overrightarrow{OM}=-2\overrightarrow{OA}+3\overrightarrow{OC}$$

   **L'alignement.** On soustrait :

   $$\begin{align*} \overrightarrow{KL} &= \overrightarrow{OL}-\overrightarrow{OK} \\ &= -4\overrightarrow{OA}+2\overrightarrow{OB}+2\overrightarrow{OC} \end{align*}$$

   $$\begin{align*} \overrightarrow{KM} &= \overrightarrow{OM}-\overrightarrow{OK} \\ &= -6\overrightarrow{OA}+3\overrightarrow{OB}+3\overrightarrow{OC} \end{align*}$$

   On a donc $\overrightarrow{KM}=\dfrac{3}{2}\overrightarrow{KL}$ : **les points $K$, $L$ et $M$ sont alignés**.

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

3. **Trois nombres distincts.** On réduit au même dénominateur :

   $$\begin{align*} \alpha-\beta &= \dfrac{a(1-b)-b(1-a)}{(1-a)(1-b)} \\ &= \dfrac{a-b}{(1-a)(1-b)} \end{align*}$$

   Comme $a\neq b$, on a $\alpha\neq\beta$. Le même calcul donne $\beta\neq\gamma$ et $\gamma\neq\alpha$.

   **L'égalité de $K$.** Soit $N$ le point tel que $(\alpha-\beta)\overrightarrow{ON}=\alpha\overrightarrow{OA}-\beta\overrightarrow{OB}$. En divisant par $\alpha-\beta$, on écrit $\overrightarrow{ON}$ avec les coefficients $\dfrac{\alpha}{\alpha-\beta}$ et $-\dfrac{\beta}{\alpha-\beta}$, dont la somme est ~1~ : $N$ est sur $(AB)$.

   D'autre part, $\overrightarrow{OA}=\dfrac{1}{a}\overrightarrow{OA'}$, et $\dfrac{\alpha}{a}=\dfrac{1}{1-a}$. Or :

   $$1+\alpha=\dfrac{1-a+a}{1-a}=\dfrac{1}{1-a}$$

   Donc $\alpha\overrightarrow{OA}=(1+\alpha)\overrightarrow{OA'}$. De même, $\beta\overrightarrow{OB}=(1+\beta)\overrightarrow{OB'}$. On obtient :

   $$(\alpha-\beta)\overrightarrow{ON}=(1+\alpha)\overrightarrow{OA'}-(1+\beta)\overrightarrow{OB'}$$

   On divise par $\alpha-\beta$. La somme des coefficients est :

   $$\dfrac{(1+\alpha)-(1+\beta)}{\alpha-\beta}=1$$

   Donc $N$ est aussi sur $(A'B')$. Or $(AB)$ et $(A'B')$ sont distinctes, sinon $(AA')$ et $(BB')$ seraient confondues : elles n'ont qu'un point commun, et $N=K$. On a donc démontré que $(\alpha-\beta)\overrightarrow{OK}=\alpha\overrightarrow{OA}-\beta\overrightarrow{OB}$.

   **L'alignement.** Le même raisonnement, avec $b$ et $c$, puis avec $c$ et $a$, donne :

   $$\begin{align*} (\beta-\gamma)\overrightarrow{OL} &= \beta\overrightarrow{OB}-\gamma\overrightarrow{OC} \\ (\gamma-\alpha)\overrightarrow{OM} &= \gamma\overrightarrow{OC}-\alpha\overrightarrow{OA} \end{align*}$$

   Quand on ajoute les trois égalités, tout se simplifie à droite :

   $$(\alpha-\beta)\overrightarrow{OK}+(\beta-\gamma)\overrightarrow{OL}+(\gamma-\alpha)\overrightarrow{OM}=\vec{0}$$

   On remplace $\overrightarrow{OL}$ par $\overrightarrow{OK}+\overrightarrow{KL}$ et $\overrightarrow{OM}$ par $\overrightarrow{OK}+\overrightarrow{KM}$. Le coefficient de $\overrightarrow{OK}$ devient $(\alpha-\beta)+(\beta-\gamma)+(\gamma-\alpha)=0$. Il reste :

   $$(\beta-\gamma)\overrightarrow{KL}+(\gamma-\alpha)\overrightarrow{KM}=\vec{0}$$

   Comme $\beta-\gamma\neq0$, on peut écrire $\overrightarrow{KL}=-\dfrac{\gamma-\alpha}{\beta-\gamma}\overrightarrow{KM}$. Ces vecteurs sont colinéaires : **les points $K$, $L$ et $M$ sont alignés**. Le théorème est démontré, dans le plan comme dans l'espace.

4. On a $\overrightarrow{A'B'}=\overrightarrow{OB'}-\overrightarrow{OA'}=a\overrightarrow{OB}-a\overrightarrow{OA}=a\overrightarrow{AB}$ : les droites $(AB)$ et $(A'B')$ sont parallèles. Elles sont distinctes, comme à la question 3) : **le point $K$ n'existe pas**.

   Les égalités de $L$ et de $M$ restent vraies, car $b\neq c$ et $c\neq a$. Comme $a=b$, on a $\beta=\alpha$. En changeant les signes dans l'égalité de $M$, on obtient :

   $$\begin{align*} (\alpha-\gamma)\overrightarrow{OL} &= \alpha\overrightarrow{OB}-\gamma\overrightarrow{OC} \\ (\alpha-\gamma)\overrightarrow{OM} &= \alpha\overrightarrow{OA}-\gamma\overrightarrow{OC} \end{align*}$$

   On soustrait la seconde égalité de la première :

   $$(\alpha-\gamma)\overrightarrow{ML}=\alpha\overrightarrow{AB}$$

   Les nombres $\alpha-\gamma$ et $\alpha$ ne sont pas nuls : $\overrightarrow{ML}$ et $\overrightarrow{AB}$ sont colinéaires et non nuls. **La droite $(ML)$ est parallèle à $(AB)$**, donc aussi à $(A'B')$. Les trois droites qui devaient passer par $K$ ont toutes la même direction.
