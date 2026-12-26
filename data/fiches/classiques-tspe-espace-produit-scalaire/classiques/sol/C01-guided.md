On décompose chaque vecteur directeur selon les normales des miroirs : chaque miroir change le signe d'un seul terme.

1.
   a. On a $\vec{t}=\vec{u}-(\vec{u}\cdot\vec{n})\,\vec{n}$ et $\vec{n}\cdot\vec{n}=\|\vec{n}\|^2=1$. Donc :

      $$\begin{align*} \vec{t}\cdot\vec{n} &= \vec{u}\cdot\vec{n}-(\vec{u}\cdot\vec{n})\times1 \\ &= 0 \end{align*}$$

      **Le vecteur $\vec{t}$ est orthogonal à $\vec{n}$.**
   b. De même :

      $$\begin{align*} \vec{r}\cdot\vec{n} &= \vec{u}\cdot\vec{n}-2(\vec{u}\cdot\vec{n})\times1 \\ &= -\vec{u}\cdot\vec{n} \end{align*}$$

      De plus, $\vec{u}=(\vec{u}\cdot\vec{n})\,\vec{n}+\vec{t}$ et $\vec{r}=-(\vec{u}\cdot\vec{n})\,\vec{n}+\vec{t}$, avec $\vec{t}$ orthogonal à $\vec{n}$. Dans les deux cas, le carré de la norme est :

      $$(\vec{u}\cdot\vec{n})^2+\|\vec{t}\|^2$$

      Donc **$\|\vec{r}\|=\|\vec{u}\|$ et $\vec{r}\cdot\vec{n}=-\vec{u}\cdot\vec{n}$** : le rayon réfléchi fait avec le miroir le même angle que le rayon d'arrivée.

2.
   a. Le vecteur $\vec{k}$ est normal au miroir et unitaire, et $\vec{u}\cdot\vec{k}=c$. Donc $\vec{r}=\vec{u}-2c\,\vec{k}$ : **le rayon réfléchi a pour vecteur directeur $\begin{pmatrix}a\\b\\-c\end{pmatrix}$**.
   b. De même, le miroir $(O\,;\vec{j},\vec{k})$, de normale $\vec{i}$, change le signe de la première coordonnée, et le miroir $(O\,;\vec{k},\vec{i})$, de normale $\vec{j}$, celui de la deuxième. Après les trois miroirs, les trois signes ont changé, **quel que soit l'ordre**. Le vecteur directeur est $-\vec{u}$ : **le rayon repart parallèlement à lui-même, en sens contraire**.
   c. Après ces deux miroirs, le vecteur directeur est $\begin{pmatrix}-a\\-b\\c\end{pmatrix}$. Il est égal à $-\vec{u}$ seulement si ~c=0~, c'est-à-dire si le rayon est parallèle au plan $(O\,;\vec{i},\vec{j})$. **Deux miroirs ne suffisent pas.**

3.
   a. $\overrightarrow{AP}\begin{pmatrix}-3\\-3\\-6\end{pmatrix}$, donc **$\overrightarrow{AP}=3\vec{u}$**. De même :

      $$\overrightarrow{PQ}\begin{pmatrix}-1\\-1\\2\end{pmatrix},\ \overrightarrow{QR}\begin{pmatrix}-1\\1\\2\end{pmatrix},\ \overrightarrow{RS}\begin{pmatrix}1\\1\\2\end{pmatrix}$$

   b. La troisième coordonnée de ~P~ est nulle : **~P~ est sur le miroir $(O\,;\vec{i},\vec{j})$**. De $\vec{u}$ à $\overrightarrow{PQ}$, seule la troisième coordonnée change de signe.

      La deuxième coordonnée de ~Q~ est nulle : **~Q~ est sur le miroir $(O\,;\vec{k},\vec{i})$**. De $\overrightarrow{PQ}$ à $\overrightarrow{QR}$, seule la deuxième coordonnée change de signe.

      La première coordonnée de ~R~ est nulle : **~R~ est sur le miroir $(O\,;\vec{j},\vec{k})$**. De $\overrightarrow{QR}$ à $\overrightarrow{RS}$, seule la première coordonnée change de signe.

      **La direction change chaque fois comme prévu**, et $\overrightarrow{RS}=-\vec{u}$.

4.
   a. Le point ~H~ est sur $(AP)$, donc il existe un réel $\lambda$ tel que $\overrightarrow{PH}=\lambda\vec{u}$. Le vecteur $\overrightarrow{HR}=\overrightarrow{PR}-\lambda\vec{u}$ est orthogonal à $\vec{u}$, donc :

      $$\lambda=\dfrac{\overrightarrow{PR}\cdot\vec{u}}{\|\vec{u}\|^2}$$

      Or $\overrightarrow{PR}\begin{pmatrix}-2\\0\\4\end{pmatrix}$, donc $\overrightarrow{PR}\cdot\vec{u}=2+0-8=-6$, et $\|\vec{u}\|^2=1+1+4=6$. Ainsi $\lambda=-1$ et $\overrightarrow{PH}=-\vec{u}$ : **$H(3\,;2\,;2)$**.

      Alors $\overrightarrow{HR}\begin{pmatrix}-3\\-1\\2\end{pmatrix}$ et $HR=\sqrt{9+1+4}=\sqrt{14}$. Les droites $(AP)$ et $(RS)$ sont parallèles et ~R~ est sur $(RS)$ : **leur distance est $\sqrt{14}$ cm, soit environ ~3.74~ cm**.

   b. On note ~G~ le projeté orthogonal de ~O~ sur $(AP)$. On a $\overrightarrow{PO}\begin{pmatrix}-2\\-1\\0\end{pmatrix}$, donc $\overrightarrow{PO}\cdot\vec{u}=2+1=3$. Ainsi $\overrightarrow{PG}=\dfrac{3}{6}\vec{u}=\dfrac{1}{2}\vec{u}$ et $G(1.5\,;0.5\,;-1)$. Donc :

      $$\begin{align*} OG &= \sqrt{2.25+0.25+1} \\ &= \sqrt{3.5} \\ &= \dfrac{\sqrt{14}}{2} \end{align*}$$

      **La distance du coin ~O~ à $(AP)$ est $\dfrac{\sqrt{14}}{2}$ cm : la moitié du décalage.**

      Ce n'est pas un hasard. À chaque miroir, la droite du rayon réfléchi est la symétrique de celle du rayon d'arrivée par rapport au plan du miroir. Les trois symétries, l'une après l'autre, envoient le point $(x\,;y\,;z)$ sur $(-x\,;-y\,;-z)$. La droite de sortie est donc la symétrique de la droite d'entrée par rapport à ~O~, et ~O~ est à mi-chemin entre les deux. À ~100~ m, un décalage de quelques centimètres ne se voit pas : la lumière revient vers les yeux du conducteur.

5.
   a. Les vecteurs $\vec{n}_1$, $\vec{n}_2$ et $\vec{n}_3$ sont unitaires et deux à deux orthogonaux : ils forment une base orthonormée de l'espace. Il existe donc des réels ~x~, ~y~ et ~z~ tels que $\vec{u}=x\,\vec{n}_1+y\,\vec{n}_2+z\,\vec{n}_3$. Alors $\vec{u}\cdot\vec{n}_1=x\times1+y\times0+z\times0=x$. De même, $\vec{u}\cdot\vec{n}_2=y$ et $\vec{u}\cdot\vec{n}_3=z$. **C'est l'égalité cherchée.**
   b. Après le premier miroir, on retire $2(\vec{u}\cdot\vec{n}_1)\,\vec{n}_1$. **Seul le premier terme change de signe :**

      $$-(\vec{u}\cdot\vec{n}_1)\,\vec{n}_1+(\vec{u}\cdot\vec{n}_2)\,\vec{n}_2+(\vec{u}\cdot\vec{n}_3)\,\vec{n}_3$$

      Les deux autres miroirs changent de même le signe du deuxième et du troisième terme, et d'eux seuls. **Après les trois miroirs, on obtient $-\vec{u}$.** Le catadioptre renvoie donc la lumière vers sa source, quelle que soit la position du coin.

6. L'éclair fait l'aller et le retour. La distance, en mètres, est :

   $$\dfrac{299\,792\,458\times2.56}{2}\approx383\,734\,000$$

   **La Lune est à environ $384\,000$ km de la Terre.**
