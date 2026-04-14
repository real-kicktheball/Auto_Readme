import os
from pathlib import Path
from google import genai

# 1. API 키 설정
API_KEY = "YOUR_API_KEY"
client = genai.Client(api_key=API_KEY)

def generate_and_save_readme(file_path):
    path = Path(file_path)
    
    if not path.exists():
        print(f"❌ 파일을 찾을 수 없습니다: {file_path}")
        return

    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"❌ 읽기 오류: {e}")
        return

    # 모델 설정 (이전 단계에서 확인한 최신 모델)
    model_id = "gemini-3-flash-preview"

    prompt = f"""
    당신은 전문적인 소프트웨어 엔지니어입니다.
    제공된 소스 코드({path.name})를 분석하여 GitHub README.md 내용을 작성하세요.
    
    [요청 사항]
    - 한국어로 작성할 것
    - 프로젝트 요약, 설치 방법, 주요 로직 설명을 포함할 것
    - 마크다운 형식을 지킬 것
    
    [코드 본문]
    {content}
    """

    print(f"🚀 '{path.name}' 분석 중... 결과물은 'README.md'로 저장됩니다.")

    try:
        response = client.models.generate_content(
            model=model_id,
            contents=prompt
        )
        
        readme_content = response.text

        # 2. 파일 저장 로직: 파일 이름을 README.md로 고정
        output_filename = "README.md"
        
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(readme_content)
            
        print("\n" + "="*50)
        print(f"✅ 생성 완료: {os.path.abspath(output_filename)}")
        print("="*50)

    except Exception as e:
        print(f"❌ 오류 발생: {e}")

if __name__ == "__main__":
    target = input("분석할 파일 경로를 입력하세요: ")
    generate_and_save_readme(target)