Girard Desargues était un mathématicien et architecte français du XVIIe siècle. Son théorème parle de deux triangles « en perspective » : vus depuis un point $O$, leurs sommets se cachent deux à deux.

**Théorème.** Deux triangles $ABC$ et $A'B'C'$ sont tels que les droites $(AA')$, $(BB')$ et $(CC')$ sont distinctes et se coupent en un point $O$, différent des six sommets. On suppose que $(AB)$ et $(A'B')$ se coupent en un point $K$, $(BC)$ et $(B'C')$ en un point $L$, $(CA)$ et $(C'A')$ en un point $M$. Alors **les points $K$, $L$ et $M$ sont alignés**.

**Outil : reconnaître un point d'une droite à ses coefficients.** Soit $O$, $A$ et $B$ trois points non alignés, et $N$ un point défini par $\overrightarrow{ON}=s\overrightarrow{OA}+t\overrightarrow{OB}$, où $s$ et $t$ sont des réels. Alors **$N$ est sur la droite $(AB)$ si et seulement si $s+t=1$**.

Démonstration. On a $\overrightarrow{AN}=\overrightarrow{ON}-\overrightarrow{OA}=(s-1)\overrightarrow{OA}+t\overrightarrow{OB}$. Le point $N$ est sur $(AB)$ si et seulement s'il existe un réel $\lambda$ tel que $\overrightarrow{AN}=\lambda\overrightarrow{AB}$, c'est-à-dire $\overrightarrow{AN}=-\lambda\overrightarrow{OA}+\lambda\overrightarrow{OB}$. Les vecteurs $\overrightarrow{OA}$ et $\overrightarrow{OB}$ ne sont pas colinéaires : l'égalité équivaut à $s-1=-\lambda$ et $t=\lambda$. Un tel $\lambda$ existe si et seulement si $s-1=-t$, c'est-à-dire $s+t=1$.

Exemple : si $\overrightarrow{ON}=\dfrac{1}{4}\overrightarrow{OA}+\dfrac{3}{4}\overrightarrow{OB}$, alors $N$ est sur $(AB)$, car la somme des coefficients est ~1~. En revanche, si $\overrightarrow{ON}=\overrightarrow{OA}+\overrightarrow{OB}$, la somme est ~2~ : $N$ n'est pas sur $(AB)$.

1. Dans l'espace, une preuve sans calcul. On suppose que les triangles sont dans deux plans **différents** : $ABC$ dans le plan $\mathcal{P}$ et $A'B'C'$ dans le plan $\mathcal{P}'$.

   ```figure
   fenetre: -3 ; 6.6 ; -7.6 ; 1
   taille: moyenne
   description: Trois droites passant par un point O, dessinées en perspective. Le triangle ABC, en bleu, et le triangle A'B'C', en orange, ont leurs sommets sur ces trois droites.
   ---
   O = point(0, 0, etiquette="haut")
   A = point(-0.8, -2.7, etiquette="gauche")
   B = point(1.2, -3.7, etiquette="bas-gauche")
   C = point(3.8, -2.5, etiquette="haut-droite")
   A' = point(-1.8, -6.08, etiquette="bas-gauche")
   B' = point(2.1, -6.48, etiquette="bas")
   C' = point(5.32, -3.5, etiquette="bas-droite")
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

   a. Démontrer que les points $A$, $B$, $A'$ et $B'$ sont dans un même plan. Pourquoi est-ce important pour les droites $(AB)$ et $(A'B')$ ?
   b. Démontrer que $K$ est à la fois dans $\mathcal{P}$ et dans $\mathcal{P}'$. Est-ce vrai aussi pour $L$ et $M$ ?
   c. Quelle est l'intersection de $\mathcal{P}$ et $\mathcal{P}'$ ? Conclure.
2. Un exemple dans le plan. Les deux triangles sont maintenant dans un même plan, avec $\overrightarrow{OA'}=2\overrightarrow{OA}$, $\overrightarrow{OB'}=3\overrightarrow{OB}$ et $\overrightarrow{OC'}=\dfrac{3}{2}\overrightarrow{OC}$.

   ```figure
   fenetre: -0.8 ; 7 ; -0.6 ; 4.6
   taille: moyenne
   description: Dans le plan, trois droites passant par O. Le triangle ABC, en bleu, et le triangle A'B'C', en orange, ont leurs sommets sur ces trois droites.
   ---
   O = point(0, 0, etiquette="bas-gauche")
   A = point(2, 2, etiquette="haut-gauche")
   B = point(2, 1, etiquette="haut-gauche")
   C = point(3, 1, etiquette="bas-droite")
   A' = point(4, 4, etiquette="haut-droite")
   B' = point(6, 3, etiquette="droite")
   C' = point(4.5, 1.5, etiquette="bas-droite")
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

   a. Pourquoi la preuve de la question 1) ne permet-elle plus de conclure ?
   b. Soit $K$ le point tel que $\overrightarrow{OK}=4\overrightarrow{OA}-3\overrightarrow{OB}$. Écrire $\overrightarrow{OK}$ en fonction de $\overrightarrow{OA'}$ et $\overrightarrow{OB'}$, puis démontrer que $K$ est l'intersection de $(AB)$ et $(A'B')$.
   c. Soit $L$ et $M$ les points tels que $\overrightarrow{OL}=-\overrightarrow{OB}+2\overrightarrow{OC}$ et $\overrightarrow{OM}=-2\overrightarrow{OA}+3\overrightarrow{OC}$. Démontrer de même que $L$ est l'intersection de $(BC)$ et $(B'C')$, et $M$ celle de $(CA)$ et $(C'A')$.
   d. Exprimer $\overrightarrow{KL}$ et $\overrightarrow{KM}$ en fonction de $\overrightarrow{OA}$, $\overrightarrow{OB}$ et $\overrightarrow{OC}$. Conclure.
3. Le cas général, dans le plan ou dans l'espace. On pose $\overrightarrow{OA'}=a\overrightarrow{OA}$, $\overrightarrow{OB'}=b\overrightarrow{OB}$ et $\overrightarrow{OC'}=c\overrightarrow{OC}$, où $a$, $b$ et $c$ sont des réels non nuls, différents de ~1~ et deux à deux distincts. On pose aussi :

   $$\alpha=\dfrac{a}{1-a}\,\,;\,\,\beta=\dfrac{b}{1-b}\,\,;\,\,\gamma=\dfrac{c}{1-c}$$

   a. Démontrer que $\alpha-\beta=\dfrac{a-b}{(1-a)(1-b)}$. En déduire que $\alpha$, $\beta$ et $\gamma$ sont deux à deux distincts.
   b. Soit $K$ le point tel que $(\alpha-\beta)\overrightarrow{OK}=\alpha\overrightarrow{OA}-\beta\overrightarrow{OB}$. Démontrer que $K$ est sur $(AB)$.
   c. Vérifier que $\alpha\overrightarrow{OA}=(1+\alpha)\overrightarrow{OA'}$. En déduire que $K$ est aussi sur $(A'B')$.
   d. Écrire sans refaire les calculs les deux égalités analogues pour $L$ et pour $M$. Ajouter les trois égalités, puis démontrer que :

      $$(\beta-\gamma)\overrightarrow{KL}+(\gamma-\alpha)\overrightarrow{KM}=\vec{0}$$

      Conclure.
4. Un cas exclu. On garde les notations de la question 3), mais on suppose $a=b$ et $c\neq a$.
   a. Démontrer que $(AB)$ et $(A'B')$ sont parallèles : le point $K$ n'existe pas.
   b. À l'aide des égalités de $L$ et de $M$, exprimer $(\alpha-\gamma)\overrightarrow{ML}$ en fonction de $\overrightarrow{AB}$. Que peut-on dire de la droite $(ML)$ ?
