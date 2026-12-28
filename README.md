# research-notes

금융 데이터 수집, 뉴스·공시 이벤트 분석, ETF 편입비중 추정을 만들면서 남기는 기록.

- [financial_data](projects/financial_data/README.md): 주식·ETF·거시 지표를 로컬 SQLite에 누적하는 수집·조회 시스템. AI 호출 없이 동작한다.
- [market_data](projects/market_data/README.md): 18개 고정 시장 지표를 SQLite에 적재하고 우주·드론 산업 브리핑 입력 파일을 만든다.
- [news_intelligence](projects/news_intelligence/README.md): 뉴스·SEC 공시를 모아 종목과 사건으로 묶고 요약을 보내는 독립 실행 시스템. 투자 권유 도구가 아니다.
- [RoundTable](projects/roundtable/README.md): Telegram과 웹 상황판에서 포트폴리오·뉴스·작업 상태를 보여 주고, 산업·기술 관계를 탐색하는 운영 계층.
- [ETFWeightEstimator](projects/etf_estimator/README.md): 가격 시계열만으로 테마 ETF 구성 비중을 추정하는 연구 도구. 원천 DB는 읽기 전용.

사이트는 `docs/`입니다. 예제는 `cd examples && python -m unittest`(Python 3.11+, 외부 패키지 없음).
