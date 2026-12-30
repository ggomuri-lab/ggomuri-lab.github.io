:::ex 예 (1): \(\bar z\)가 남는가
\(f(x,y)=2xy=2\cdot\dfrac{z+\bar z}{2}\cdot\dfrac{z-\bar z}{2i}\): \(\bar z\)가 살 수 있다 \(\Rightarrow\) holomorphic이 아니다.

\(f(x,y)=x^2-y^2+2ixy=z^2\) \(\Rightarrow\) holomorphic.
:::

:::ex 예 (2): \(C^1\)이 빠지면

$$
f(z)=\begin{cases}e^{-1/z^4}, & z\ne0,\\ 0, & z=0\end{cases}
$$

는 \(0\)에서 continuous가 아니다. 그러나 \(\mathbb C\setminus\{0\}\)에서 \(\bar\partial f=0\)이고, 정의에 의해 \(\bar\partial f(0)=0\)이다 (\(x\)축, \(y\)축 방향의 partial derivative가 모두 \(0\)). 따라서 \(\mathbb C\) 전체에서 \(\bar\partial f=0\)이지만 \(f\)는 **entire가 아니다**. \(C^1\)은 매우 중요한 조건이다.
:::

:::note Remark
\(f\in H(\Omega)\Rightarrow\Omega\)에서 \(\bar\partial f=0\) (\(x,y\) 방향의 limit가 같다). 역은 일반적으로 성립하지 않는다 (\(\because\) "\(C^1\)"이 없음).
:::

:::def Definition 11.3 (Laplacian, harmonic function)

$$
\Delta=\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}.
$$

\(\Omega\)에서 \(\Delta f\equiv0\)이면 \(f\in C^2(\Omega)\)를 \(\Omega\)에서 **harmonic**이라 한다. 동치로, \(u,v\in C^2(\Omega)\)인 \(f=u+iv\)에 대해 \(\Delta u\equiv0\equiv\Delta v\)이다.
:::

:::note Note
\(f\in C^2(\Omega)\)이면 \(f_{xy}=f_{yx}\)이므로 \(\Delta=4\,\partial\bar\partial\)이다.
:::

:::thm Theorem 11.4
holomorphic function은 harmonic이다.
:::

:::proof
\(f\)가 \(\Omega\)에서 holomorphic \(\iff\) \(\Omega\)에서 \(\bar\partial f=0\) \(\Rightarrow\) \(\Omega\)에서 \(\Delta f=4\,\partial\bar\partial f=0\) (\(f\in H(\Omega)\)이면 \(f\in C^2\)). 따라서 \(f\)는 harmonic이다. ∎
:::

:::fix 교정
노트는 이 theorem을 11.7로 적었는데, 11.7은 뒤의 Poisson integral theorem 번호다. Rudin의 번호로 11.4이다. 또 노트의 \(\Delta f=\partial\bar\partial f\)는 constant 4가 빠진 표기다.
:::
