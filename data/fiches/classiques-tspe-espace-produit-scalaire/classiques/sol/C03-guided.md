On traduit chaque orthogonalité par un produit scalaire nul. Pour prouver qu'une droite est orthogonale à un plan, on la compare à deux droites sécantes de ce plan.

1.
   a. On a $\overrightarrow{CD}=\vec{d}-\vec{c}$, $\overrightarrow{DB}=\vec{b}-\vec{d}$ et $\overrightarrow{BC}=\vec{c}-\vec{b}$. La somme est donc égale à :

      $$\begin{align*} &\vec{b}\cdot(\vec{d}-\vec{c})+\vec{c}\cdot(\vec{b}-\vec{d})+\vec{d}\cdot(\vec{c}-\vec{b}) \\ &=\vec{b}\cdot\vec{d}-\vec{b}\cdot\vec{c}+\vec{c}\cdot\vec{b} \\ &\ \ \ -\vec{c}\cdot\vec{d}+\vec{d}\cdot\vec{c}-\vec{d}\cdot\vec{b} \\ &=0 \end{align*}$$

      **La somme des trois produits scalaires est nulle.**
   b. Si deux de ces produits scalaires sont nuls, le troisième l'est aussi. **Les arêtes du troisième couple sont donc orthogonales.**

2. La droite $(AH)$ est la hauteur issue de ~A~, ou bien ~H=A~. Dans les deux cas, $\overrightarrow{AH}$ est orthogonal à tout vecteur du plan $(BCD)$, donc $\overrightarrow{AH}\cdot\overrightarrow{CD}=0$. De même, $\overrightarrow{BH}$ est orthogonal à tout vecteur du plan $(ACD)$, donc $\overrightarrow{BH}\cdot\overrightarrow{CD}=0$. Alors :

   $$\begin{align*} \overrightarrow{AB}\cdot\overrightarrow{CD} &= (\overrightarrow{AH}+\overrightarrow{HB})\cdot\overrightarrow{CD} \\ &= \overrightarrow{AH}\cdot\overrightarrow{CD}-\overrightarrow{BH}\cdot\overrightarrow{CD} \\ &= 0 \end{align*}$$

   **Les droites $(AB)$ et $(CD)$ sont orthogonales.**

3.
   a. Un point ~M~ est dans ~P~ si et seulement si $\overrightarrow{AM}\cdot\overrightarrow{CD}=0$. Or $\overrightarrow{AB}\cdot\overrightarrow{CD}=0$, donc **~B~ est dans ~P~**.

      La hauteur issue de ~A~ passe par ~A~ et elle est orthogonale au plan $(BCD)$, donc à $(CD)$. Tout point ~M~ de cette hauteur vérifie $\overrightarrow{AM}\cdot\overrightarrow{CD}=0$ : elle est contenue dans ~P~. De même, la hauteur issue de ~B~ passe par le point ~B~ de ~P~ et elle est orthogonale à $(CD)$. **Les deux hauteurs sont contenues dans ~P~.**
   b. Supposons ces hauteurs parallèles. Un vecteur directeur commun serait normal aux plans $(BCD)$ et $(ACD)$, qui seraient donc parallèles. Comme ils ont la droite $(CD)$ en commun, ils seraient confondus, et ~A~, ~B~, ~C~ et ~D~ seraient dans un même plan. C'est impossible dans un tétraèdre.

      Les deux hauteurs sont dans un même plan et ne sont pas parallèles : elles sont sécantes. **Les hauteurs issues de ~A~ et de ~B~ se coupent si et seulement si $(AB)$ et $(CD)$ sont orthogonales.**

4.
   a. Le point ~H~ est sur la hauteur issue de ~A~, donc $\overrightarrow{AH}\cdot\overrightarrow{BD}=0$. Il est sur la hauteur issue de ~B~, donc $\overrightarrow{BH}\cdot\overrightarrow{AD}=0$. Les arêtes opposées sont orthogonales. Donc :

      $$\begin{align*} \overrightarrow{CH}\cdot\overrightarrow{BD} &= \overrightarrow{CA}\cdot\overrightarrow{BD}+\overrightarrow{AH}\cdot\overrightarrow{BD}=0 \\ \overrightarrow{CH}\cdot\overrightarrow{AD} &= \overrightarrow{CB}\cdot\overrightarrow{AD}+\overrightarrow{BH}\cdot\overrightarrow{AD}=0 \end{align*}$$

      Les vecteurs $\overrightarrow{BD}$ et $\overrightarrow{AD}$ ne sont pas colinéaires et dirigent le plan $(ABD)$. Le vecteur $\overrightarrow{CH}$ est donc orthogonal à ce plan : **~H~ est sur la hauteur issue de ~C~**.
   b. De même, $\overrightarrow{AH}\cdot\overrightarrow{BC}=0$ et $\overrightarrow{BH}\cdot\overrightarrow{AC}=0$, donc :

      $$\begin{align*} \overrightarrow{DH}\cdot\overrightarrow{BC} &= \overrightarrow{DA}\cdot\overrightarrow{BC}+\overrightarrow{AH}\cdot\overrightarrow{BC}=0 \\ \overrightarrow{DH}\cdot\overrightarrow{AC} &= \overrightarrow{DB}\cdot\overrightarrow{AC}+\overrightarrow{BH}\cdot\overrightarrow{AC}=0 \end{align*}$$

      Les vecteurs $\overrightarrow{BC}$ et $\overrightarrow{AC}$ ne sont pas colinéaires et dirigent le plan $(ABC)$ : **~H~ est sur la hauteur issue de ~D~**.

      Réciproquement, si les quatre hauteurs ont un point commun, la question 2), appliquée à chaque couple de sommets, montre que les arêtes opposées sont orthogonales. **Les quatre hauteurs ont un point commun si et seulement si les arêtes opposées sont orthogonales deux à deux.**

5.
   a. On calcule les vecteurs des arêtes opposées :

      $$\overrightarrow{AB}\begin{pmatrix}5\\0\\0\end{pmatrix},\ \overrightarrow{CD}\begin{pmatrix}0\\-1\\2\end{pmatrix}$$

      $$\overrightarrow{AC}\begin{pmatrix}2\\3\\0\end{pmatrix},\ \overrightarrow{BD}\begin{pmatrix}-3\\2\\2\end{pmatrix}$$

      $\overrightarrow{AB}\cdot\overrightarrow{CD}=0$ et $\overrightarrow{AC}\cdot\overrightarrow{BD}=-6+6=0$. D'après la question 1) b), le troisième couple est aussi formé d'arêtes orthogonales : **~ABCD~ est orthocentrique**.

      On vérifie ~H~ avec deux produits scalaires par hauteur. On utilise aussi $\overrightarrow{BC}\begin{pmatrix}-3\\3\\0\end{pmatrix}$ et $\overrightarrow{AD}\begin{pmatrix}2\\2\\2\end{pmatrix}$.

      - $\overrightarrow{AH}\begin{pmatrix}2\\2\\1\end{pmatrix}$ est orthogonal à $\overrightarrow{BC}$ (~-6+6=0~) et à $\overrightarrow{CD}$ (~-2+2=0~).
      - $\overrightarrow{BH}\begin{pmatrix}-3\\2\\1\end{pmatrix}$ est orthogonal à $\overrightarrow{AC}$ (~-6+6=0~) et à $\overrightarrow{CD}$ (~-2+2=0~).
      - $\overrightarrow{CH}\begin{pmatrix}0\\-1\\1\end{pmatrix}$ est orthogonal à $\overrightarrow{AB}$ et à $\overrightarrow{AD}$ (~-2+2=0~).
      - $\overrightarrow{DH}\begin{pmatrix}0\\0\\-1\end{pmatrix}$ est orthogonal à $\overrightarrow{AB}$ et à $\overrightarrow{AC}$.

      Chaque fois, les deux vecteurs d'arêtes ne sont pas colinéaires et dirigent la face opposée. **Le point ~H~ est sur les quatre hauteurs.**

   b. D'après les questions 2) et 3), appliquées à d'autres sommets, les hauteurs issues de deux sommets se coupent si et seulement si l'arête qui joint ces sommets est orthogonale à l'arête opposée. On calcule :

      $$\begin{align*} \overrightarrow{EF}\cdot\overrightarrow{GK} &= 1\times0+0\times0+0\times1=0 \\ \overrightarrow{EG}\cdot\overrightarrow{FK} &= 1\times0+1\times1+0\times1=1 \\ \overrightarrow{EK}\cdot\overrightarrow{FG} &= 1\times0+1\times1+1\times0=1 \end{align*}$$

      **La hauteur issue de ~E~ coupe celle issue de ~F~, mais ni celle issue de ~G~, ni celle issue de ~K~.** Ce tétraèdre n'est pas orthocentrique.

      On peut le voir sur le cube : la hauteur issue de ~E~ est la droite $(EF)$ et celle issue de ~K~ est la droite $(KG)$, qui ne sont pas coplanaires.

6.
   a. On factorise des différences de carrés :

      $$\begin{align*} AC^2-AD^2 &= (\overrightarrow{AC}-\overrightarrow{AD})\cdot(\overrightarrow{AC}+\overrightarrow{AD}) \\ BD^2-BC^2 &= (\overrightarrow{BD}-\overrightarrow{BC})\cdot(\overrightarrow{BD}+\overrightarrow{BC}) \end{align*}$$

      Or $\overrightarrow{AC}-\overrightarrow{AD}=-\overrightarrow{CD}$ et $\overrightarrow{BD}-\overrightarrow{BC}=\overrightarrow{CD}$. La somme est donc :

      $$\begin{align*} &\overrightarrow{CD}\cdot(\overrightarrow{BD}+\overrightarrow{BC}-\overrightarrow{AC}-\overrightarrow{AD}) \\ &=\overrightarrow{CD}\cdot(\overrightarrow{BD}+\overrightarrow{DA}+\overrightarrow{BC}+\overrightarrow{CA}) \\ &=\overrightarrow{CD}\cdot(2\,\overrightarrow{BA}) \end{align*}$$

      **On obtient bien $-2\,\overrightarrow{AB}\cdot\overrightarrow{CD}$.**
   b. D'après la question 6) a), $(AB)$ et $(CD)$ sont orthogonales si et seulement si $AC^2+BD^2=AD^2+BC^2$. En échangeant les rôles de ~B~ et ~C~, $(AC)$ et $(BD)$ sont orthogonales si et seulement si $AB^2+CD^2=AD^2+BC^2$. D'après la question 1) b), ces deux conditions suffisent pour les trois couples. **Le tétraèdre est orthocentrique si et seulement si les trois sommes sont égales.**

      Dans l'exemple :

      $$\begin{align*} AB^2+CD^2 &= 25+5=30 \\ AC^2+BD^2 &= 13+17=30 \\ AD^2+BC^2 &= 12+18=30 \end{align*}$$

      Les trois sommes sont bien égales. Dans un tétraèdre régulier d'arête ~a~, chacune vaut ~2a^2~ : **un tétraèdre régulier est orthocentrique**.
