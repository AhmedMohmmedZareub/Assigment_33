import streamlit as st
import requests
import pandas as pd

# 🔗 الرابط النهائي المباشر لجلب وعرض البيانات من السحابة (CRUD: Read)
FIREBASE_URL = "https://israa-medical-bckend-default-rtdb.firebaseio.com/patients.json"

st.set_page_config(page_title="Israa Medical Cloud Backend", layout="centered")

st.title("🏥 نظام إدارة سجلات المرضى السحابي")
st.write("التكليف الثالث: ربط التطبيق بقاعدة البيانات السحابية Firebase")

# ----------------- 1. واجهة إدخال البيانات (Create) -----------------
st.subheader("📝 تسجيل مريض جديد")

with st.form("patient_form", clear_on_submit=True):
    patient_id = st.text_input("رقم الهوية / الملف المرضي")
    name = st.text_input("اسم المريض بالكامل")
    age = st.number_input("العمر", min_value=1, max_value=120, value=30)
    chronic_disease = st.selectbox("هل يعاني من مرض مزمن؟", ["لا يوجد", "سكري", "ضغط الدم", "أخرى"])
    
    submit_button = st.form_submit_button("حفظ السجل في السحابة")

if submit_button:
    if patient_id and name:
        # تجهيز البيانات كـ JSON لرفعها للباكيند
        patient_data = {
            "name": name,
            "age": int(age),
            "disease": chronic_disease
        }
        
        # إرسال طلب PUT للباكيند السحابي لحفظ البيانات (CRUD: Create)
        url = f"https://israa-medical-bckend-default-rtdb.firebaseio.com/patients/{patient_id}.json"
        response = requests.put(url, json=patient_data)
        
        if response.status_code == 200:
            st.success(f"✅ تم بنجاح حفظ سجل المريض {name} في قاعدة بيانات Firebase السحابية!")
    else:
        st.error("⚠️ يرجى ملء الحقول الأساسية (الرقم والاسم).")

st.markdown("---")

# ----------------- 2. واجهة عرض البيانات الحية (Read) -----------------
st.subheader("📋 السجلات الطبية الحالية في Firebase")

# جلب البيانات من الباكيند السحابي (CRUD: Read)
response = requests.get(FIREBASE_URL)
data = response.json()

if data:
    # تحويل البيانات القادمة من Firebase إلى جدول منظم
    formatted_data = []
    for p_id, info in data.items():
        if info: 
            formatted_data.append({
                "رقم المريض": p_id,
                "الاسم": info.get("name"),
                "العمر": info.get("age"),
                "التشخيص/المرض المزمن": info.get("disease")
            })
    
    df = pd.DataFrame(formatted_data)
    st.dataframe(df, use_container_width=True)
else:
    st.info("📂 لا توجد سجلات مرضى مخزنة في السحابة حالياً.")