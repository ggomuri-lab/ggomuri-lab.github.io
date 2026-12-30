---
id: news-event-study
project: news_intelligence
title: 공시·뉴스 이벤트 이후의 주가 반응
date: 2026-12-28
updated: 2026-12-29
stage: 검증 실험
verification: 여러 사건 유형이 표본 부족
public: yes
---
계약 발표, 제재, 리콜 뒤에 주가가 반응하는지 확인했다. 공개 시점이 확인되는 자료만 쓰고, 사건일과 다음 날의 비정상 수익률을 더했다.

<math display="block"><mi>CAR</mi><mo stretchy="false">[</mo><mn>0</mn><mo>,</mo><mo>+</mo><mn>1</mn><mo stretchy="false">]</mo><mo>=</mo><msub><mi>AR</mi><mn>0</mn></msub><mo>+</mo><msub><mi>AR</mi><mn>1</mn></msub></math>

같은 회사의 사건은 독립 표본이 아니어서 회사 단위 부트스트랩을 쓰고 BH 5%로 보정했다.

여러 유형은 표본이 부족해 판정하지 못했다. 그래서 화면의 점수와 기준값은 검증되지 않은 값이다.
