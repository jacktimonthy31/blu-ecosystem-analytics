import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# 1. Konfigurasi Halaman (Mode Lebar & Sidebar)
st.set_page_config(page_title="blu Analytics", layout="wide", initial_sidebar_state="expanded")

# 2. Injeksi Custom CSS ala Dribbble
st.markdown("""
<style>
    /* Mengubah font utama */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Styling untuk KPI Cards agar memiliki shadow dan sudut membulat */
    [data-testid="stMetric"] {
        background-color: #ffffff !important;
        border: 1px solid #f0f2f6;
        padding: 20px 24px;
        border-radius: 20px;
        box-shadow: 0px 8px 24px rgba(149, 157, 165, 0.1);
        transition: transform 0.2s;
    }
    [data-testid="stMetric"]:hover {
        transform: translateY(-5px);
    }
    
    /* WARNA HITAM UNTUK LABEL (Judul KPI seperti "Total Balance Out") */
    [data-testid="stMetricLabel"] * {
        color: #4b5563 !important; /* Abu-abu tua/hitam pudar agar elegan */
        font-weight: 600 !important;
    }
    
    /* WARNA HITAM UNTUK ANGKA UTAMA (Nilai Rupiah) */
    [data-testid="stMetricValue"] * {
        font-size: 32px !important;
        font-weight: 800 !important;
        color: #111827 !important; /* Hitam pekat */
    }
    
    /* Mengurangi jarak kosong di atas halaman */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# 3. Membuat Sidebar Navigasi
with st.sidebar:
    st.markdown("## 💠 blu Analytics")
    st.markdown("---")
    st.button("📊 Dashboard", use_container_width=True, type="primary")
    st.button("💸 Transactions", use_container_width=True)
    st.button("👥 Customers", use_container_width=True)
    st.button("⚙️ Settings", use_container_width=True)
    st.markdown("---")
    st.caption("Logged in as: Zaldi (Analyst)")

# 4. Header Konten Utama
st.title("Payment & Business Analytics")
st.markdown("Overview of digital ecosystem flow and daily volumes.")
st.markdown("<br>", unsafe_allow_html=True)

# 5. Load Data
@st.cache_data
def load_data():
    return pd.read_csv("blu_ecosystem_data.csv")
    
df = load_data()

# 6. Baris Pertama: KPI CARDS
col1, col2, col3, col4 = st.columns(4)

total_volume = df['amount'].sum()
avg_trx = df['amount'].mean()

# Kita buat nilainya terlihat lebih 'business-like' dengan persentase pertumbuhan fiktif
col1.metric("Total Balance Out", f"Rp {total_volume/1000000:,.1f} M", "+12.5% vs last month")
col2.metric("Total Transactions", f"{len(df):,}", "+5.2% vs last month")
col3.metric("Avg. Transaction", f"Rp {avg_trx:,.0f}", "-1.2% vs last month")
col4.metric("Active Users", "1,245", "+18.0% vs last month")

st.markdown("<br><br>", unsafe_allow_html=True)

# 7. Baris Kedua: Grafik Area (Trend Transaksi Harian seperti di Dribbble)
st.subheader("Daily Transaction Volume")

df['date'] = pd.to_datetime(df['date'])
daily_vol = df.groupby('date')['amount'].sum().reset_index()

# Membuat grafik area dengan warna biru keunguan (modern tech)
fig_area = px.area(daily_vol, x='date', y='amount', color_discrete_sequence=['#6366f1'])
fig_area.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=0, r=0, t=10, b=0),
    xaxis=dict(showgrid=False, title=""),
    yaxis=dict(showgrid=True, gridcolor='#f3f4f6', title="Volume (Rp)")
)
st.plotly_chart(fig_area, use_container_width=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# 8. Baris Ketiga: Sankey Diagram yang Dipercantik
st.subheader("Ecosystem Money Flow")

# Mapping data untuk Sankey
tahap_1 = df.groupby('transaction_type')['amount'].sum().reset_index()
tahap_1.columns = ['target', 'value']
tahap_1['source'] = 'Saldo blu'

tahap_2 = df.groupby(['transaction_type', 'destination'])['amount'].sum().reset_index()
tahap_2.columns = ['source', 'target', 'value']

alur_data = pd.concat([tahap_1, tahap_2], ignore_index=True)
semua_titik = list(pd.unique(alur_data[['source', 'target']].values.ravel('K')))
kamus_titik = {titik: i for i, titik in enumerate(semua_titik)}
alur_data['source_idx'] = alur_data['source'].map(kamus_titik)
alur_data['target_idx'] = alur_data['target'].map(kamus_titik)

# Warna kustom untuk node (titik) agar elegan
node_colors = ['#10b981' if 'Saldo' in node else '#3b82f6' for node in semua_titik]

fig_sankey = go.Figure(data=[go.Sankey(
    node=dict(
      pad=25,
      thickness=20,
      line=dict(color="rgba(0,0,0,0)", width=0), # <--- UBAH JADI INI
      label=semua_titik,
      color=node_colors
    ),
    link=dict(
      source=alur_data['source_idx'],
      target=alur_data['target_idx'],
      value=alur_data['value'],
      # Warna abu-abu transparan untuk aliran uang
      color="rgba(156, 163, 175, 0.3)" 
    )
)])

fig_sankey.update_layout(margin=dict(l=0, r=0, t=10, b=0))
st.plotly_chart(fig_sankey, use_container_width=True)