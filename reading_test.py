import streamlit as st

st.set_page_config(page_title="중등 국어 서논술형 자동 채점기", layout="wide")

st.title("📝 정기시험 서논술형 스마트 자동 채점 시스템")
st.markdown("학생의 답안을 입력하고 세트별 문항의 자동 채점 결과를 확인하세요.")

# 세트 선택
set_choice = st.selectbox("채점할 문항 세트를 선택하세요.", ["세트 1 (심리학 제재)", "세트 2 (과학 제재)", "세트 3 (예술 제재)"])

st.divider()

# ==========================================
# 세트 1: 심리학 제재 자동 채점
# ==========================================
if set_choice == "세트 1 (심리학 제재)":
    st.subheader("📌 [세트 1] 실전 적용-1 채점")
    
    with st.form("set1_form"):
        st.markdown("### [서·논술형 1] 표 빈칸 채우기 (배점: 각 2점, 총 6점)")
        ans1_q1 = st.text_input("㉠ 답안 입력 (모범: 쉬운 과제 / 친숙한 과목)")
        ans1_q2 = st.text_input("㉡ 답안 입력 (모범: 혼자 차분하게 집중)")
        ans1_q3 = st.text_input("㉢ 답안 입력 (모범: 사회적 억제)")
        
        st.markdown("### [서·논술형 2] 설명 방법 2가지 활용 문장 쓰기 (배점: 10점)")
        st.info("조건: 서로 다른 설명 방법 2개 사용, 괄호 명칭 표기, 지문 내용만 활용")
        method1 = st.selectbox("(1) 사용한 설명 방법 선택", ["선택", "정의", "예시", "인과", "분석", "비교와 대조", "분류와 구분"], key="s1_m1")
        ans2_text1 = st.text_area("(1) 문장 입력 (끝에 괄호 명칭 포함)")
        
        method2 = st.selectbox("(2) 사용한 설명 방법 선택", ["선택", "정의", "예시", "인과", "분석", "비교와 대조", "분류와 구분"], key="s1_m2")
        ans2_text2 = st.text_area("(2) 문장 입력 (끝에 괄호 명칭 포함)")
        
        st.markdown("### [서·논술형 3] 영상 기획안 작성 (배점: 6점)")
        ans3_a = st.text_input("시각 요소 (Ⓐ) 기획 및 효과 입력")
        ans3_b = st.text_input("청각 요소 (Ⓑ) 기획 및 효과 입력")
        
        submitted1 = st.form_submit_button("세트 1 채점 실행")
        
        if submitted1:
            score = 0
            feedback = []
            
            # 문항 1 채점 로직
            s1_1_score = 0
            if any(k in ans1_q1 for k in ["쉬운", "친숙한", "노력이 적게", "단순한"]):
                s1_1_score += 2
            else:
                feedback.append(" [서논술형 1-(1)] 오답: 쉬운 난이도 관련 핵심어 누락")
                
            s1_2_score = 0
            if "혼자" in ans1_q2 and ("집중" in ans1_q2 or "조용히" in ans1_q2):
                s1_2_score += 2
            else:
                feedback.append(" [서논술형 1-(2)] 오답: '혼자'와 '집중' 키워드 동시 충족 필요")
                
            s1_3_score = 0
            if "사회적 억제" in ans1_q3:
                s1_3_score += 2
            else:
                feedback.append(" [서논술형 1-(3)] 오답: 정확한 용어 '사회적 억제' 필요")
            
            total_q1 = s1_1_score + s1_2_score + s1_3_score
            score += total_q1
            
            # 문항 2 채점 로직 (중복 방지 및 키워드 검사)
            q2_score = 0
            if method1 == "선택" or method2 == "선택":
                feedback.append(" [서논술형 2] 설명 방법을 선택해주세요.")
            elif method1 == method2:
                feedback.append(" [서논술형 2] 감점/오답: 동일한 설명 방법을 중복 사용했습니다.")
            else:
                q2_score += 4 # 방법 적절성
                if method1 in ans2_text1 and method2 in ans2_text2:
                    q2_score += 2 # 명칭 괄호 표기
                else:
                    feedback.append(" [서논술형 2] 명칭 불일치: 괄호 안에 선택한 명칭이 정확히 포함되어야 합니다.")
                
                # 키워드 검사 (지문 내용 활용)
                keywords = ["커피숍", "도서관", "과제", "사회적 촉진", "사회적 억제", "혼자", "모임"]
                if any(k in ans2_text1 for k in keywords) and any(k in ans2_text2 for k in keywords):
                    q2_score += 2 # 지문 활용
                    q2_score += 2 # 논리 흐름 가정
                else:
                    feedback.append(" [서논술형 2] 지문 키워드 부족 또는 외부 지식 사용 감점")
            score += q2_score
            
            # 문항 3 채점 로직 (본문 근거 필수 검사)
            q3_score = 0
            if any(k in ans3_a for k in ["어려운 과제", "사회적 억제", "혼자", "집중"]):
                q3_score += 3 # 기획(1)+효과본문근거(2)
            else:
                feedback.append(" [서논술형 3-(1)] 오답: 시각 효과 서술에 본문 근거('어려운 과제', '혼자 집중' 등) 누락")
                
            if any(k in ans3_b for k in ["혼자", "집중", "조용", "차분"]):
                q3_score += 3 # 기획(1)+효과본문근거(2)
            else:
                feedback.append(" [서논술형 3-(2)] 오답: 청각 효과 서술에 본문 근거 누락")
            score += q3_score
            
            st.success(f"🎯 총점: {score} / 22점")
            if feedback:
                st.warning("⚠️ 피드백 및 감점 사유:\n" + "\n".join(feedback))
            else:
                st.balloons()

# ==========================================
# 세트 2: 과학 제재 자동 채점
# ==========================================
elif set_choice == "세트 2 (과학 제재)":
    st.subheader("📌 [세트 2] 실전 적용-2 채점")
    
    with st.form("set2_form"):
        st.markdown("### [서·논술형 1] 표 빈칸 채우기 (배점: 각 2점, 총 6점)")
        ans1_q1 = st.text_input("㉠ 답안 입력 (모범: 높은 곳에 고여 있는 물)")
        ans1_q2 = st.text_input("㉡ 답안 입력 (모범: 전하가 이동하지 않고 머물러 있음)")
        ans1_q3 = st.text_input("㉢ 답안 입력 (모범: 위험하지 않음 / 피해가 없음)")
        
        st.markdown("### [서·논술형 2] 설명 방법 2가지 활용 문장 쓰기 (배점: 10점)")
        method1 = st.selectbox("(1) 사용한 설명 방법 선택", ["선택", "정의", "예시", "인과", "분석", "비교와 대조", "분류와 구분"], key="s2_m1")
        ans2_text1 = st.text_area("(1) 문장 입력", key="s2_t1")
        
        method2 = st.selectbox("(2) 사용한 설명 방법 선택", ["선택", "정의", "예시", "인과", "분석", "비교와 대조", "분류와 구분"], key="s2_m2")
        ans2_text2 = st.text_area("(2) 문장 입력", key="s2_t2")
        
        st.markdown("### [서·논술형 3] 영상 기획안 작성 (배점: 6점)")
        ans3_a = st.text_input("시각 요소 (Ⓐ) 기획 및 효과 입력", key="s2_a")
        ans3_b = st.text_input("청각 요소 (Ⓑ) 기획 및 효과 입력", key="s2_b")
        
        submitted2 = st.form_submit_button("세트 2 채점 실행")
        
        if submitted2:
            score = 0
            feedback = []
            
            # 문항 1 채점
            s1_1 = 2 if any(k in ans1_q1 for k in ["고여", "멈춰"]) else 0
            if s1_1 == 0: feedback.append(" [서논술형 1-(1)] 오답: '고여 있는' 핵심어 누락")
            
            s1_2 = 2 if any(k in ans1_q2 for k in ["이동하지", "머물러", "정지"]) else 0
            if s1_2 == 0: feedback.append(" [서논술형 1-(2)] 오답: '이동하지 않음/머물러 있음' 누락")
            
            s1_3 = 2 if any(k in ans1_q3 for k in ["위험하지", "피해가 없", "안전"]) else 0
            if s1_3 == 0: feedback.append(" [서논술형 1-(3)] 오답: '위험하지 않음' 내용 누락")
            
            score += (s1_1 + s1_2 + s1_3)
            
            # 문항 2 채점
            q2_score = 0
            if method1 != "선택" and method2 != "선택" and method1 != method2:
                q2_score += 4
                if method1 in ans2_text1 and method2 in ans2_text2: q2_score += 2
                else: feedback.append(" [서논술형 2] 괄호 명칭 불일치")
                
                if any(k in ans2_text1 for k in ["정전기", "전하", "정지", "고여", "전압"]) and any(k in ans2_text2 for k in ["정전기", "전하", "정지", "고여", "전압"]):
                    q2_score += 4
                else: feedback.append(" [서논술형 2] 지문 키워드 부족")
            else:
                feedback.append(" [서논술형 2] 방법 중복 또는 미선택 오류")
            score += q2_score
            
            # 문항 3 채점 (본문 근거 필수)
            q3_score = 0
            if any(k in ans3_a for k in ["전압", "이동하지 안", "위험하지 안", "고여"]): q3_score += 3
            else: feedback.append(" [서논술형 3-(1)] 오답: 시각 효과에 정전기의 과학적 특성(전하 이동 없음 등) 근거 누락")
            
            if any(k in ans3_b for k in ["조용", "정지", "피해가 없", "고여"]): q3_score += 3
            else: feedback.append(" [서논술형 3-(2)] 오답: 청각 효과에 본문 근거 누락")
            score += q3_score
            
            st.success(f"🎯 총점: {score} / 22점")
            if feedback: st.warning("⚠️ 피드백:\n" + "\n".join(feedback))
            else: st.balloons()

# ==========================================
# 세트 3: 예술 제재 자동 채점
# ==========================================
elif set_choice == "세트 3 (예술 제재)":
    st.subheader("📌 [세트 3] 실전 적용-3 채점")
    
    with st.form("set3_form"):
        st.markdown("### [서·논술형 1] 표 빈칸 채우기 (배점: 각 2점, 총 6점)")
        ans1_q1 = st.text_input("㉠ 답안 입력 (모범: 로봇의 피겨 스케이팅)")
        ans1_q2 = st.text_input("㉡ 답안 입력 (모범: 감정/철학이 없어 예술로 보기 어려움)")
        ans1_q3 = st.text_input("㉢ 답안 입력 (모범: 미술계 변화 및 범주 확장)")
        
        st.markdown("### [서·논술형 2] 설명 방법 2가지 활용 문장 쓰기 (배점: 10점)")
        method1 = st.selectbox("(1) 사용한 설명 방법 선택", ["선택", "정의", "예시", "인과", "분석", "비교와 대조", "분류와 구분"], key="s3_m1")
        ans2_text1 = st.text_area("(1) 문장 입력", key="s3_t1")
        
        method2 = st.selectbox("(2) 사용한 설명 방법 선택", ["선택", "정의", "예시", "인과", "분석", "비교와 대조", "분류와 구분"], key="s3_m2")
        ans2_text2 = st.text_area("(2) 문장 입력", key="s3_t2")
        
        st.markdown("### [서·논술형 3] 영상 기획안 작성 (배점: 6점)")
        ans3_a = st.text_input("시각 요소 (Ⓐ) 기획 및 효과 입력", key="s3_a")
        ans3_b = st.text_input("청각 요소 (Ⓑ) 기획 및 효과 입력", key="s3_b")
        
        submitted3 = st.form_submit_button("세트 3 채점 실행")
        
        if submitted3:
            score = 0
            feedback = []
            
            # 문항 1 채점
            s1_1 = 2 if "로봇" in ans1_q1 and "피겨" in ans1_q1 else 0
            if s1_1 == 0: feedback.append(" [서논술형 1-(1)] 오답: '로봇'과 '피겨 스케이팅' 누락")
            
            # 수정된 s1_2 채점 로직 (SyntaxError 해결 완료)
            if any(k in ans1_q2 for k in ["감정", "철학"]) and any(k in ans1_q2 for k in ["예술", "보기 어렵", "아님"]):
                s1_2 = 2
            else:
                s1_2 = 0
                feedback.append(" [서논술형 1-(2)] 오답: 결론(예술 아님) 또는 근거(감정/철학 부재) 누락")
            
            s1_3 = 2 if any(k in ans1_q3 for k in ["변화", "범주 확장", "상징적"]) else 0
            if s1_3 == 0: feedback.append(" [서논술형 1-(3)] 오답: '미술계 변화' 또는 '범주 확장' 누락")
            
            score += (s1_1 + s1_2 + s1_3)
            
            # 문항 2 채점
            q2_score = 0
            if method1 != "선택" and method2 != "선택" and method1 != method2:
                q2_score += 4
                if method1 in ans2_text1 and method2 in ans2_text2: q2_score += 2
                else: feedback.append(" [서논술형 2] 괄호 명칭 불일치")
                
                if any(k in ans2_text1 for k in ["에드몽", "감정", "철학", "범주", "올림픽"]) and any(k in ans2_text2 for k in ["에드몽", "감정", "철학", "범주", "올림픽"]):
                    q2_score += 4
                else: feedback.append(" [서논술형 2] 지문 키워드 부족 또는 외부 AI 지식 사용")
            else:
                feedback.append(" [서논술형 2] 방법 중복 또는 미선택 오류")
            score += q2_score
            
            # 문항 3 채점 (본문 근거 필수)
            q3_score = 0
            if any(k in ans3_a for k in ["감정", "철학", "노력", "열정", "마음의 울림"]): q3_score += 3
            else: feedback.append(" [서논술형 3-(1)] 오답: 시각 효과 서술에 인간 예술의 특성(감정, 열정 등) 근거 누락")
            
            if any(k in ans3_b for k in ["감정", "철학", "울림", "인간"]): q3_score += 3
            else: feedback.append(" [서논술형 3-(2)] 오답: 청각 효과 서술에 본문 근거 누락")
            score += q3_score
            
            st.success(f"🎯 총점: {score} / 22점")
            if feedback: st.warning("⚠️ 피드백:\n" + "\n".join(feedback))
            else: st.balloons()
