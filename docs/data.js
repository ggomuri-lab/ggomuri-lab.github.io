window.DATA = {
 "generated_at": "2026-12-28T21:20:32+09:00",
 "projects": [
  {
   "project_id": "financial_data",
   "project_name": "금융 데이터 수집·저장 시스템",
   "name_en": "Financial data terminal",
   "category": "금융 데이터 엔지니어링",
   "status": "운영 중",
   "current_phase": "일일 증분 수집 운영, 시점 조회 범위 확장",
   "visibility": "B",
   "description": "주식·ETF·거시 지표를 로컬 SQLite에 누적하는 수집·조회 시스템. AI 호출 없이 동작한다.",
   "summary_en": "Local-first SQLite accumulation of equity, ETF and macro data. No AI calls.",
   "problem": "여러 공급처의 시계열을 한 곳에서 재현 가능하게 쌓고, 과거 시점에 알 수 있었던 값만 조회하는 것.",
   "technologies": [
    "Python",
    "SQLite",
    "Streamlit",
    "Plotly",
    "pandas",
    "yfinance",
    "pykrx"
   ],
   "methods": [
    "증분 수집과 체크포인트 재개",
    "원가격과 조정가격 분리 저장",
    "SEC 접수 시각 기반 Point-in-Time 조회",
    "휴장일과 수집 실패 구분"
   ],
   "validation": [
    "DB 생성·스키마와 AAPL 조회 확인(reports/BUILD_REPORT.md)",
    "SEC 매출은 확보 범위에서 과거 시점 조회 가능(docs/POINT_IN_TIME.md)"
   ],
   "limits": [
    "현재 상장 종목만 있어 생존 편향이 있다",
    "거시 지표의 발표일·빈티지가 비어 있어 과거 시점 조회 불가",
    "Yahoo 비공식 API는 보장이 없다",
    "가격 수정 이력을 저장하지 않는다"
   ],
   "next": [
    "거시 지표 발표일·빈티지 확보",
    "캐나다 우선주·워런트 가격 표기 대응"
   ],
   "milestones": [
    {
     "date": "2026-12-09",
     "title": "초기 빌드와 실데이터 확인"
    },
    {
     "date": "2026-12-25",
     "title": "Point-in-Time 조회 범위 문서화"
    }
   ],
   "evidence": [
    "financial_data/docs/limitations.md",
    "financial_data/docs/POINT_IN_TIME.md"
   ],
   "research": [
    "금융 데이터 엔지니어링"
   ],
   "last_updated": "2026-12-28",
   "repository_url": "https://github.com/qusrud0113/research-notes/tree/main/projects/financial_data",
   "metrics": {
    "python_lines": 20728,
    "test_files": 29,
    "files": 119
   },
   "completed_tasks": 21,
   "pending_tasks": 30,
   "test_results": [
    {
     "check": "compile",
     "status": "PASS",
     "at": "2026-12-28T11:11:08+09:00"
    },
    {
     "check": "unit",
     "status": "FAIL",
     "at": "2026-12-28T11:11:08+09:00"
    }
   ],
   "known_issues": [
    "현재 상장 종목만 있어 생존 편향이 있다",
    "거시 지표의 발표일·빈티지가 비어 있어 과거 시점 조회 불가",
    "Yahoo 비공식 API는 보장이 없다",
    "가격 수정 이력을 저장하지 않는다"
   ],
   "pending_next": [
    "거시 지표 발표일·빈티지 확보",
    "캐나다 우선주·워런트 가격 표기 대응"
   ],
   "related_projects": [
    "etf_estimator",
    "roundtable"
   ]
  },
  {
   "project_id": "market_data",
   "project_name": "시장 지표 파이프라인(우주·드론 브리핑)",
   "name_en": "Market indicator pipeline",
   "category": "뉴스 및 산업 분석",
   "status": "운영 중",
   "current_phase": "매일 06:00·06:10·06:20 예약 실행",
   "visibility": "B",
   "description": "18개 고정 시장 지표를 SQLite에 적재하고 우주·드론 산업 브리핑 입력 파일을 만든다.",
   "summary_en": "18 fixed market indicators feeding a space and drone industry briefing.",
   "problem": "브리핑에 쓰는 시장 수치를 매일 같은 방식으로 확보하는 것.",
   "technologies": [
    "Python",
    "SQLite",
    "uv",
    "Google Drive API"
   ],
   "methods": [
    "고정 지표 목록 적재",
    "일자별 산출물 보관",
    "예약 3회 재시도"
   ],
   "validation": [
    "자동 테스트 파일 1개"
   ],
   "limits": [
    "지표 18개로 범위가 고정되어 있다",
    "Windows 작업 스케줄러에 의존한다"
   ],
   "next": [
    "하루 3회 실행의 중복 점검(원장 P19 잔여)"
   ],
   "milestones": [
    {
     "date": "2026-12-08",
     "title": "파이프라인과 예약 구성"
    }
   ],
   "evidence": [
    "market_data/README.md"
   ],
   "research": [
    "뉴스 및 산업 분석"
   ],
   "last_updated": "2026-12-24",
   "repository_url": "https://github.com/qusrud0113/research-notes/tree/main/projects/market_data",
   "metrics": {
    "python_lines": 2557,
    "test_files": 1,
    "files": 38
   },
   "completed_tasks": 1,
   "pending_tasks": 1,
   "test_results": [
    {
     "check": "compile",
     "status": "PASS",
     "at": "2026-12-28T11:11:08+09:00"
    },
    {
     "check": "unit",
     "status": "PASS",
     "at": "2026-12-28T11:11:08+09:00"
    }
   ],
   "known_issues": [
    "지표 18개로 범위가 고정되어 있다",
    "Windows 작업 스케줄러에 의존한다"
   ],
   "pending_next": [
    "하루 3회 실행의 중복 점검(원장 P19 잔여)"
   ],
   "related_projects": [
    "etf_estimator",
    "news_intelligence"
   ]
  },
  {
   "project_id": "news_intelligence",
   "project_name": "뉴스·공시 수집과 기업 이벤트 분석",
   "name_en": "News and filing intelligence",
   "category": "뉴스 및 산업 분석",
   "status": "운영 중",
   "current_phase": "14일 운영 관찰(2026-12-25~2027-01-07)",
   "visibility": "B",
   "description": "뉴스·SEC 공시를 모아 종목과 사건으로 묶고 요약을 보내는 독립 실행 시스템. 투자 권유 도구가 아니다.",
   "summary_en": "Collects news and SEC filings, groups them into company events. Predictive power is not verified.",
   "problem": "중복 기사 속에서 기업에 실제로 일어난 일을 놓치지 않고 구분하는 것.",
   "technologies": [
    "Python",
    "SQLite",
    "lxml",
    "CTranslate2(로컬 번역)"
   ],
   "methods": [
    "규칙 기반 사건 분류",
    "중복 사건 통합",
    "확정·계획·조건부 구분",
    "로컬 번역과 원문 보존",
    "이벤트 스터디(CAR)"
   ],
   "validation": [
    "자동 테스트 다수(아래 코드 지표)",
    "이벤트 스터디 V2는 여러 사건 유형이 표본 부족으로 판정 불가"
   ],
   "limits": [
    "수익 예측력은 검증되지 않았다",
    "사건 통합이 완전하지 않다",
    "중요도 가중치와 발굴 기준값은 검증되지 않았다"
   ],
   "next": [
    "서로 다른 사건이 통합되는 문제(NEWS-02)",
    "관찰 기간 종료 후 규칙 비교"
   ],
   "milestones": [
    {
     "date": "2026-12-23",
     "title": "초기 버전"
    },
    {
     "date": "2026-12-24",
     "title": "사건 시그널·중복 통합 모델"
    }
   ],
   "evidence": [
    "news_intelligence/README.md",
    "news_intelligence/reports/NEWS_EVENT_STUDY_V2.md"
   ],
   "research": [
    "뉴스 및 산업 분석",
    "위험관리"
   ],
   "last_updated": "2026-12-27",
   "repository_url": "https://github.com/qusrud0113/research-notes/tree/main/projects/news_intelligence",
   "metrics": {
    "python_lines": 26673,
    "test_files": 40,
    "files": 230
   },
   "completed_tasks": 26,
   "pending_tasks": 52,
   "test_results": [
    {
     "check": "compile",
     "status": "PASS",
     "at": "2026-12-28T11:11:08+09:00"
    },
    {
     "check": "unit",
     "status": "FAIL",
     "at": "2026-12-28T11:11:08+09:00"
    }
   ],
   "known_issues": [
    "수익 예측력은 검증되지 않았다",
    "사건 통합이 완전하지 않다",
    "중요도 가중치와 발굴 기준값은 검증되지 않았다"
   ],
   "pending_next": [
    "서로 다른 사건이 통합되는 문제(NEWS-02)",
    "관찰 기간 종료 후 규칙 비교"
   ],
   "related_projects": [
    "market_data",
    "roundtable"
   ]
  },
  {
   "project_id": "roundtable",
   "project_name": "RoundTable 운영·화면·리서치 엔진",
   "name_en": "RoundTable operations and research engine",
   "category": "위험관리",
   "status": "운영 중",
   "current_phase": "산업·기술 관계 기반 리서치 품질 개선",
   "visibility": "B",
   "description": "Telegram과 웹 상황판에서 포트폴리오·뉴스·작업 상태를 보여 주고, 산업·기술 관계를 탐색하는 운영 계층.",
   "summary_en": "Operations layer: Telegram and web views of portfolios, news and jobs, plus an industry research engine.",
   "problem": "여러 프로젝트의 결과를 한 화면에서 같은 계산으로 확인하는 것.",
   "technologies": [
    "Python",
    "SQLite",
    "Telegram Bot API",
    "HTML·JavaScript",
    "로컬 LLM(선택)"
   ],
   "methods": [
    "요구사항 원장으로 검증 상태 관리",
    "Ontology 노드·관계 레지스트리",
    "배포 전 화면 검사와 원복",
    "PC 공통 자원 대기열"
   ],
   "validation": [
    "2026-12-26 전수 감사: 결함 38건 수정, 33건 잔여(당시 기준)"
   ],
   "limits": [
    "포트폴리오 성과의 시간가중·금액가중 구분이 미구현",
    "일부 조회가 두 모듈에서 각각 계산된다",
    "Windows 전용 운영 스크립트가 많다"
   ],
   "next": [
    "리서치 관계의 확보율·검증률 향상",
    "PF 성과 구분(TWR·MWR)"
   ],
   "milestones": [
    {
     "date": "2026-12-09",
     "title": "오케스트레이터 시작"
    },
    {
     "date": "2026-12-26",
     "title": "전수 감사"
    },
    {
     "date": "2026-12-28",
     "title": "산업·기술 관계 리서치 진행"
    }
   ],
   "evidence": [
    "RoundTable/README.md",
    "RoundTable/docs/LAYERS.md",
    "RoundTable/reports/ROUND_TABLE_FULL_SYSTEM_AUDIT.md"
   ],
   "research": [
    "위험관리",
    "뉴스 및 산업 분석"
   ],
   "last_updated": "2026-12-28",
   "repository_url": "https://github.com/qusrud0113/research-notes/tree/main/projects/roundtable",
   "metrics": {
    "python_lines": 84168,
    "test_files": 67,
    "files": 314
   },
   "completed_tasks": 39,
   "pending_tasks": 82,
   "test_results": [
    {
     "check": "compile",
     "status": "PASS",
     "at": "2026-12-28T11:11:08+09:00"
    },
    {
     "check": "unit",
     "status": "FAIL",
     "at": "2026-12-28T11:11:08+09:00"
    }
   ],
   "known_issues": [
    "포트폴리오 성과의 시간가중·금액가중 구분이 미구현",
    "일부 조회가 두 모듈에서 각각 계산된다",
    "Windows 전용 운영 스크립트가 많다"
   ],
   "pending_next": [
    "리서치 관계의 확보율·검증률 향상",
    "PF 성과 구분(TWR·MWR)"
   ],
   "related_projects": [
    "financial_data",
    "news_intelligence"
   ]
  },
  {
   "project_id": "etf_estimator",
   "project_name": "ETF 편입비중 추정",
   "name_en": "ETF weight estimator",
   "category": "퀀트 모델",
   "status": "연구 및 검증 중",
   "current_phase": "수익률 복제 확인, 실제 비중 정확도 미검증(2026-12-16 이후 코드 변경 없음)",
   "visibility": "B",
   "description": "가격 시계열만으로 테마 ETF 구성 비중을 추정하는 연구 도구. 원천 DB는 읽기 전용.",
   "summary_en": "Estimates thematic ETF constituent exposures from price series. Actual weight accuracy is unverified.",
   "problem": "공시 비중이 없거나 늦을 때 수익률로 노출을 추정하는 것.",
   "technologies": [
    "Python 3.13",
    "NumPy",
    "SciPy",
    "pandas",
    "Streamlit",
    "XlsxWriter"
   ],
   "methods": [
    "수익률 정렬(결측 채우기 없음)",
    "모형 A~D 비교",
    "제약 최소제곱 계열 추정"
   ],
   "validation": [
    "SPY 대 AAPL·MSFT·NVDA 229거래일 수익률 복제 확인(후보 관계는 미검증)",
    "실제 편입비중 정확도 UNVERIFIED",
    "PDF·NAV 검증 BLOCKED"
   ],
   "limits": [
    "보유내역·NAV 이력이 없다",
    "한국 조정가격 확보율이 약 0.6%(최근 1년, 당시 점검)"
   ],
   "next": [
    "확인된 보유내역 확보 후 정확도 비교"
   ],
   "milestones": [
    {
     "date": "2026-12-16",
     "title": "Phase 0~2 구현과 점검"
    }
   ],
   "evidence": [
    "ETFWeightEstimator/BUILD_REPORT.md",
    "ETFWeightEstimator/README.md"
   ],
   "research": [
    "자산배분",
    "퀀트 모델"
   ],
   "last_updated": "2026-12-16",
   "repository_url": "https://github.com/qusrud0113/research-notes/tree/main/projects/etf_estimator",
   "metrics": {
    "python_lines": 4639,
    "test_files": 5,
    "files": 32
   },
   "completed_tasks": null,
   "pending_tasks": null,
   "test_results": [
    {
     "check": "compile",
     "status": "PASS",
     "at": "2026-12-28T11:11:08+09:00"
    },
    {
     "check": "unit",
     "status": "PASS",
     "at": "2026-12-28T11:11:08+09:00"
    }
   ],
   "known_issues": [
    "보유내역·NAV 이력이 없다",
    "한국 조정가격 확보율이 약 0.6%(최근 1년, 당시 점검)"
   ],
   "pending_next": [
    "확인된 보유내역 확보 후 정확도 비교"
   ],
   "related_projects": [
    "financial_data",
    "market_data"
   ]
  }
 ],
 "relations": [
  {
   "from": "financial_data",
   "to": "etf_estimator",
   "type": "data",
   "note": "읽기 전용 입력(ETF README)"
  },
  {
   "from": "market_data",
   "to": "etf_estimator",
   "type": "data",
   "note": "읽기 전용 입력(ETF README)"
  },
  {
   "from": "financial_data",
   "to": "roundtable",
   "type": "data",
   "note": "financial_data.db 읽기 전용(docs/LAYERS.md)"
  },
  {
   "from": "news_intelligence",
   "to": "roundtable",
   "type": "data",
   "note": "news.db 읽기 전용(docs/LAYERS.md)"
  },
  {
   "from": "roundtable",
   "to": "news_intelligence",
   "type": "data",
   "note": "roundtable.sqlite3 읽기 전용(docs/LAYERS.md)"
  },
  {
   "from": "market_data",
   "to": "news_intelligence",
   "type": "concept",
   "note": "우주·드론 산업 주제 관련. 데이터 의존은 확인되지 않음"
  }
 ],
 "posts": [
  {
   "id": "04-recovery",
   "title": "코드가 한 대의 PC에만 있다는 것",
   "date": "2026-12-28",
   "project": "roundtable",
   "body": "## 문제\nPC가 고장 나거나 바뀌면 지금까지의 수집기·분석·운영 방식을 다시 만들 수 있을까?\n\n## 조사에서 확인한 것\n대부분의 프로젝트에 Git 저장소가 없었고, 있는 하나도 커밋이 없었습니다. 실행은 Windows 작업 스케줄러와 PowerShell에 의존합니다.\n\n## 구현\n허용 목록으로 코드와 문서만 복사하고, DB는 스키마만 추출해 빈 DB가 만들어지는지 확인합니다. 복원 시험은 원본 폴더 접근을 막은 상태에서 합니다.\n\n## 시험에서 드러난 것\n첫 복원 시험에서 복원본의 코드가 옛 PC의 고정 경로로 원본 폴더를 읽으려 했습니다. 선언하지 않은 패키지도 있었습니다. 복원본의 경로를 새 위치로 바꾸고 패키지 목록을 보완한 뒤에는 원본 접근이 없어졌고 설치가 통과했습니다. 일부 테스트는 여전히 실패합니다.\n\n## 남은 한계\n저장소에는 데이터가 없습니다. 과거 뉴스, 예측 기록, 사용자 입력은 별도의 DB 백업이 있어야 돌아옵니다. macOS와 Linux에서는 아직 실행해 보지 못했습니다."
  },
  {
   "id": "03-event-study",
   "title": "뉴스 이벤트의 주가 반응, 표본이 모자라면 결론도 없다",
   "date": "2026-12-28",
   "project": "news_intelligence",
   "body": "## 문제\n계약 발표, 제재, 리콜 같은 사건이 주가에 의미 있는 반응을 만드는지 알고 싶었습니다.\n\n## 방법\n공개 시점이 확인되는 자료만 사용하고 CAR[0,+1]을 회사 단위 부트스트랩과 BH 5% 보정으로 봤습니다.\n\n## 발생한 문제\n첫 실행은 수집이 중단된 부분 표본이었습니다. 이후 방법은 바꾸지 않고 표본만 채웠습니다.\n\n## 결과\n여러 사건 유형이 **표본 부족**으로 판정할 수 없었습니다. 따라서 이 시스템은 수익 예측력을 주장하지 않습니다.\n\n## 남은 일\n표본 누적과 사건 통합 정확도 개선이 먼저입니다."
  },
  {
   "id": "02-etf-weights",
   "title": "수익률을 복제했다고 비중을 맞힌 것은 아니다",
   "date": "2026-12-28",
   "project": "etf_estimator",
   "body": "## 문제\n테마 ETF의 구성 비중을 가격 시계열만으로 추정할 수 있는지 확인하려 했습니다.\n\n## 구현\n결측을 채우지 않고 수익률을 정렬한 뒤 여러 모형(A~D)을 같은 표본에서 비교했습니다.\n\n## 발생한 문제\n로컬 DB에 보유내역(PDF)과 NAV 이력이 없었습니다. 한국 가격은 조정 종가 확보율이 낮았습니다.\n\n## 확인한 결과\nSPY와 AAPL·MSFT·NVDA의 229거래일 수익률 복제는 계산되었습니다. 그러나 후보 관계는 미검증이며, **실제 편입비중 정확도는 UNVERIFIED**입니다.\n\n## 남은 한계\n확인된 보유내역이 확보되기 전에는 추정 비중을 사실로 제시하지 않습니다."
  },
  {
   "id": "01-point-in-time",
   "title": "과거 시점 조회는 어디까지 믿을 수 있는가",
   "date": "2026-12-28",
   "project": "financial_data",
   "body": "## 문제\n과거 판단을 재현하려면 그날 알 수 있었던 값만 써야 합니다. 나중에 정정된 매출이나 분할이 반영된 가격을 쓰면 결과가 좋아 보일 수 있습니다.\n\n## 검토한 방법\n수집 시각을 발표 시각으로 간주하는 방법은 채택하지 않았습니다. 백필한 행의 수집 시각은 당시에 알 수 있었던 시점이 아닙니다.\n\n## 구현\nSEC 매출은 접수 시각을 기준으로 `usable_from`을 정합니다. 접수 시각이 없거나 장 마감 후 접수되면 다음 날로 미룹니다.\n\n## 발생한 문제\n거시 지표는 `release_date`와 `vintage_date`가 비어 있고 관측일당 버전이 하나뿐입니다. 공급처가 주지 않는 날짜는 만들지 않았습니다.\n\n## 확인한 결과\nSEC 매출은 확보한 범위에서 과거 시점 조회가 됩니다. 거시 지표는 **불가**, 가격은 **검증하지 않음**, 종목 구성은 현재 상태만 있습니다.\n\n## 남은 한계\n현재 상장 종목만 있어 생존 편향이 있습니다. 전체 시장 백테스트의 근거로 쓰지 않습니다."
  }
 ]
};
