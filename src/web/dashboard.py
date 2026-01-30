import streamlit as st
import requests
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sentinel AI Pro", layout="wide")

st.title("🛡️ Sentinel AI: Gelişmiş Zafiyet Analizörü")
st.markdown("C/C++ kodunuzdaki güvenlik açıklarını yapay zeka ile tespit edin.")

uploaded_file = st.file_uploader("Analiz edilecek dosyayı seçin", type=["c", "cpp", "h"])

if uploaded_file is not None:
    file_contents = uploaded_file.getvalue().decode("utf-8")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📄 Kaynak Kod")
        st.code(file_contents, language="c")

    if st.button("🚀 Analizi Başlat"):
        with st.spinner("Yapay zeka analiz ediyor, lütfen bekleyin..."):
            try:
                files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
                response = requests.post("http://api:8000/analyze", files=files)
                result = response.json()
                data = result.get("data", {}) 
                
                if "error" in data:
                    st.error(f"❌ Yapay Zeka Hatası: {data['error']}")
                
                elif "score" in data:
                    with col2:
                        st.subheader("📊 Analiz Sonucu")
                        st.metric("Güvenlik Puanı", f"{data['score']}/100")
                        
                        if data.get("vulnerabilities"):
                            df = pd.DataFrame(data["vulnerabilities"])
                            st.dataframe(df[["type", "severity", "line", "description"]])
                            
                            fig = px.pie(df, names='severity', title='Risk Dağılımı', 
                                         color_discrete_sequence=['red', 'orange', 'green'])
                            st.plotly_chart(fig)
                        
                        st.info(f"💡 **Özet:** {data.get('summary', 'Özet bulunamadı.')}")
                
                else:
                    st.warning("Beklenmedik bir veri formatı alındı.")

            except Exception as e:
                st.error(f"Bağlantı Hatası: Backend API çalışmıyor olabilir. Detay: {e}")