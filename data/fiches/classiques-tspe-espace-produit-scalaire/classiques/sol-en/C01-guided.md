We split each direction vector along the normals of the mirrors: each mirror changes the sign of a single term.

1.
   a. We have $\vec{t}=\vec{u}-(\vec{u}\cdot\vec{n})\,\vec{n}$ and $\vec{n}\cdot\vec{n}=\|\vec{n}\|^2=1$. So:

      $$\begin{align*} \vec{t}\cdot\vec{n} &= \vec{u}\cdot\vec{n}-(\vec{u}\cdot\vec{n})\times1 \\ &= 0 \end{align*}$$

      **The vector $\vec{t}$ is orthogonal to $\vec{n}$.**
   b. In the same way:

      $$\begin{align*} \vec{r}\cdot\vec{n} &= \vec{u}\cdot\vec{n}-2(\vec{u}\cdot\vec{n})\times1 \\ &= -\vec{u}\cdot\vec{n} \end{align*}$$

      Moreover, $\vec{u}=(\vec{u}\cdot\vec{n})\,\vec{n}+\vec{t}$ and $\vec{r}=-(\vec{u}\cdot\vec{n})\,\vec{n}+\vec{t}$, with $\vec{t}$ orthogonal to $\vec{n}$. In both cases, the square of the norm is:

      $$(\vec{u}\cdot\vec{n})^2+\|\vec{t}\|^2$$

      So **$\|\vec{r}\|=\|\vec{u}\|$ and $\vec{r}\cdot\vec{n}=-\vec{u}\cdot\vec{n}$**: the reflected ray makes the same angle with the mirror as the incoming ray.

2.
   a. The vector $\vec{k}$ is a unit normal vector to the mirror, and $\vec{u}\cdot\vec{k}=c$. So $\vec{r}=\vec{u}-2c\,\vec{k}$: **the reflected ray has direction vector $\begin{pmatrix}a\\b\\-c\end{pmatrix}$**.
   b. In the same way, the mirror $(O\,;\vec{j},\vec{k})$, with normal $\vec{i}$, changes the sign of the first coordinate, and the mirror $(O\,;\vec{k},\vec{i})$, with normal $\vec{j}$, that of the second. After the three mirrors, all three signs have changed, **whatever the order**. The direction vector is $-\vec{u}$: **the ray leaves parallel to itself, in the opposite direction**.
   c. After these two mirrors, the direction vector is $\begin{pmatrix}-a\\-b\\c\end{pmatrix}$. It is equal to $-\vec{u}$ only if ~c=0~, that is, if the ray is parallel to the plane $(O\,;\vec{i},\vec{j})$. **Two mirrors are not enough.**

3.
   a. $\overrightarrow{AP}\begin{pmatrix}-3\\-3\\-6\end{pmatrix}$, so **$\overrightarrow{AP}=3\vec{u}$**. In the same way:

      $$\overrightarrow{PQ}\begin{pmatrix}-1\\-1\\2\end{pmatrix},\ \overrightarrow{QR}\begin{pmatrix}-1\\1\\2\end{pmatrix},\ \overrightarrow{RS}\begin{pmatrix}1\\1\\2\end{pmatrix}$$

   b. The third coordinate of ~P~ is zero: **~P~ is on the mirror $(O\,;\vec{i},\vec{j})$**. From $\vec{u}$ to $\overrightarrow{PQ}$, only the third coordinate changes sign.

      The second coordinate of ~Q~ is zero: **~Q~ is on the mirror $(O\,;\vec{k},\vec{i})$**. From $\overrightarrow{PQ}$ to $\overrightarrow{QR}$, only the second coordinate changes sign.

      The first coordinate of ~R~ is zero: **~R~ is on the mirror $(O\,;\vec{j},\vec{k})$**. From $\overrightarrow{QR}$ to $\overrightarrow{RS}$, only the first coordinate changes sign.

      **The direction changes as expected each time**, and $\overrightarrow{RS}=-\vec{u}$.

4.
   a. The point ~H~ is on $(AP)$, so there is a real number $\lambda$ such that $\overrightarrow{PH}=\lambda\vec{u}$. The vector $\overrightarrow{HR}=\overrightarrow{PR}-\lambda\vec{u}$ is orthogonal to $\vec{u}$, so:

      $$\lambda=\dfrac{\overrightarrow{PR}\cdot\vec{u}}{\|\vec{u}\|^2}$$

      Now $\overrightarrow{PR}\begin{pmatrix}-2\\0\\4\end{pmatrix}$, so $\overrightarrow{PR}\cdot\vec{u}=2+0-8=-6$, and $\|\vec{u}\|^2=1+1+4=6$. Hence $\lambda=-1$ and $\overrightarrow{PH}=-\vec{u}$: **$H(3\,;2\,;2)$**.

      Then $\overrightarrow{HR}\begin{pmatrix}-3\\-1\\2\end{pmatrix}$ and $HR=\sqrt{9+1+4}=\sqrt{14}$. The lines $(AP)$ and $(RS)$ are parallel and ~R~ is on $(RS)$: **the distance between them is $\sqrt{14}$ cm, about ~3.74~ cm**.

   b. Let ~G~ be the orthogonal projection of ~O~ onto $(AP)$. We have $\overrightarrow{PO}\begin{pmatrix}-2\\-1\\0\end{pmatrix}$, so $\overrightarrow{PO}\cdot\vec{u}=2+1=3$. Hence $\overrightarrow{PG}=\dfrac{3}{6}\vec{u}=\dfrac{1}{2}\vec{u}$ and $G(1.5\,;0.5\,;-1)$. So:

      $$\begin{align*} OG &= \sqrt{2.25+0.25+1} \\ &= \sqrt{3.5} \\ &= \dfrac{\sqrt{14}}{2} \end{align*}$$

      **The distance from the corner ~O~ to $(AP)$ is $\dfrac{\sqrt{14}}{2}$ cm: half of the shift.**

      This is no accident. At each mirror, the line of the reflected ray is the image of the line of the incoming ray under reflection in the plane of the mirror. The three reflections, one after the other, send the point $(x\,;y\,;z)$ to $(-x\,;-y\,;-z)$. So the outgoing line is the image of the incoming line under point symmetry about ~O~, and ~O~ is halfway between the two. At ~100~ m, a shift of a few centimetres cannot be seen: the light comes back towards the driver's eyes.

5.
   a. The vectors $\vec{n}_1$, $\vec{n}_2$ and $\vec{n}_3$ are unit vectors, each orthogonal to the other two: they form an orthonormal basis of space. So there are real numbers ~x~, ~y~ and ~z~ such that $\vec{u}=x\,\vec{n}_1+y\,\vec{n}_2+z\,\vec{n}_3$. Then $\vec{u}\cdot\vec{n}_1=x\times1+y\times0+z\times0=x$. In the same way, $\vec{u}\cdot\vec{n}_2=y$ and $\vec{u}\cdot\vec{n}_3=z$. **This is the required equality.**
   b. At the first mirror, we subtract $2(\vec{u}\cdot\vec{n}_1)\,\vec{n}_1$. **Only the first term changes sign:**

      $$-(\vec{u}\cdot\vec{n}_1)\,\vec{n}_1+(\vec{u}\cdot\vec{n}_2)\,\vec{n}_2+(\vec{u}\cdot\vec{n}_3)\,\vec{n}_3$$

      In the same way, the other two mirrors change the sign of the second and third terms, and of those only. **After the three mirrors, we obtain $-\vec{u}$.** So the retroreflector sends light back towards its source, whatever the position of the corner.

6. The flash travels there and back. The distance, in metres, is:

   $$\dfrac{299\,792\,458\times2.56}{2}\approx383\,734\,000$$

   **The Moon is about $384\,000$ km from the Earth.**
