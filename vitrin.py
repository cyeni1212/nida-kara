import math
import os
import random
import urllib.parse
import streamlit as st

# --- AYARLAR (Nida Hocam'ın gerçek bilgilerini buradan güncelleyin) ---
WHATSAPP_NO = "905000000000"  # Başında + veya 0 olmadan 905XXXXXXXXX
INSTAGRAM_HANDLE = "nidakarakocluk"
EMAIL_ADRES = "iletisim@nidakara.com"
SEHIR = "Online (Tüm Türkiye & Dünya) / Yüz Yüze"

# Sayfa Ayarları
st.set_page_config(
    page_title="Nida Kara | Profesyonel Yaşam Koçluğu",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- YÜKSEK KONTRASTLI PREMIUM CSS (Silik Yazı Sorunu %100 Çözüldü) ---
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}

    /* Ana Arka Plan ve Global Net Metin Rengi */
    .stApp {{
        background-color: #FAF7F2 !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
        color: #1A2421 !important;
    }}

    /* Tüm Streamlit Metin, Başlık ve Etiketlerini Netleştir */
    p, li, span, label, div {{
        color: #1A2421;
    }}
    h1, h2, h3, h4, .serif-font {{
        font-family: 'Playfair Display', serif !important;
        color: #1B3028 !important;
    }}
    [data-testid="stWidgetLabel"] p,
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li {{
        color: #1F2925 !important;
        font-weight: 500;
    }}

    /* Sekmeler (Tabs) - Silik Görünümü Kaldır */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 8px;
        background-color: #EFE9DF;
        padding: 6px;
        border-radius: 14px;
    }}
    .stTabs [data-baseweb="tab"] {{
        background-color: transparent !important;
        border-radius: 10px !important;
        padding: 10px 18px !important;
        color: #2B3A32 !important;
        font-weight: 600 !important;
    }}
    .stTabs [data-baseweb="tab"] p {{
        color: #2B3A32 !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
    }}
    .stTabs [aria-selected="true"] {{
        background-color: #1B3028 !important;
        box-shadow: 0 4px 10px rgba(27, 48, 40, 0.2);
    }}
    .stTabs [aria-selected="true"] p {{
        color: #FFFFFF !important;
    }}

    /* Form Input, Selectbox ve Textarea Netleştirme */
    input, textarea, [data-baseweb="select"] > div {{
        background-color: #FFFFFF !important;
        color: #1A2421 !important;
        border: 1.5px solid #D5CBBF !important;
        border-radius: 10px !important;
    }}
    ::placeholder {{
        color: #6B7280 !important;
    }}

    /* Expander (SSS) Netleştirme */
    [data-testid="stExpander"] {{
        background-color: #FFFFFF !important;
        border: 1px solid #E2D9CC !important;
        border-radius: 12px !important;
        margin-bottom: 0.6rem;
    }}
    [data-testid="stExpander"] summary p {{
        color: #1B3028 !important;
        font-weight: 700 !important;
    }}

    /* Butonlar (Primary & Link & Download) */
    .stButton > button,
    .stFormSubmitButton > button,
    .stDownloadButton > button,
    [data-testid="stLinkButton"] > a {{
        background-color: #1B3028 !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.65rem 1.2rem !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
    }}
    .stButton > button p,
    .stFormSubmitButton > button p,
    .stDownloadButton > button p,
    [data-testid="stLinkButton"] > a p {{
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }}
    .stButton > button:hover,
    .stFormSubmitButton > button:hover,
    .stDownloadButton > button:hover,
    [data-testid="stLinkButton"] > a:hover {{
        background-color: #2C4C3F !important;
        transform: translateY(-2px);
    }}

    /* Üst Bilgi Şeridi */
    .top-bar {{
        background: linear-gradient(90deg, #1B3028 0%, #2D4A3E 100%);
        color: #FFFFFF !important;
        text-align: center;
        padding: 0.65rem 1rem;
        border-radius: 12px;
        font-size: 0.9rem;
        margin-bottom: 1.8rem;
        box-shadow: 0 4px 14px rgba(27, 48, 40, 0.15);
    }}
    .top-bar span, .top-bar strong {{
        color: #FFFFFF !important;
    }}

    /* Hero Alanı */
    .hero-eyebrow {{
        font-size: 0.85rem;
        color: #7A5C3E !important;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 0.5rem;
    }}
    .hero-title {{
        font-family: 'Playfair Display', serif;
        font-size: 2.9rem;
        font-weight: 700;
        color: #1B3028 !important;
        line-height: 1.15;
        margin-bottom: 1rem;
    }}
    .hero-quote {{
        border-left: 4px solid #8C6D4F;
        background-color: #F3EDE4;
        padding: 0.9rem 1.2rem;
        border-radius: 0 10px 10px 0;
        font-style: italic;
        color: #2C2621 !important;
        font-size: 1.03rem;
        margin: 1.1rem 0;
        font-weight: 500;
    }}
    .hero-text {{
        font-size: 1.03rem;
        color: #2B3330 !important;
        line-height: 1.75;
        margin-bottom: 1.3rem;
    }}

    /* Profil Fotoğrafı */
    [data-testid="stImage"] img {{
        border-radius: 22px;
        box-shadow: 0 18px 40px rgba(27, 48, 40, 0.16);
        border: 5px solid #FFFFFF;
    }}

    /* İstatistik Kartları */
    .stat-card {{
        background: #FFFFFF;
        border: 1.5px solid #E5DDD2;
        border-radius: 14px;
        padding: 1rem;
        text-align: center;
        box-shadow: 0 4px 12px rgba(0,0,0,0.03);
    }}
    .stat-num {{
        font-family: 'Playfair Display', serif;
        font-size: 1.55rem;
        font-weight: 700;
        color: #1B3028 !important;
    }}
    .stat-label {{
        font-size: 0.84rem;
        color: #4A5550 !important;
        font-weight: 600;
        margin-top: 0.2rem;
    }}

    /* Günün Farkındalık Kartı */
    .daily-card {{
        background: linear-gradient(135deg, #1B3028 0%, #2C4B3E 100%);
        color: #FFFFFF !important;
        padding: 1.6rem 2rem;
        border-radius: 16px;
        margin: 1.2rem 0;
        box-shadow: 0 10px 25px rgba(27, 48, 40, 0.18);
    }}
    .daily-card h4 {{
        color: #E5D3B3 !important;
        margin: 0 0 0.5rem 0;
        font-size: 0.95rem;
        letter-spacing: 1px;
        text-transform: uppercase;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }}
    .daily-card p {{
        color: #FFFFFF !important;
        font-family: 'Playfair Display', serif;
        font-size: 1.35rem;
        margin: 0;
        line-height: 1.5;
    }}

    /* Lüks Kartlar */
    .luxury-card {{
        background-color: #FFFFFF;
        border: 1.5px solid #E2D9CC;
        border-radius: 16px;
        padding: 1.8rem;
        height: 100%;
        margin-bottom: 1.2rem;
        box-shadow: 0 6px 18px rgba(27, 48, 40, 0.05);
        transition: transform 0.25s ease, box-shadow 0.25s ease;
    }}
    .luxury-card:hover {{
        transform: translateY(-4px);
        box-shadow: 0 14px 28px rgba(27, 48, 40, 0.1);
    }}
    .luxury-card h3 {{
        color: #1B3028 !important;
        margin-top: 0.4rem;
        margin-bottom: 0.7rem;
        font-size: 1.4rem;
    }}
    .luxury-card p, .luxury-card li {{
        color: #262E2B !important;
        font-size: 0.96rem;
        line-height: 1.65;
    }}
    .featured-card {{
        border: 2.5px solid #1B3028;
        background: linear-gradient(180deg, #FFFFFF 0%, #F1F6F3 100%);
    }}

    /* Rozetler */
    .badge {{
        display: inline-block;
        background-color: #EFE6D8;
        color: #5C4329 !important;
        padding: 0.3rem 0.85rem;
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 700;
        margin-bottom: 0.6rem;
    }}
    .badge-dark {{
        display: inline-block;
        background-color: #1B3028;
        color: #FFFFFF !important;
        padding: 0.3rem 0.85rem;
        border-radius: 50px;
        font-size: 0.8rem;
        font-weight: 700;
        margin-bottom: 0.6rem;
    }}

    /* Danışan Yorumları */
    .testimonial-card {{
        background-color: #FFFFFF;
        border: 1px solid #E2D9CC;
        border-top: 4px solid #8C6D4F;
        border-radius: 14px;
        padding: 1.5rem;
        box-shadow: 0 6px 16px rgba(0,0,0,0.04);
        height: 100%;
    }}
    .testimonial-text {{
        font-style: italic;
        color: #262E2B !important;
        font-size: 0.96rem;
        line-height: 1.65;
        margin-bottom: 1rem;
    }}
    .testimonial-author {{
        font-weight: 700;
        color: #1B3028 !important;
        font-size: 0.92rem;
    }}

    /* Adım Kutuları */
    .step-box {{
        background-color: #FFFFFF;
        border: 1px solid #E2D9CC;
        border-left: 5px solid #1B3028;
        padding: 1.2rem 1.4rem;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.04);
        margin-bottom: 1rem;
        color: #1F2925 !important;
    }}

    /* Uzmanlık Şeridi */
    .trust-strip {{
        background-color: #EFE9DF;
        border-radius: 14px;
        padding: 1rem 1.5rem;
        display: flex;
        justify-content: space-around;
        flex-wrap: wrap;
        gap: 1rem;
        margin: 1.2rem 0 1.8rem 0;
        font-weight: 700;
        color: #1B3028 !important;
        font-size: 0.92rem;
    }}

    /* Alt Bilgi (Footer) */
    .custom-footer {{
        background-color: #1B3028;
        color: #F4EFE6 !important;
        padding: 2.2rem;
        border-radius: 16px;
        margin-top: 3rem;
        text-align: center;
    }}
    .custom-footer h3, .custom-footer p {{
        color: #F4EFE6 !important;
    }}
    .custom-footer a {{
        color: #E5D3B3 !important;
        text-decoration: none;
        font-weight: 700;
    }}

    /* Sağ Alt Sabit WhatsApp Butonu */
    .floating-wp {{
        position: fixed;
        bottom: 24px;
        right: 24px;
        background-color: #1E9E52;
        color: #FFFFFF !important;
        padding: 12px 22px;
        border-radius: 50px;
        font-weight: 700;
        font-size: 0.94rem;
        text-decoration: none !important;
        box-shadow: 0 8px 22px rgba(30, 158, 82, 0.38);
        z-index: 9999;
        transition: transform 0.2s ease;
    }}
    .floating-wp:hover {{
        transform: scale(1.06);
        background-color: #178242;
    }}
</style>

<a class="floating-wp" href="https://wa.me/{WHATSAPP_NO}?text=Merhaba%20Nida%20Han%C4%B1m%2C%20ya%C5%9Fam%20ko%C3%A7lu%C4%9Fu%20hakk%C4%B1nda%20bilgi%20almak%20istiyorum." target="_blank">
    💬 WhatsApp'tan Yazın
</a>
""", unsafe_allow_html=True)

# --- GÜNÜN KOÇLUK SORULARI HAVUZU ---
KOCLUK_SORULARI = [
    "Bugün ertelediğin tek bir şeyi yapsaydın, akşam yatağa girerken kendini nasıl hissederdin?",
    "Başkalarının beklentilerini bir kenara bıraksan, şu an hayatında neyi farklı yapardın?",
    "Son bir aydır enerjini en çok tüketen şey ne ve buna bugün nasıl küçük bir sınır koyabilirsin?",
    "1 yıl sonraki halin bugünkü sana tek bir tavsiye verseydi, bu ne olurdu?",
    "Korkmasaydın ve başarısızlık ihtimali olmasaydı, ilk atacağın adım ne olurdu?",
    "Hayatında şu an 'evet' dediğin ama aslında 'hayır' demek istediğin ne var?",
    "Kendini en güçlü, en dingin ve en özgün hissettiğin anlarda ne yapıyor oluyorsun?"
]

if "gunun_sorusu" not in st.session_state:
    st.session_state.gunun_sorusu = KOCLUK_SORULARI[0]

# --- SVG YAŞAM ÇARKI GRAFİĞİ ---
def create_wheel_svg(scores: dict) -> str:
    labels = list(scores.keys())
    values = list(scores.values())
    n = len(labels)
    cx, cy, r_max = 195, 195, 125

    circles = ""
    for level in [2, 4, 6, 8, 10]:
        r = r_max * (level / 10)
        circles += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#D8CFC2" stroke-width="1.2" stroke-dasharray="3,3"/>'

    axes = ""
    points = []
    for i, (label, val) in enumerate(zip(labels, values)):
        angle = math.radians(i * (360 / n) - 90)
        x_end = cx + r_max * math.cos(angle)
        y_end = cy + r_max * math.sin(angle)
        axes += f'<line x1="{cx}" y1="{cy}" x2="{x_end}" y2="{y_end}" stroke="#C9BEB0" stroke-width="1.2"/>'

        x_lbl = cx + (r_max + 32) * math.cos(angle)
        y_lbl = cy + (r_max + 26) * math.sin(angle) + 4
        axes += f'<text x="{x_lbl}" y="{y_lbl}" text-anchor="middle" font-size="12" font-weight="700" fill="#1B3028" font-family="Plus Jakarta Sans, sans-serif">{label} ({val})</text>'

        r_val = r_max * (val / 10)
        px = cx + r_val * math.cos(angle)
        py = cy + r_val * math.sin(angle)
        points.append(f"{px},{py}")

    polygon_pts = " ".join(points)
    dots = "".join(
        f'<circle cx="{pt.split(",")[0]}" cy="{pt.split(",")[1]}" r="5" fill="#1B3028" stroke="#FFFFFF" stroke-width="2"/>'
        for pt in points
    )

    return f"""
    <div style="display:flex; justify-content:center; background:#FFFFFF; border:1.5px solid #E2D9CC; border-radius:16px; padding:1rem; box-shadow: 0 6px 16px rgba(0,0,0,0.04);">
        <svg width="390" height="390" viewBox="0 0 390 390">
            {circles}
            {axes}
            <polygon points="{polygon_pts}" fill="rgba(27, 48, 40, 0.25)" stroke="#1B3028" stroke-width="2.8"/>
            {dots}
        </svg>
    </div>
    """

# --- ÜST DUYURU ŞERİDİ ---
st.markdown("""
<div class="top-bar">
    ✨ Yeni Dönem Birebir Koçluk Kontenjanları Açıldı • <strong>İlk 15 Dakikalık Tanışma Görüşmesi Ücretsizdir</strong>
</div>
""", unsafe_allow_html=True)

# --- HERO ALANI ---
col_img, col_intro = st.columns([1, 1.65], gap="large")

with col_img:
    if os.path.exists("nida_kara.jpg"):
        st.image("nida_kara.jpg", use_container_width=True)
    else:
        st.warning("Fotoğrafın görünmesi için resmi proje klasörüne 'nida_kara.jpg' adıyla kaydedin.")

with col_intro:
    st.markdown('<div class="hero-eyebrow">Profesyonel Yaşam & Gelişim Koçu</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-title">Nida Kara ile Hayatınızda Yeni Bir Sayfa Açın</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="hero-quote">
        "Değişim, doğru soruyu sormakla başlar; kalıcı dönüşüm ise net bir adımla."
    </div>
    <div class="hero-text">
        Kariyerinizde, ilişkilerinizde veya iç dünyanızda tıkanıklık hissettiğiniz anlarda yönünüzü 
        yeniden netleştirmeniz için yanınızdayım. Yargıdan uzak, tamamen size özel yapılandırılmış 
        <strong>1'e 1 online ve yüz yüze koçluk seansları</strong> ile potansiyelinizi somut sonuçlara dönüştürüyoruz.
    </div>
    """, unsafe_allow_html=True)

    s1, s2, s3 = st.columns(3)
    with s1:
        st.markdown('<div class="stat-card"><div class="stat-num">1\'e 1</div><div class="stat-label">Kişiye Özel Program</div></div>', unsafe_allow_html=True)
    with s2:
        st.markdown('<div class="stat-card"><div class="stat-num">15 Dk</div><div class="stat-label">Ücretsiz Ön Görüşme</div></div>', unsafe_allow_html=True)
    with s3:
        st.markdown('<div class="stat-card"><div class="stat-num">%100</div><div class="stat-label">Etik Gizlilik İlkesi</div></div>', unsafe_allow_html=True)

# --- GÜVEN ŞERİDİ ---
st.markdown("""
<div class="trust-strip">
    <span>✔ Uluslararası Etik Standartlar</span>
    <span>✔ Online (Zoom / Meet) & Yüz Yüze</span>
    <span>✔ Kişiye Özel Aksiyon Planı</span>
    <span>✔ Seans Arası Destek</span>
</div>
""", unsafe_allow_html=True)

# --- GÜNÜN KOÇLUK SORUSU (İNTERAKTİF KART) ---
col_q_card, col_q_btn = st.columns([3.5, 1], vertical_alignment="center")
with col_q_card:
    st.markdown(f"""
    <div class="daily-card">
        <h4>✨ Günün Farkındalık Sorusu</h4>
        <p>“{st.session_state.gunun_sorusu}”</p>
    </div>
    """, unsafe_allow_html=True)
with col_q_btn:
    if st.button("🔄 Yeni Soru Çek", use_container_width=True):
        yeni = random.choice([q for q in KOCLUK_SORULARI if q != st.session_state.gunun_sorusu])
        st.session_state.gunun_sorusu = yeni
        st.rerun()

st.write("")

# --- ANA NAVİGASYON SEKMELERİ ---
tab_hizmetler, tab_cark, tab_bulucu, tab_paketler, tab_yorumlar, tab_randevu = st.tabs([
    "✨ Hizmetler",
    "🎯 Yaşam Çarkı Testi",
    "🧭 Bana Uygun Program",
    "📦 Paketler",
    "💬 Yorumlar & SSS",
    "📅 Ön Görüşme"
])

# ==========================================
# 1. HİZMETLER & HAKKIMDA
# ==========================================
with tab_hizmetler:
    st.subheader("Çalışma Alanlarımız")
    st.write("İhtiyacınıza göre yapılandırılmış, ölçülebilir hedeflere dayalı profesyonel koçluk programları:")
    st.write("")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class="luxury-card">
            <span class="badge">60 Dakika • Online / Yüz Yüze</span>
            <h3>1. Bireysel Yaşam Koçluğu</h3>
            <p>Hayatında yön arayışında olan, erteleme alışkanlığını kırıp kendi potansiyelini gerçekleştirmek isteyenler için.</p>
            <ul>
                <li>Yaşam çarkı analizi ve temel değerlerin keşfi</li>
                <li>Özgüven, öz-değer ve net karar alma becerileri</li>
                <li>Sürdürülebilir günlük rutinler ve disiplin kurma</li>
                <li>Seans arası uygulanabilir aksiyon ödevleri</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="luxury-card">
            <span class="badge">60 Dakika • Online / Yüz Yüze</span>
            <h3>3. İlişki ve İletişim Koçluğu</h3>
            <p>Aile, partner ve sosyal çevrenizle daha sağlıklı, net ve çatışmadan uzak bağlar kurmak için farkındalık çalışmaları.</p>
            <ul>
                <li>Sağlıklı sınır koyma ve suçluluk duymadan "hayır" diyebilme</li>
                <li>Empatik dinleme ve etkili ifade teknikleri</li>
                <li>Tekrarlayan ilişki döngülerini fark edip dönüştürme</li>
                <li>Duygusal denge ve içsel bağımsızlık</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="luxury-card">
            <span class="badge">60 Dakika • Online / Yüz Yüze</span>
            <h3>2. Kariyer ve Yönetici Koçluğu</h3>
            <p>Kariyerinde sıçrama yapmak, yeni bir yola girmek veya iş-yaşam dengesini korumak isteyen profesyoneller için.</p>
            <ul>
                <li>Güçlü yönler analizi ve stratejik kariyer haritası</li>
                <li>Liderlik, ekip iletişimi ve delegasyon becerileri</li>
                <li>Zaman yönetimi ve tükenmişlik (burnout) önleme</li>
                <li>Kritik görüşmelere ve terfi süreçlerine zihinsel hazırlık</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="luxury-card">
            <span class="badge">50 Dakika • Online</span>
            <h3>4. Stres Yönetimi ve Farkındalık</h3>
            <p>Yoğun tempo altında zihinsel berraklığını korumak, kaygıyı yönetmek ve iç huzuru güçlendirmek isteyenler için.</p>
            <ul>
                <li>Stres tetikleyicilerini tespit etme ve yönetme</li>
                <li>Zihin sakinleştirme ve odaklanma pratikleri</li>
                <li>Zihinsel yorgunluğu azaltan sabah/akşam rutinleri</li>
                <li>Duygusal dayanıklılık geliştirme</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# 2. İNTERAKTİF YAŞAM ÇARKI TESTİ + RAPOR İNDİRME
# ==========================================
with tab_cark:
    st.subheader("🎯 1 Dakikada Kendi Yaşam Çarkınızı Keşfedin")
    st.write("Aşağıdaki 6 yaşam alanını şu anki memnuniyetinize göre **1 (Çok Düşük)** ile **10 (Mükemmel)** arasında puanlayın.")
    st.write("")

    col_sliders, col_chart = st.columns([1.1, 1], gap="large")

    with col_sliders:
        scores = {
            "Kariyer": st.slider("💼 Kariyer & İş Tatmini", 1, 10, 6),
            "İlişkiler": st.slider("❤️ İlişkiler & Aile", 1, 10, 7),
            "Sağlık": st.slider("🌿 Sağlık & Enerji", 1, 10, 5),
            "Finans": st.slider("💰 Finansal Denge", 1, 10, 6),
            "Gelişim": st.slider("📚 Kişisel Gelişim", 1, 10, 7),
            "Huzur": st.slider("🧘 İç Huzur & Denge", 1, 10, 5),
        }

        en_dusuk_alan = min(scores, key=scores.get)
        en_yuksek_alan = max(scores, key=scores.get)
        ortalama = sum(scores.values()) / len(scores)

        st.markdown(f"""
        <div class="step-box" style="margin-top: 1rem;">
            <strong>📊 Anlık Analiziniz (Ortalama: {ortalama:.1f} / 10)</strong><br><br>
            • En güçlü alanınız: <strong>{en_yuksek_alan} ({scores[en_yuksek_alan]}/10)</strong><br>
            • İlk odaklanmamız gereken alan: <strong>{en_dusuk_alan} ({scores[en_dusuk_alan]}/10)</strong><br><br>
            <em>Bu sonucu Nida Hanım ile ücretsiz 15 dakikalık ön görüşmede birlikte değerlendirebilirsiniz.</em>
        </div>
        """, unsafe_allow_html=True)

        rapor_metni = (
            "NİDA KARA YAŞAM KOÇLUĞU - YAŞAM ÇARKI ÖZET RAPORU\n"
            "=================================================\n"
            + "\n".join([f"- {k}: {v}/10" for k, v in scores.items()])
            + f"\n\nOrtalama Puan: {ortalama:.1f}/10"
            + f"\nEn Güçlü Alan: {en_yuksek_alan} ({scores[en_yuksek_alan]}/10)"
            + f"\nÖncelikli Gelişim Alanı: {en_dusuk_alan} ({scores[en_dusuk_alan]}/10)\n"
            + f"\nİletişim: https://wa.me/{WHATSAPP_NO}"
        )

        b1, b2 = st.columns(2)
        with b1:
            cark_mesaj = urllib.parse.quote(
                f"Merhaba Nida Hanım, Yaşam Çarkı testini yaptım.\n"
                f"Ortalama Puanım: {ortalama:.1f}/10\n"
                f"Odaklanmak istediğim alan: {en_dusuk_alan} ({scores[en_dusuk_alan]}/10)\n"
                f"Ücretsiz ön görüşme talep ediyorum."
            )
            st.link_button("📲 WhatsApp'tan Gönder", f"https://wa.me/{WHATSAPP_NO}?text={cark_mesaj}", use_container_width=True)
        with b2:
            st.download_button("📥 Raporumu İndir (.txt)", rapor_metni, file_name="yasam_carki_raporum.txt", use_container_width=True)

    with col_chart:
        st.markdown(create_wheel_svg(scores), unsafe_allow_html=True)

# ==========================================
# 3. BANA UYGUN PROGRAM BULUCU (YENİ!)
# ==========================================
with tab_bulucu:
    st.subheader("🧭 3 Soruda Size En Uygun Koçluk Programını Bulun")
    st.write("Aşağıdaki soruları yanıtlayın, ihtiyacınıza en uygun çalışma planını anında çıkaralım.")
    st.write("")

    q1 = st.radio(
        "1. Şu an hayatınızda en çok netlik kazanmak istediğiniz alan hangisi?",
        ["Genel yaşam yönü, özgüven ve alışkanlıklar", "Kariyer, iş değişikliği veya yöneticilik", "İlişkiler, sınır koyma ve iletişim", "Yoğun stres, kaygı ve zihinsel yorgunluk"]
    )
    q2 = st.radio(
        "2. Nasıl bir destek temposu arıyorsunuz?",
        ["Tek bir konuda hızlı netlik ve yol haritası (1 Seans)", "1 ay boyunca düzenli takip ve alışkanlık kazanma (4 Seans)", "Hayatımda köklü ve kalıcı bir dönüşüm (8 Seans)"]
    )
    q3 = st.radio(
        "3. Görüşmeleri nasıl yapmayı tercih edersiniz?",
        ["Online (Zoom / Google Meet)", "Yüz Yüze"]
    )

    hizmet_map = {
        "Genel yaşam yönü, özgüven ve alışkanlıklar": "Bireysel Yaşam Koçluğu",
        "Kariyer, iş değişikliği veya yöneticilik": "Kariyer ve Yönetici Koçluğu",
        "İlişkiler, sınır koyma ve iletişim": "İlişki ve İletişim Koçluğu",
        "Yoğun stres, kaygı ve zihinsel yorgunluk": "Stres Yönetimi ve Farkındalık"
    }
    paket_map = {
        "Tek bir konuda hızlı netlik ve yol haritası (1 Seans)": "Tekil Keşif Seansı",
        "1 ay boyunca düzenli takip ve alışkanlık kazanma (4 Seans)": "Odak ve Denge Paketi (4 Hafta)",
        "Hayatımda köklü ve kalıcı bir dönüşüm (8 Seans)": "Tam Dönüşüm Programı (8 Hafta)"
    }

    onerilen_hizmet = hizmet_map[q1]
    onerilen_paket = paket_map[q2]

    st.markdown(f"""
    <div class="luxury-card featured-card" style="margin-top: 1.2rem;">
        <span class="badge-dark">🎯 Size Özel Önerimiz</span>
        <h3>{onerilen_hizmet} — {onerilen_paket}</h3>
        <p><strong>Görüşme Formatı:</strong> {q3}</p>
        <p>Seçimlerinize göre bu program, mevcut tıkanıklığınızı hızlıca açmanız ve somut adımlarla ilerlemeniz için en ideal başlangıçtır.</p>
    </div>
    """, unsafe_allow_html=True)

    bulucu_wp = urllib.parse.quote(
        f"Merhaba Nida Hanım, sitenizdeki program bulucu testini tamamladım.\n"
        f"Önerilen Program: {onerilen_hizmet} - {onerilen_paket} ({q3})\n"
        f"Ücretsiz 15 dakikalık ön görüşme planlayabilir miyiz?"
    )
    st.link_button("📲 Bu Program İçin Ücretsiz Ön Görüşme Al", f"https://wa.me/{WHATSAPP_NO}?text={bulucu_wp}", use_container_width=True)

# ==========================================
# 4. KOÇLUK PAKETLERİ
# ==========================================
with tab_paketler:
    st.subheader("Program ve Paket Seçenekleri")
    st.write("Kalıcı dönüşüm için düzenli seans takibi önerilir. Tüm paketlerde seans arası ödev ve mesaj desteği dahildir.")
    st.write("")

    p1, p2, p3 = st.columns(3)

    with p1:
        st.markdown("""
        <div class="luxury-card">
            <span class="badge">Başlangıç</span>
            <h3>Tekil Keşif Seansı</h3>
            <p>Belirli bir konuda hızlı netlik kazanmak veya süreci deneyimlemek isteyenler için ideal.</p>
            <ul>
                <li>1 adet 60 dk birebir seans</li>
                <li>Mevcut durum & farkındalık analizi</li>
                <li>Kişiye özel aksiyon özeti</li>
            </ul>
            <p><strong>Süre:</strong> 1 Seans</p>
        </div>
        """, unsafe_allow_html=True)

    with p2:
        st.markdown("""
        <div class="luxury-card featured-card">
            <span class="badge-dark">⭐ En Çok Tercih Edilen</span>
            <h3>Odak ve Denge Paketi</h3>
            <p>Belirlenen ana hedefe ulaşmak ve yeni alışkanlıkları kalıcı hale getirmek için 1 aylık yoğun program.</p>
            <ul>
                <li>4 adet 60 dk birebir seans (Haftada 1)</li>
                <li>Detaylı hedef haritası</li>
                <li>Haftalık ödev ve ilerleme takibi</li>
                <li>Seans arası WhatsApp desteği</li>
            </ul>
            <p><strong>Süre:</strong> 4 Hafta</p>
        </div>
        """, unsafe_allow_html=True)

    with p3:
        st.markdown("""
        <div class="luxury-card">
            <span class="badge">Kapsamlı Dönüşüm</span>
            <h3>Tam Dönüşüm Programı</h3>
            <p>Kariyer, ilişki ve yaşam dengesinde köklü ve sürdürülebilir değişim hedefleyenler için.</p>
            <ul>
                <li>8 adet 60 dk birebir seans (2 Ay)</li>
                <li>Kapsamlı yaşam çarkı & değer analizi</li>
                <li>Ara değerlendirme ve gelişim raporu</li>
                <li>Öncelikli randevu planlama</li>
            </ul>
            <p><strong>Süre:</strong> 8 Hafta</p>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# 5. DANIŞAN YORUMLARI & SSS
# ==========================================
with tab_yorumlar:
    st.subheader("Danışan Deneyimleri")
    y1, y2, y3 = st.columns(3)

    with y1:
        st.markdown("""
        <div class="testimonial-card">
            <div class="testimonial-text">"Kariyer değişikliği konusunda aylardır karar veremiyordum. Nida Hanım ile yaptığımız 4 seans sonunda hem korkularımı aştım hem de net bir yol haritasıyla yeni işime geçtim."</div>
            <div class="testimonial-author">— Elif Y. • Kariyer Koçluğu</div>
        </div>
        """, unsafe_allow_html=True)

    with y2:
        st.markdown("""
        <div class="testimonial-card">
            <div class="testimonial-text">"Sınır koymakta çok zorlanıyordum ve sürekli tükenmiş hissediyordum. Seanslardaki samimi ve yargısız yaklaşımı sayesinde hayatımda ilk kez kendime alan açabildim."</div>
            <div class="testimonial-author">— Mehmet K. • Bireysel Yaşam Koçluğu</div>
        </div>
        """, unsafe_allow_html=True)

    with y3:
        st.markdown("""
        <div class="testimonial-card">
            <div class="testimonial-text">"Her seans sonrası verilen küçük ama etkili ödevler günlük rutinimi tamamen değiştirdi. Erteleme alışkanlığımdan kurtuldum, enerjim geri geldi."</div>
            <div class="testimonial-author">— Zeynep A. • Odak ve Denge Paketi</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    st.subheader("Sıkça Sorulan Sorular")

    with st.expander("Yaşam koçluğu ile psikoterapi arasındaki fark nedir?"):
        st.write("Yaşam koçluğu klinik bir tedavi veya terapi değildir. Geçmiş travmaları tedavi etmek yerine, bugünkü durumunuza odaklanarak geleceğe yönelik net hedefler belirlemenize ve harekete geçmenize rehberlik eder.")
    with st.expander("Seanslar nasıl gerçekleşiyor?"):
        st.write("Seanslarımız Zoom / Google Meet üzerinden online olarak veya randevu ile yüz yüze gerçekleştirilmektedir.")
    with st.expander("Görüşmeler gizli tutuluyor mu?"):
        st.write("Evet. Tüm seans içerikleri, paylaşılan bilgiler ve kişisel notlar etik kurallar çerçevesinde %100 gizlilikle korunur.")

# ==========================================
# 6. ÜCRETSİZ ÖN GÖRÜŞME FORMU
# ==========================================
with tab_randevu:
    st.subheader("Ücretsiz 15 Dakikalık Ön Görüşme Talep Edin")
    st.write("Formu doldurun; talebiniz tek tıkla doğrudan WhatsApp üzerinden Nida Hanım'a iletilsin.")

    with st.form("randevu_talep_formu"):
        col_a, col_b = st.columns(2)
        with col_a:
            ad_soyad = st.text_input("Adınız Soyadınız *", placeholder="Örn: Ayşe Yılmaz")
            telefon = st.text_input("Telefon Numaranız *", placeholder="Örn: 05XX XXX XX XX")
        with col_b:
            hizmet = st.selectbox("İlgilendiğiniz Hizmet", [
                "Bireysel Yaşam Koçluğu",
                "Kariyer ve Yönetici Koçluğu",
                "İlişki ve İletişim Koçluğu",
                "Stres Yönetimi ve Farkındalık",
                "Odak ve Denge Paketi (4 Seans)",
                "Tam Dönüşüm Programı (8 Seans)"
            ])
            tercih = st.selectbox("Görüşme Tercihi", ["Online (Zoom / Meet)", "Yüz Yüze"])
        
        mesaj = st.text_area("Kısaca bahsetmek istediğiniz konu veya uygun olduğunuz saatler", placeholder="Örn: Hafta içi akşam 19:00 sonrası uygunum...")
        gonder = st.form_submit_button("Ön Görüşme Talebi Hazırla", use_container_width=True)

        if gonder:
            if not ad_soyad or not telefon:
                st.error("Lütfen Ad Soyad ve Telefon alanlarını doldurun.")
            else:
                st.success(f"Teşekkürler {ad_soyad}! Talebiniz hazırlandı, aşağıdaki butona tıklayarak hemen iletebilirsiniz.")
                wp_metin = urllib.parse.quote(
                    f"Merhaba Nida Hanım, ücretsiz ön görüşme talep ediyorum.\n"
                    f"Ad Soyad: {ad_soyad}\n"
                    f"Telefon: {telefon}\n"
                    f"Hizmet: {hizmet} ({tercih})\n"
                    f"Not: {mesaj}"
                )
                st.link_button("📲 WhatsApp ile Hemen Gönder", f"https://wa.me/{WHATSAPP_NO}?text={wp_metin}", use_container_width=True)

# --- ALT BİLGİ (FOOTER) ---
st.markdown(f"""
<div class="custom-footer">
    <h3 style="margin-top:0;">🌿 Nida Kara | Yaşam Koçluğu</h3>
    <p style="margin-bottom:0.6rem;">{SEHIR}</p>
    <p>
        📧 <a href="mailto:{EMAIL_ADRES}">{EMAIL_ADRES}</a> &nbsp;|&nbsp;
        📸 <a href="https://instagram.com/{INSTAGRAM_HANDLE}" target="_blank">@{INSTAGRAM_HANDLE}</a> &nbsp;|&nbsp;
        💬 <a href="https://wa.me/{WHATSAPP_NO}" target="_blank">WhatsApp İletişim</a>
    </p>
    <p style="font-size:0.82rem; opacity:0.85; margin-top:1rem;">© 2026 Nida Kara Yaşam Koçluğu. Tüm hakları saklıdır.</p>
</div>
""", unsafe_allow_html=True)