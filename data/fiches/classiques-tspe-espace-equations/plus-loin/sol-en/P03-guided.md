Subtracting the equations of two spheres makes the squares disappear: the equation of a plane is left. In this way, a problem about spheres is replaced with a problem about planes and lines.

1.
   a. In $\dfrac{1}{15}$ s, the signal travels:

      $$300\,000\times\dfrac{1}{15}=20\,000$$

      **The distance $S_1M$ is $20\,000$ km, that is, $20$ in the chosen unit.**

   b. We use the equation of a sphere, with $20^2=400$ and $25^2=625$:

      $$\begin{align*} (x-1)^2+(y-2)^2+(z-20)^2 &= 400 \\ (x-17)^2+(y-2)^2+(z-12)^2 &= 400 \\ (x-1)^2+(y-17)^2+(z-20)^2 &= 625 \end{align*}$$

2.
   a. **First equation minus second.** The terms in $y$ cancel out. We expand the others:

      $$\begin{align*} (x-1)^2-(x-17)^2 &= 32x-288 \\ (z-20)^2-(z-12)^2 &= -16z+256 \end{align*}$$

      The difference of the right-hand sides is zero, so $32x-16z-32=0$. We divide by $16$: **$2x-z-2=0$**.

      **Third equation minus first.** Only the terms in $y$ are left:

      $$\begin{align*} (y-17)^2-(y-2)^2 &= 625-400 \\ -30y+285 &= 225 \\ y &= 2 \end{align*}$$

      The coordinates of $M$ satisfy both equations: **$M$ is in these two planes**.

   b. The vectors $\begin{pmatrix}2\\0\\-1\end{pmatrix}$ and $\begin{pmatrix}0\\1\\0\end{pmatrix}$ are normal to these planes. They are not collinear: **the planes intersect in a line**.

      Let $x=1+t$, where $t$ is a real number. The first equation gives $z=2x-2=2t$. So parametric equations of the line are, **where $t$ is a real number**:

      $$\begin{align*} x &= 1+t \\ y &= 2 \\ z &= 2t \end{align*}$$

3.
   a. We substitute into the equation of the first sphere:

      $$\begin{align*} t^2+0^2+(2t-20)^2 &= 400 \\ 5t^2-80t+400 &= 400 \\ 5t(t-16) &= 0 \end{align*}$$

      So $t=0$ or $t=16$, which gives the points $(1\,;2\,;0)$ and $(17\,;2\,;32)$. A point which satisfies the first equation and those of the two planes also satisfies the other two sphere equations: **these are the two points common to the three spheres**.

      The second point is at an altitude of about $32\,000$ km, far above the ground. **The receiver is at $M(1\,;2\,;0)$.**

   b. The midpoint of $[S_1S_2]$ is $H(9\,;2\,;16)$. It is in the plane, because $2\times9-16-2=0$. Moreover $\overrightarrow{S_1H}\begin{pmatrix}8\\0\\-4\end{pmatrix}$ is $4$ times the normal vector with coordinates $2$, $0$ and $-1$. So the line $(S_1H)$ is orthogonal to the plane: **$H$ is the orthogonal projection of $S_1$ onto this plane**.

      Let $M$ be a point of the plane. The triangle $S_1HM$ is right-angled at $H$, or $M=H$. By Pythagoras' theorem:

      $$\begin{align*} S_1M^2 &= S_1H^2+HM^2 \\ &= 64+16+HM^2 \\ &= 80+HM^2 \end{align*}$$

      So $M$ is on the first sphere if and only if $HM^2=400-80=320$. It is then on the second one as well, because it satisfies the equation of the plane, which is the difference of the two equations.

      **With two satellites, the possible positions form a whole circle**: the circle in the plane $2x-z-2=0$, with centre $H$ and radius $\sqrt{320}=8\sqrt{5}$. A third satellite is needed.

4.
   a. In one millionth of a second, light travels $300\,000\times10^{-6}=0.3$ km. **The distance is wrong by $300$ m.**

   b. The real distances are $23-b$, $23-b$, $28-b$ and $28-b$:

      $$\begin{align*} (x-1)^2+(y-2)^2+(z-20)^2 &= (23-b)^2 \\ (x-17)^2+(y-2)^2+(z-12)^2 &= (23-b)^2 \\ (x-1)^2+(y-17)^2+(z-20)^2 &= (28-b)^2 \\ (x+14)^2+(y-2)^2+(z-20)^2 &= (28-b)^2 \end{align*}$$

5.
   a. The first two equations have the same right-hand side. Their difference is the same as in question 2) a): **$2x-z-2=0$**.

      For the other subtractions, we calculate:

      $$\begin{align*} & (28-b)^2-(23-b)^2 \\ &= 784-56b-529+46b \\ &= 255-10b \end{align*}$$

      **Third equation minus first**: $-30y+285=255-10b$, so $30y=30+10b$, and **$3y=3+b$**.

      **Fourth equation minus first**: $(x+14)^2-(x-1)^2=30x+195$. So $30x+195=255-10b$, then $30x=60-10b$, and **$3x=6-b$**.

   b. With $b=3s$, we obtain $3y=3+3s$ and $3x=6-3s$. Then $z=2x-2$:

      $$\begin{align*} x &= 2-s \\ y &= 1+s \\ z &= 2-2s \end{align*}$$

      **When $s$ takes all real values, we obtain a line**: the one which passes through the point $(2\,;1\,;2)$ with direction vector $\begin{pmatrix}-1\\1\\-2\end{pmatrix}$.

6.
   a. We substitute into the first equation. The left-hand side becomes:

      $$\begin{align*} & (1-s)^2+(s-1)^2+(-18-2s)^2 \\ &= 2(s-1)^2+4(s+9)^2 \\ &= 6s^2+68s+326 \end{align*}$$

      The right-hand side is $(23-3s)^2=9s^2-138s+529$. By subtracting the left-hand side from the right-hand side, we obtain **$3s^2-206s+203=0$**.

      The number $1$ is a solution, because $3-206+203=0$. The product of the two solutions is $\dfrac{203}{3}$. **The solutions are $1$ and $\dfrac{203}{3}$.**

   b. For $s=\dfrac{203}{3}$, we would have $b=203$. The real distance $23-b$ would be negative: **this solution is impossible**.

      For $s=1$, we have $b=3$ and the real distances are $20$, $20$, $25$ and $25$. **The receiver is at $M(1\,;2\,;0)$.** We check with the fourth satellite: $15^2+0^2+20^2=625=25^2$.

      The error $b=3$ represents $3\,000$ km, which light travels in $\dfrac{3\,000}{300\,000}=0.01$ s. The displayed distances are too large, so the measured times are too: **the receiver's clock is $0.01$ s fast**. The receiver now knows its position and the exact time.
