Girard Desargues était un mathématicien et architecte français du XVIIe siècle. Son théorème parle de deux triangles « en perspective » : vus depuis un point $O$, leurs sommets se cachent deux à deux.

**Théorème.** Deux triangles $ABC$ et $A'B'C'$ sont tels que les droites $(AA')$, $(BB')$ et $(CC')$ sont distinctes et se coupent en un point $O$, différent des six sommets. On suppose que $(AB)$ et $(A'B')$ se coupent en un point $K$, $(BC)$ et $(B'C')$ en un point $L$, $(CA)$ et $(C'A')$ en un point $M$. Alors **les points $K$, $L$ et $M$ sont alignés**.

**Outil : reconnaître un point d'une droite à ses coefficients.** Soit $O$, $A$ et $B$ trois points non alignés, et $N$ un point défini par $\overrightarrow{ON}=s\overrightarrow{OA}+t\overrightarrow{OB}$, où $s$ et $t$ sont des réels. Alors **$N$ est sur la droite $(AB)$ si et seulement si $s+t=1$**.

Démonstration. On a $\overrightarrow{AN}=\overrightarrow{ON}-\overrightarrow{OA}=(s-1)\overrightarrow{OA}+t\overrightarrow{OB}$. Le point $N$ est sur $(AB)$ si et seulement s'il existe un réel $\lambda$ tel que $\overrightarrow{AN}=\lambda\overrightarrow{AB}$, c'est-à-dire $\overrightarrow{AN}=-\lambda\overrightarrow{OA}+\lambda\overrightarrow{OB}$. Les vecteurs $\overrightarrow{OA}$ et $\overrightarrow{OB}$ ne sont pas colinéaires : l'égalité équivaut à $s-1=-\lambda$ et $t=\lambda$. Un tel $\lambda$ existe si et seulement si $s-1=-t$, c'est-à-dire $s+t=1$.

Exemple : si $\overrightarrow{ON}=\dfrac{1}{4}\overrightarrow{OA}+\dfrac{3}{4}\overrightarrow{OB}$, alors $N$ est sur $(AB)$, car la somme des coefficients est ~1~. En revanche, si $\overrightarrow{ON}=\overrightarrow{OA}+\overrightarrow{OB}$, la somme est ~2~ : $N$ n'est pas sur $(AB)$.

1. On suppose que les triangles sont dans deux plans **différents** : $ABC$ dans le plan $\mathcal{P}$ et $A'B'C'$ dans le plan $\mathcal{P}'$. Démontrer le théorème sans aucun calcul, en étudiant l'intersection de ces deux plans.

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

2. Les deux triangles sont maintenant dans un même plan, avec $\overrightarrow{OA'}=2\overrightarrow{OA}$, $\overrightarrow{OB'}=3\overrightarrow{OB}$ et $\overrightarrow{OC'}=\dfrac{3}{2}\overrightarrow{OC}$.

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

   Pourquoi la preuve de la question 1) ne permet-elle plus de conclure ? Écrire $\overrightarrow{OK}$ en fonction de $\overrightarrow{OA}$ et $\overrightarrow{OB}$ : on pourra utiliser le fait que $K$ est à la fois sur $(AB)$ et sur $(A'B')$. Faire de même pour $\overrightarrow{OL}$ et $\overrightarrow{OM}$, puis démontrer que $K$, $L$ et $M$ sont alignés.
3. On passe au cas général, dans le plan ou dans l'espace : $\overrightarrow{OA'}=a\overrightarrow{OA}$, $\overrightarrow{OB'}=b\overrightarrow{OB}$ et $\overrightarrow{OC'}=c\overrightarrow{OC}$, où $a$, $b$ et $c$ sont des réels non nuls, différents de ~1~ et deux à deux distincts. On pose :

   $$\alpha=\dfrac{a}{1-a}\,\,;\,\,\beta=\dfrac{b}{1-b}\,\,;\,\,\gamma=\dfrac{c}{1-c}$$

   Démontrer que $\alpha$, $\beta$ et $\gamma$ sont deux à deux distincts, puis que $(\alpha-\beta)\overrightarrow{OK}=\alpha\overrightarrow{OA}-\beta\overrightarrow{OB}$. En déduire le théorème.
4. On garde les notations de la question 3), mais on suppose $a=b$ et $c\neq a$. Que deviennent le point $K$ et la conclusion du théorème ?
