---
id: etf-weight-estimation
project: etf_estimator
title: ETF 구성 비중 추정 모형
date: 2026-12-28
updated: 2026-12-29
stage: 모형 구현
verification: 실제 비중과의 비교는 아직 못 함
public: yes
---
테마 ETF의 구성 비중을 가격 시계열로 추정한다. 후보 종목 수익률 행렬 R과 ETF 수익률 r에 대한 제약 최소제곱이다.

<math display="block"><munder><mi>min</mi><mi>w</mi></munder><msup><mrow><mo stretchy="false">&#8214;</mo><mi>r</mi><mo>&#8722;</mo><mi>R</mi><mi>w</mi><mo stretchy="false">&#8214;</mo></mrow><mn>2</mn></msup><mspace width="1em"/><mtext>s.t.</mtext><mspace width="0.6em"/><msup><mn>1</mn><mi>&#8868;</mi></msup><mi>w</mi><mo>=</mo><mn>1</mn><mo>,</mo><mspace width="0.4em"/><mi>w</mi><mo>&#8805;</mo><mn>0</mn></math>

결측 수익률은 채우지 않는다. 공시 비중 근처로 당기는 릿지 모형과, 비중이 천천히 변한다고 보는 롤링 모형도 있다.

합성 수익률에서는 알려진 비중이 다시 나온다. 과거 보유내역과 NAV가 없어서 실제 ETF의 비중을 얼마나 맞히는지는 모른다. 국내 종목은 조정 종가가 빠진 것도 많다. 다음 작업은 보유내역을 구해 비교하는 것이다.
