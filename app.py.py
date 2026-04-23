import streamlit as st
import pandas as pd
from kiwipython import Kiwi

# 페이지 설정
st.set_page_config(page_title="아동 어휘 분석기", page_icon="🍎")

# 분석기 초기화 (Java 설치 필요 없음)
@st.cache_resource
def get_kiwi():
    return Kiwi()

def main():
    st.title("🍎 아동 어휘 수준 분석기")
    st.write("단어를 입력하면 형태소 분석 결과와 연습 문장을 생성합니다.")
    st.info("이 앱은 Java 설치 없이 파이썬만으로 구동되는 안정적인 버전입니다.")

    kiwi = get_kiwi()
    word = st.text_input("분석할 단어를 입력하세요:", placeholder="예: 학교")

    if word:
        # 형태소 분석 실행
        tokens = kiwi.tokenize(word)
        pos_data = [(t.form, t.tag) for t in tokens]
        
        st.subheader("📊 분석 결과")
        
        # 상세 정보 표로 출력
        df = pd.DataFrame(pos_data, columns=['단어', '품사'])
        st.table(df)

        st.subheader("📝 연습용 문장")
        st.success(f"1. 오늘은 **{word}**에 가서 친구들과 재미있게 놀았어요.")
        st.success(f"2. 선생님께서 **{word}**에서 지켜야 할 규칙을 알려주셨어요.")

if __name__ == '__main__':
    main()