import streamlit as st
import re

def grade_q1(answer):
    feedback = []
    score = 0
    
    # 1. 기호 및 의미 확인 (허용 범위 포함)
    has_a = bool(re.search(r'[Aa에이]', answer))
    has_b = bool(re.search(r'[Bb비]', answer))
    meaning_a = bool(re.search(r'결정권|자유|개성|존중|입고\s*싶은', answer))
    meaning_b = bool(re.search(r'경제|부담|가격|돈|비용|비싸|옷값', answer))
    
    if (has_a or meaning_a) and (has_b or meaning_b):
        score += 2
        feedback.append("✅ 타당한 근거(A, B)의 의미가 잘 포함되었습니다.")
    else:
        feedback.append("❌ 근거 A(자기 결정권 등)와 B(경제적 부담 등)의 의미가 모두 포함되어야 합니다.")
        
    # 2. 오개념 및 부적절한 자료 사용 확인
    if re.search(r'유행|Y2K|크롭티|와이드\s*팬츠|빈부\s*격차', answer):
        score -= 1
        feedback.append("⚠️ 주의: 자료 C(유행)나 D(빈부격차)는 주장을 뒷받침하는 타당한 근거로 적절하지 않습니다.")
        
    # 3. 결론 방향성 확인
    if re.search(r'사복|허용|폐지', answer):
        score += 1
        feedback.append("✅ '사복 허용' 또는 '교복 폐지'라는 결론이 명확합니다.")
    else:
        feedback.append("❌ 글의 목적(사복 등교 허용 주장)이 명확히 드러나지 않았습니다.")
        
    return score, feedback

def grade_q2(answer_title, answer_first, answer_delete):
    feedback = []
    score = 0
    
    # 1. 제목 방향성
    if re.search(r'줄이|문제|과도|위험|어떨까|괜찮은가|안\s*된다', answer_title):
        score += 1
        feedback.append("✅ 제목에 주장의 방향성이 잘 드러납니다.")
    else:
        feedback.append("❌ 제목이 너무 평이합니다. 주장이 드러나게 고쳐보세요.")
        
    # 2. 의문문 변형
    if re.search(r'\?|않습니까|할까|까\s*$', answer_first):
        score += 1
        feedback.append("✅ 독자의 주의를 끄는 의문문 형태를 잘 사용했습니다.")
    else:
        feedback.append("❌ 서론 첫 문장이 의문문 형태로 변형되지 않았습니다.")
        
    # 3. 삭제 문장 정확성 (오개념 필터링)
    if re.search(r'폴더블|접을\s*수|신제품', answer_delete):
        score += 1
        feedback.append("✅ 통일성을 해치는 문장을 정확히 찾아 삭제했습니다.")
    elif re.search(r'학습\s*자료|소통', answer_delete):
        feedback.append("❌ 삭제할 문장을 잘못 찾았습니다. 해당 문장은 예상되는 반론으로 글에 필요한 부분입니다.")
    else:
        feedback.append("❌ 통일성을 해치는 문장(폴더블 스마트폰 관련)을 찾지 못했습니다.")
        
    return score, feedback

def grade_q3(answer):
    feedback = []
    score = 0
    
    # 1. 반론 예측 및 재반박 (논리적 연결 확인)
    objection_a = bool(re.search(r'비만|칼로리|살이|건강|당분', answer))
    objection_d = bool(re.search(r'마라탕|자극적|매운', answer))
    rebuttal_b = bool(re.search(r'수익|장학금|복지|환원', answer))
    rebuttal_c = bool(re.search(r'집중|허기|배고프', answer))
    
    if objection_a or objection_d:
        score += 1
        feedback.append("✅ 반대 측이 내세울 우려 사항(반론)을 잘 예측했습니다.")
    else:
        feedback.append("❌ 반대 측의 반론(비만 우려 등)이 명시되지 않았습니다.")
        
    if rebuttal_b or rebuttal_c:
        score += 1
        feedback.append("✅ 찬성 측 자료를 활용하여 타당한 재반박을 제시했습니다.")
    else:
        feedback.append("❌ 반론을 꺾을 수 있는 논리적인 재반박(집중력 향상, 수익금 환원 등)이 부족합니다.")
        
    # 오개념 필터링 (논리 비약)
    if (objection_a and rebuttal_b and not rebuttal_c) or (objection_d and rebuttal_c and not rebuttal_b):
        feedback.append("⚠️ 주의: 예측한 반론과 재반박의 논리적 연결이 다소 어색할 수 있습니다. (예: 건강 문제를 장학금으로 덮는 것은 한계가 있음)")
        
    # 2. 정중한 어조
    if re.search(r'습니다|바랍니다|주십시오|까요|시길', answer):
        score += 1
        feedback.append("✅ 건의문에 맞는 정중한 어조(높임말)를 잘 사용했습니다.")
    else:
        feedback.append("❌ 상대를 존중하고 설득하는 정중한 어조가 부족합니다.")
        
    return score, feedback

# Streamlit UI Configuration
st.title("📝 국어과 서술형 답안 자동 채점 시스템")
st.markdown("학생들이 작성한 답안을 입력하면, 설정된 채점 기준과 유의어 사전을 바탕으로 즉각적인 피드백을 제공합니다.")

st.header("문항 1: 자료의 타당성 평가")
q1_ans = st.text_area("문항 1 답안을 입력하세요:", height=150)
if st.button("문항 1 채점하기"):
    if q1_ans:
        score, fb = grade_q1(q1_ans)
        st.write(f"**예상 점수:** {score}/3 점")
        for f in fb: st.write(f)

st.divider()

st.header("문항 2: 글의 통일성 점검 및 고쳐쓰기")
q2_title = st.text_input("변경한 제목:")
q2_first = st.text_input("바꾼 첫 문장:")
q2_delete = st.text_input("삭제할 문장 (핵심어 또는 전체):")
if st.button("문항 2 채점하기"):
    if q2_title or q2_first or q2_delete:
        score, fb = grade_q2(q2_title, q2_first, q2_delete)
        st.write(f"**예상 점수:** {score}/3 점")
        for f in fb: st.write(f)

st.divider()

st.header("문항 3: 반론 예측 및 재반박")
q3_ans = st.text_area("문항 3 답안을 입력하세요:", height=150)
if st.button("문항 3 채점하기"):
    if q3_ans:
        score, fb = grade_q3(q3_ans)
        st.write(f"**예상 점수:** {score}/3 점")
        for f in fb: st.write(f)
