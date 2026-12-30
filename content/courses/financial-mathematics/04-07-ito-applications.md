---
chapter: Chapter 4. Itô Integral
title: 4.2 Applications of the Itô Formula
---
:::ex 4.2.4 Integration by parts
Let \(f\in C^1[0,T]\) with \(f(0)=f(T)=0\). Show that \(\int_0^Tf(t)\,dW(t)=-\int_0^Tf'(t)\,W(t)\,dt\).
:::

:::proof
By the product rule, and since \(dW\,df=0\),

$$
d\big(f(t)W(t)\big)=f(t)\,dW(t)+f'(t)\,W(t)\,dt .
$$

Integrating, \(0=f(T)W(T)=\int_0^Tf\,dW+\int_0^Tf'W\,dt\). ∎
:::

:::fix 교정
노트의 문제 문장은 우변이 \(-\int f'\,dW\)이고 \(f\)는 연속이라고만 했다. 우변은 \(-\int f'(t)W(t)\,dt\)이고 \(f\)는 \(C^1\)이어야 한다(풀이의 결론은 맞다).
:::

:::ex 4.2.5 Solving the stock price SDE
Show that

$$
S(t)=S(0)\exp\Big\{\int_0^t\sigma(s)\,dW(s)+\int_0^t\big(\alpha(s)-\tfrac12\sigma^2(s)\big)ds\Big\}
$$

solves \(dS(t)=\alpha(t)S(t)\,dt+\sigma(t)S(t)\,dW(t)\).
:::

:::proof
Let \(f(x)=S(0)e^x\) and \(X(t)=\int_0^t\sigma\,dW+\int_0^t(\alpha-\frac12\sigma^2)\,ds\), so \(dX=\sigma\,dW+(\alpha-\frac12\sigma^2)\,dt\). Then \(S(t)=f(X(t))\) and \(f=f'=f''\). By the Itô–Doeblin formula,

$$
dS=f'(X)\big(\alpha-\tfrac12\sigma^2\big)dt+f'(X)\,\sigma\,dW+\tfrac12f''(X)\,\sigma^2\,dt=S\,(\alpha\,dt+\sigma\,dW).\quad∎
$$
:::

The Black–Scholes formula uses the simple form \(dS(t)=\alpha S(t)\,dt+\sigma S(t)\,dW(t)\) with constants \(\alpha,\sigma\).

:::ex 4.2.6 Powers of the stock price
Compute \(d(S^p)\) for \(p\ge1\).
:::

:::proof
With \(f(x)=x^p\) and \((dS)^2=\sigma^2S^2\,dt\),

$$
d(S^p)=pS^{p-1}\,dS+\tfrac12p(p-1)S^{p-2}(dS)^2=S^p\Big(p\alpha\,dt+p\sigma\,dW+\tfrac12p(p-1)\sigma^2\,dt\Big).\quad∎
$$
:::

:::ex 4.2.7 Moments of Brownian motion
Compute \(\mathbb E[W^4(T)]\) and \(\mathbb E[W^6(T)]\).
:::

:::proof
$$
d(W^4)=4W^3\,dW+6W^2\,dt .
$$

The Itô integral has mean zero, so by Fubini

$$
\mathbb E[W^4(T)]=6\int_0^T\mathbb E[W^2(t)]\,dt=6\int_0^Tt\,dt=3T^2 .
$$

In the same way \(d(W^6)=6W^5\,dW+15W^4\,dt\), so

$$
\mathbb E[W^6(T)]=15\int_0^T3t^2\,dt=15T^3.\quad∎
$$
:::

:::fix 교정
노트의 마지막 계산은 좌변이 \(W(T)\)로 적혀 있는데 \(\mathbb E[W^6(T)]\)이다.
:::

:::ex 4.2.8 The integral of t against W
:::

:::proof
Let \(B(t)=tW(t)\). By the Itô–Doeblin formula \(dB(t)=W(t)\,dt+t\,dW(t)\), so

$$
\int_0^Tt\,dW(t)=TW(T)-\int_0^TW(t)\,dt .\quad∎
$$
:::

:::fix 교정
노트의 마지막 줄은 좌변이 \(T\,dW(T)\)인데 \(\int_0^Tt\,dW(t)\)이다.
:::

:::ex The logarithm of the price
Let \(dS_t=\mu_tS_t\,dt+\sigma_tS_t\,dW_t\), \(S_0>0\). Compute \(d\ln S_t\).
:::

:::proof
Let \(f(t,s)=\ln(s/S_0)\): \(f_t=0\), \(f_s=1/s\), \(f_{ss}=-1/s^2\). Then

$$
d\ln S_t=\frac{1}{S_t}\big(\mu_tS_t\,dt+\sigma_tS_t\,dW_t\big)-\frac{1}{2S_t^2}\sigma_t^2S_t^2\,dt=\big(\mu_t-\tfrac12\sigma_t^2\big)dt+\sigma_t\,dW_t .\quad∎
$$
:::

:::fix 교정
노트의 첫 줄 \(d(\ln S_t)=dS_t/S_t\)는 Itô 보정항이 빠진 식이라 성립하지 않는다. 올바른 식은 아래 계산의 결과이다.
:::
