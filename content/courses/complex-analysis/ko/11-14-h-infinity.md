:::def Notation

$$
H^\infty=\{\text{bounded holomorphic functions on }\mathbb D\}\ (\subseteq h^\infty(\mathbb D)),\qquad\|f\|_\infty=\sup_{z\in\mathbb D}|f(z)|.
$$

이 norm의 convergence는 uniform convergence므로 \(H^\infty\)는 **Banach space**다.
:::

:::thm Theorem 11.32
모든 \(f\in H^\infty(\mathbb D)\)에 대해:

(a) \(f^*\in L^\infty(\mathbb T)\)이고 \(\|f\|_\infty=\|f^*\|_\infty\).

(b) 어떤 arc \(I\subset\mathbb T\)에서 \(f^*=0\)이면 \(\mathbb D\)에서 \(f\equiv0\)이다.
:::

:::proof (a)
\(h^\infty(\mathbb D)=P[L^\infty(\mathbb T)]\) (isometric)를 떠올리자. 그러면 \(P[g]=f\), \(\|g\|_\infty=\|f\|_\infty\)인 \(g\in L^\infty(\mathbb T)\)가 유일하게 있다. Theorem 11.23에 의해 \(f^*=P[g]^*=g\) a.e.이다. 따라서 \(\|f\|_\infty=\|f^*\|_\infty\)이다.
:::

:::proof (b) 회전시켜 전체 circle을 덮기
\(\theta\)를 \(I\)의 length(각)라 하고 \(\dfrac{2\pi}{n}<\theta\)가 되도록 \(n\)을 크게 잡는다. \(\omega=e^{2\pi i/n}\)이라 두고

$$
F(z)=\prod_{k=1}^{n}f(\omega^kz).
$$

arc \(I\)를 \(2\pi/n\)씩 돌리면 circle 전체를 덮는다. 따라서 \(F\in H^\infty\)이고 \(\mathbb T\)에서 \(F^*=0\) a.e.이므로, (a)에 의해 \(F\equiv0\)이다.

따라서 어떤 factor \(f(\omega^{k_0}z)\equiv0\)이고 \(f\equiv0\)이다. (\(f_1f_2\equiv0\)일 때 \(f_1(z_0)\ne0\)인 \(z_0\)가 있으면 그 neighborhood에서 \(f_1\ne0\)이므로 \(f_2=0\)이고, identity theorem으로 \(f_2\equiv0\).) ∎
:::
