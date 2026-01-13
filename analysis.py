import pandas as pd
import os
import matplotlib

# 1. 화면 출력 없이 파일 저장만 수행하는 모드로 설정
matplotlib.use('Agg') 
import matplotlib.pyplot as plt

# 2. 한글 폰트 설정
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

# 3. 경로 설정
current_folder = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(current_folder, 'data', 'jobs.csv')
save_path = os.path.join(current_folder, 'skill_analysis.png')

def run_analysis():
    print(f"🔎 탐색 중인 경로: {csv_path}")
    
    try:
        # 데이터 로드
        df = pd.read_csv(csv_path, encoding='utf-8-sig')
        print("✅ 데이터 로드 성공!")
        
        # 데이터 전처리
        df.columns = df.columns.str.strip()
        df['full_info'] = df['requirement'].fillna('') + " " + df['preferred'].fillna('')
        
        target_skills = ['Python', 'SQL', 'PyTorch', 'TensorFlow', 'Pandas', 'Spark', '금융', '머신러닝', '정처기', 'SQLD', 'ADSP']
        skill_results = {skill: df['full_info'].str.contains(skill, case=False).sum() for skill in target_skills}
        
        # 데이터프레임 생성 및 정렬
        result_df = pd.DataFrame({'기술스택': skill_results.keys(), '언급횟수': skill_results.values()})
        result_df = result_df.sort_values(by='언급횟수', ascending=True)

        # 4. 그래프 그리기 시작
        print("📊 그래프 생성을 시작합니다...")
        plt.figure(figsize=(10, 6))
        plt.barh(result_df['기술스택'], result_df['언급횟수'], color='royalblue')
        plt.title('AI 엔지니어 채용 공고 기술 스택 분석')
        plt.tight_layout()

        # 5. 파일 저장 시도 및 에러 체크
        print(f"💾 저장을 시도합니다: {save_path}")
        plt.savefig(save_path)
        
        if os.path.exists(save_path):
            print("-" * 50)
            print(f"✨ [성공] 파일 생성 완료! 위치: {save_path}")
            print("-" * 50)
        else:
            print("❌ [실패] 파일이 생성되지 않았습니다.")

    except Exception as e:
        # 에러가 나면 무엇 때문인지 출력
        print(f"🚨 분석 중 에러 발생: {e}")

if __name__ == "__main__":
    run_analysis()