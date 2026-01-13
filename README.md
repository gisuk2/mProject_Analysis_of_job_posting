# 📊 AI 채용 공고 기술 스택 분석 프로젝트

채용 공고 데이터를 바탕으로 데이터 분석 및 AI 직군에서 요구하는 핵심 기술 스택의 비중을 분석하고 시각화하는 토이 프로젝트입니다.

## 📌 주요 기능
- **데이터 로드**: `jobs.csv` 파일로부터 채용 정보를 읽어옵니다.
- **키워드 분석**: Pandas를 활용해 자격 요건 및 우대 사항에서 핵심 키워드(Python, SQL, PyTorch 등)의 빈도를 계산합니다.
- **데이터 시각화**: Matplotlib을 사용하여 기술 스택별 수요도를 막대 그래프(`png`)로 생성합니다.

## 🛠 사용 기술
- **Language**: Python 3.11+
- **Library**: Pandas, Matplotlib, OS

## 📂 폴더 구조
```text
mini_Project_Analysis_of_job_posting/
├── data/
│   └── jobs.csv          # 채용 공고 데이터
├── analysis.py           # 분석 및 시각화 메인 코드
├── skill_analysis.png    # 생성된 시각화 결과물
├── requirements.txt      # 필요한 라이브러리 목록
└── README.md             # 프로젝트 설명서