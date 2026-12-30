:::thm Theorem 10.43
\(\gamma\)가 \(\Omega\) 안의 closed path이고 \(\Omega^c\)에서 \(\operatorname{Ind}_\gamma=0\), \(\Omega\setminus\gamma^*\)에서 \(\operatorname{Ind}_\gamma=0\) 또는 \(1\)이라 하자 (simple closed: 한 바퀴만 돌거나 안 돈다). \(\Omega_1=\{\alpha\in\Omega:\operatorname{Ind}_\gamma(\alpha)=1\}\) (\(\gamma\)의 안쪽)이라 하자. \(\Omega\)에서 meromorphic인 \(f\)에 대해

\(N_f\) = \(\Omega_1\) 안의 \(f\)의 zero의 개수, \(P_f\) = \(\Omega_1\) 안의 \(f\)의 pole의 개수 (multiplicity를 센다).

**(a) Argument principle.** \(f\)가 \(\gamma^*\) 위에 zero와 pole을 갖지 않으면

$$
\frac{1}{2\pi i}\int_\gamma\frac{f'(z)}{f(z)}\,dz=N_f-P_f=\operatorname{Ind}_{f\circ\gamma}(0).
$$

**(b) Rouché's theorem.** \(f,g\in H(\Omega)\)이고 \(\gamma^*\) 위에서 \(|f-g|<|f|\)이면 \(N_f=N_g\)이다 (즉 \(\operatorname{Ind}_{f\circ\gamma}(0)=\operatorname{Ind}_{g\circ\gamma}(0)\)).
:::

:::fix 교정
노트의 (b)는 \(g\in H(\Omega)\)만 적었다. \(f\)가 meromorphic이면 (a)가 주는 값은 \(N_f-P_f\)이므로, \(N_f=N_g\)라고 쓰려면 \(f\)도 holomorphic이어야 한다.
:::

:::proof (a) 유수 계산
\(a\)를 multiplicity \(m\)인 \(f\)의 zero라 하자. 그러면 \(a\) 근처에서 holomorphic이고 zero free인 \(g\)로 \(f(z)=(z-a)^m g(z)\)이므로

$$
\frac{f'(z)}{f(z)}=\frac{g'(z)}{g(z)}+\frac{m}{z-a}\quad\text{near }a,
$$

여기서 \(g'/g\)는 \(a\) 근처에서 holomorphic이다. 따라서 \(\operatorname{Res}(f'/f;a)=m\)이다.

마찬가지로 \(f\)가 \(b\)에서 order \(k\)인 pole을 가지면, \(b\) 근처에서 holomorphic이고 zero free인 \(g\)로 \(f(z)=\dfrac{g(z)}{(z-b)^k}\)이므로

$$
\frac{f'(z)}{f(z)}=\frac{g'(z)}{g(z)}+\frac{-k}{z-b},
$$

이고 \(\operatorname{Res}(f'/f;b)=-k\)이다. residue theorem에 의해 (\(\operatorname{Ind}_\gamma\)는 \(\gamma\) 안에서 \(1\), 밖에서 \(0\))

$$
\frac{1}{2\pi i}\int_\gamma\frac{f'}{f}\,dz=\sum_{a:\ \text{zero}}\operatorname{Res}\Big(\frac{f'}{f};a\Big)\operatorname{Ind}_\gamma(a)+\sum_{b:\ \text{pole}}\operatorname{Res}\Big(\frac{f'}{f};b\Big)\operatorname{Ind}_\gamma(b)=N_f-P_f .
$$
:::

:::proof (a) winding number와의 관계

$$
\operatorname{Ind}_{f\circ\gamma}(0)=\frac{1}{2\pi i}\int_{f\circ\gamma}\frac{dz}{z}=\frac{1}{2\pi i}\int_0^{1}\frac{f'(\gamma(t))\,\gamma'(t)}{f(\gamma(t))}\,dt=\frac{1}{2\pi i}\int_\gamma\frac{f'(z)}{f(z)}\,dz .
$$

첫 equality는 index의 정의, 둘째는 chain rule이다. ∎
:::

:::proof (b)
(a)에 의해 \(\operatorname{Ind}_{f\circ\gamma}(0)=N_f\), \(\operatorname{Ind}_{g\circ\gamma}(0)=N_g\)이다 (inequality에서 \(f\)와 \(g\) 모두 \(\gamma^*\) 위에서 사라지지 않음을 안다). 가정에 의해 모든 \(t\in[0,1]\)에서

$$
|g(\gamma(t))-f(\gamma(t))|<|0-f(\gamma(t))| ,
$$

이므로 Lemma 10.39에 의해 \(\operatorname{Ind}_{g\circ\gamma}(0)=\operatorname{Ind}_{f\circ\gamma}(0)\), 즉 \(N_g=N_f\)이다. ∎
:::

:::ex Problem 10.44 (meaning)

$$
\lim_{A\to\infty}\int_{-A}^{A}\frac{\sin x}{x}\,e^{itx}\,dx=\begin{cases}\pi, & |t|<1,\\ 0, & |t|>1.\end{cases}
$$

\(f(x)=\dfrac{\sin x}{x}\)라 하자. 위 식은 \(f\)의 Fourier transformation \(\hat f\)가 (정규화 constant을 빼면) \(\mathbf 1_{[-1,1]}\)이라는 뜻이고, \(\hat f\in L^1\)의 Fourier transformation이 다시 \(f\)가 된다.
:::

:::note Remark: principal value

$$
\lim_{A\to\infty}\int_{-A}^{A}(\cdots)=\text{(p.v.)}\int_{-\infty}^{\infty}(\cdots)
$$

integrand가 \(L^1\)이 아닌 경우에 이렇게 **principal value**로 읽는다. 각 \(\int_{-A}^{A}\)는 Lebesgue integral이고, 전체는 그 limit다(통상의 이상적분과 다르다).
:::
