import streamlit as st
import hashlib
from datetime import datetime, timedelta

# ⚠️ ត្រូវតែជាកូដសម្ងាត់ដូចគ្នានឹង App ធំ
SECRET_SALT = "Pheak_Recap_Secret_2026_@!"

# ការកំណត់រចនាបថ Web App
st.set_page_config(page_title="License Manager", page_icon="🔐", layout="centered")

st.title("🔐 Visualizer Key Generator")
st.markdown("កម្មវិធីបង្កើត License Key សម្រាប់អតិថិជន")

# ប្រអប់វាយទិន្នន័យ (UI)
user_hwid = st.text_input("បញ្ចូលលេខ HWID របស់ភ្ញៀវទីនេះ៖", placeholder="ឧ. 23006B9C-79A6...")
days_to_add = st.number_input("តើចង់ឱ្យប្រើបានប៉ុន្មានថ្ងៃ?", min_value=1, max_value=3650, value=30, step=1)

# ប៊ូតុង Generate
if st.button("✨ បង្កើត License Key", type="primary", use_container_width=True):
    if user_hwid.strip():
        # គណនាថ្ងៃ
        expire_date = datetime.now() + timedelta(days=int(days_to_add))
        expire_str = expire_date.strftime("%Y-%m-%d")
        
        # បង្កើត Key
        raw_key = user_hwid.strip() + expire_str + SECRET_SALT
        valid_hash = hashlib.sha256(raw_key.encode()).hexdigest()[:15].upper()
        final_key = f"{expire_str}-{valid_hash}"
        
        # បង្ហាញលទ្ធផល
        st.success(f"✅ ជោគជ័យ! ភ្ញៀវអាចប្រើបានរហូតដល់ថ្ងៃទី: **{expire_str}**")
        st.info("👇 សូម Copy លេខកូដខាងក្រោមនេះផ្ញើទៅឱ្យភ្ញៀវ៖")
        st.code(final_key, language="text")
    else:
        st.error("❌ សូមបញ្ចូលលេខ HWID ជាមុនសិន!")