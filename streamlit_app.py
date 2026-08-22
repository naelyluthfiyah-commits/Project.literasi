import streamlit as st

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="JEJAK RASA — Antologi Puisi",
    page_icon="📖",
    layout="centered"
)

# 2. Styling CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,400;1,600&display=swap');

    :root {
        --text-title: #3A3330;
        --text-sub: #7A6F6D;
        --bg-card: #FAF7F2;
        --border-card: #E8E2D5;
    }

    @media (prefers-color-scheme: dark) {
        :root {
            --text-title: #F1EFEA;
            --text-sub: #B8ADA9;
            --bg-card: #22252A;
            --border-card: #363B42;
        }
    }

    /* Paksa tombol navigasi bawah tetap 1 baris berjejer di Layar HP */
    div[data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        align-items: center !important;
        justify-content: space-between !important;
        gap: 0.5rem !important;
    }
    div[data-testid="stHorizontalBlock"] > div {
        flex: 1 1 0px !important;
        min-width: 0 !important;
    }

    /* Custom Styling Tombol Utama */
    div.stButton > button {
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        padding: 0.75rem 1.5rem !important;
        border-radius: 8px !important;
    }

    /* Typography Cover */
    .cover-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: 3.8rem;
        font-weight: 700;
        text-align: center;
        color: var(--text-title);
        letter-spacing: 4px;
        margin-bottom: 0.5rem;
        line-height: 1.1;
    }
    
    .cover-subtitle {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.25rem;
        font-style: italic;
        text-align: center;
        color: var(--text-sub);
        margin-bottom: 2.5rem;
        white-space: nowrap;
        letter-spacing: 0.5px;
    }

    /* Typography Umum */
    .main-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: 2.8rem;
        font-weight: 700;
        text-align: center;
        color: var(--text-title);
        letter-spacing: 3px;
        margin-bottom: 0.2rem;
    }

    .sub-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.1rem;
        font-style: italic;
        text-align: center;
        color: var(--text-sub);
        margin-bottom: 1.8rem;
    }

    .act-header {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.8rem;
        font-weight: 700;
        text-align: center;
        color: var(--text-title);
        margin-top: 1rem;
        margin-bottom: 0.2rem;
        letter-spacing: 1px;
    }

    .act-desc {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.1rem;
        font-style: italic;
        text-align: center;
        color: var(--text-sub);
        margin-bottom: 2rem;
    }

    .poem-card {
        background-color: var(--bg-card);
        border: 1px solid var(--border-card);
        border-radius: 12px;
        padding: 1.8rem;
        margin-bottom: 2rem;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03);
    }

    .poem-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.5rem;
        font-weight: 700;
        text-align: center;
        color: var(--text-title);
        margin-bottom: 1.2rem;
    }

    .poem-body {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.2rem;
        line-height: 1.8;
        text-align: left;
        white-space: pre-line;
        color: var(--text-title);
    }

    .intro-card {
        background-color: var(--bg-card);
        border-left: 3px solid var(--text-sub);
        padding: 1.5rem;
        border-radius: 6px;
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.2rem;
        line-height: 1.8;
        color: var(--text-title);
    }
    </style>
""", unsafe_allow_html=True)

# 3. Manajemen State Slide
if "slide" not in st.session_state:
    st.session_state.slide = 1

def go_next():
    st.session_state.slide += 1

def go_prev():
    st.session_state.slide -= 1

def go_home():
    st.session_state.slide = 1

# 4. Data 12 Puisi
BABAK_DATA = {
    1: {
        "title": "BABAK I: AWAL & KEKAGUMAN",
        "desc": "Tentang benih ketertarikan, mengagumi dari jauh, dan rasa penasaran.",
        "poems": [
            {
                "title": "Bertemu",
                "content": """Menyapa di balik dinding berjajar
Tersenyum bila kau menyapa
Semangat ketika pulang belajar
Menunggu hingga esok tiba

Tak banyak aku tahu tentangmu
Tak selalu kudengar suaramu
Namun sering ku melihatmu
Cukup misterius agaknya dirimu

Aku suka bagaimana
Tutur katamu berucap
Membawa hangat di dada
Dalam hening yang terendap"""
            },
            {
                "title": "Dia",
                "content": """Angin berembus menembus tubuhnya
Melewati juntaian rambutnya
Membuatnya tampak sempurna

Rambutnya berkibar
Auranya terpancar
Membuat hati berdebar

Bicara lantang
Selalu menentang
Tak pernah seimbang
Antara hati dan kata yang terbentang

Namun dialah sosok paling bijaksana
Memberi harapan sederhana
Tentang impian yang nyata"""
            },
            {
                "title": "Mengenalmu",
                "content": """Aku mengenalmu
Tapi tak memahamimu
Setiap hari kita bertemu
Namun jarang sekali mendengarmu

Saling belajar tentang kehidupan
Untuk meraih sebuah impian
Bertekad untuk menggapai masa depan
Walau akhirnya berpasrah pada keadaan"""
            }
        ]
    },
    2: {
        "title": "BABAK II: HARAPAN & PENGIKAT RASA",
        "desc": "Dinamika perasaan yang makin dalam, doa, dan dilema batas hubungan.",
        "poems": [
            {
                "title": "Menunggu",
                "content": """Kalimat itu datang menyerbu
Entah apa jawabku padamu
Kucari kata yang tak melukai hatimu
Bahwa aku masih ingin bersamamu
Tanpa terikat status tertentu

Angin pun ikut gelisah
Membawa bisikan tentang harapan
Kau ingin lebih dari sekadar sahabat
Namun aku ragu, apakah kita mengarah
Pada ikatan yang lebih dekat

"Aku mencintaimu dengan sederhana,"
Begitulah kata Pak Sapardi.
Namun nyatanya dalam benakku,
Aku mencintaimu dengan ugal-ugalan,
Sebab mengagumimu tak butuh aturan.

Tak pantas rasanya jika aku menyatakan duluan
Maka sabar, kutunggu sebuah kepastian
Hingga perlahan hatimu kululuhkan
Dan kau menyadari sebuah ketulusan

Sebab ini bukan tentang perlombaan
Bukan pula sebuah kompetisi
Aku hanya ingin perlahan
Membuatmu merasa nyaman
Saat aku berada di sisi"""
            },
            {
                "title": "Dua Puluh Tahun",
                "content": """Selamat atas bertambahnya usia,
Atas perjalanan yang terus menuntunmu
Menjadi manusia.

Semoga di setiap langkah yang kau pilih
Selalu ada kebaikan menyertaimu.
Dan di setiap kemungkinan yang datang,
Semoga semesta mempertemukanmu
Dengan hal-hal yang pantas kau perjuangkan.

Aku berharap
Kita tetap dipertemukan
Dalam takdir yang Tuhan siapkan.
Meski tak seorang pun tahu
Ke mana langkah akan membawamu.

Harapmu akan selalu kuamini.
Langkahmu akan selalu kudoakan.
Saat anganmu hanya sekadar mimpi,
Semoga kau tak pernah kehilangan
Alasan untuk melangkah.

Selamat menjadi manusia berusia dua puluh.
Semoga semakin utuh,
Semakin berserah kepada-Nya karena butuh,
Bukan hanya ketika rapuh,
Lalu memilih mengeluh."""
            },
            {
                "title": "Kapan Pulang?",
                "content": """Bertanya setiap pekan:
"Kapan pulang?"
Kujawab minggu depan

Siklus yang selalu terjadi
Hingga aku jenuh sendiri
Agaknya sedikit melelahkan
Menjawab pertanyaan membosankan

Haruskah kujawab seperti biasa?
Namun kutakut menyakiti hatinya
Terima kasih atas perhatiannya
Selalu kuterima dengan manisnya

Akan selalu kuingat
Bagaimana rasanya
Kau memperhatikanku
Hingga kurasa itu sebuah kewajiban—
Pertanyaan darimu setiap pekannya."""
            }
        ]
    },
    3: {
        "title": "BABAK III: KERETAKAN & PERUBAHAN SIKAP",
        "desc": "Keheningan yang membingungkan, jarak yang merenggang, dan tanya tanpa jawab.",
        "poems": [
            {
                "title": "Potret",
                "content": """Suara teredam
Bak kulit legam
Mata yang temaram
Menghapus muram
Dalam silam

Tak banyak salam
Namun selalu tajam
Diammu terpendam
Tak mudah padam
Ketika malam"""
            },
            {
                "title": "Sikapmu",
                "content": """Aku tak tahu salahku
Kau selalu menghindar saat bertemu
Begitu dingin sikapmu
Membuatku tenggelam dalam ragu

Diammu membuat cemas
Gayamu selalu membekas
Pesanku tak pernah kau balas
Meninggalkan tanya yang kian jelas

Bagaikan patung yang berjalan
Hanya lirikan mata kau mainkan
Tanpa sepatah kata kau ucapkan
Membiarkan hening menjadi jawaban"""
            },
            {
                "title": "Berubah",
                "content": """Sifatmu mulai berubah
Tak lagi seperti semula
Kurasa kian membeku dan resah
Menyisa tanya tanpa suara

Hanya itu dalam pikirku
Selalu terbayang dalam benakku
Apa yang terjadi pada dirimu
Hingga kau memilih menutup diri
Dari semua yang ada di sisi

Kian acuh sikapmu
Bahkan pada sahabatmu
Kau enggan berbagi cerita
Membiarkan kami menerka-nerka

Di balik diam yang kau pilih,
Semoga kau paham arah yang kau tuju."""
            }
        ]
    },
    4: {
        "title": "BABAK IV: PELEPASAN & KEIKHLASAN",
        "desc": "Puncak perjalanan rasa: Belajar berdamai, memaafkan, dan mengikhlaskan.",
        "poems": [
            {
                "title": "Melepaskan",
                "content": """Selamat menikmati langit griya
Sebelum melaju ke kota hujan
Semoga kembali dengan kabar bahagia
Selepas menjalani pendidikan

Berbahagialah kamu selalu
Walau aku harus merantau
Jagalah ragamu
Sisakan ruang untuk mendoakanku

Kita bertemu kembali
Dengan glorianya masing-masing
Tetap menjadi diri sendiri
Meski nantinya berujung asing"""
            },
            {
                "title": "Singgah dan Pergi",
                "content": """Kau tak pernah berisik
Walau dunia kian memekik
Selalu tenang dalam diam
Menyimpan duka yang terpendam

Lambat laun aku menyadari
Kau yang selalu meneliti
Bahwa kau benar-benar peduli
Meski tak sempurna diri ini

Dulu kau memilih bersama
Memberi nyaman di dalam jiwa
Namun kini kau memilih pergi
Membiarkan kita tak berdua lagi

Bahagia pernah berada di dekapmu
Terima kasih atas segala waktu
Yang pernah singgah
Sebelum akhirnya kau melangkah"""
            },
            {
                "title": "Nihil",
                "content": """Nihil rasanya
Atas segala usahaku selama ini.
Aku membiarkanmu
Terlena dalam zona nyaman
Bernama pertemanan.

Kau mengira
Kita hanya sebatas teman,
Sementara aku
Menyimpan arti yang berbeda.

Menyesal
Atas segala yang tak pernah terucap.
Namun terima kasih,
Karena telah memberiku jawaban
Atas perasaan
Yang lama kusimpan.

Semoga tumbuh cinta yang besar
Untuk seseorang
Yang benar-benar kau dambakan.
Sebagian besar luka
Telah kumaafkan.
Semoga tumbuh kelapangan hati
Untuk menerima
Segala yang tak lagi bisa kupaksakan.

Kini aku pamit
Dari rasa yang pernah menetap.
Semoga hidupmu
Selalu dipenuhi bahagia.

Dan terima kasih,
Karena pernah menjadi
Tempat paling nyaman
Bagi hatiku."""
            }
        ]
    }
}

# 5. Navigasi Sidebar Berhirarki dengan Karakter Em-Space (\u2003) untuk Indentasi
INDENT = "\u2003\u2003"  # Menghasilkan jarak indentasi lebar yang tidak di-collapse HTML

st.sidebar.title("📖 Navigasi Halaman")

nav_options = [
    "Cover Utama",
    "Kata Pengantar",
    "Babak I",
    f"{INDENT}• Bertemu",
    f"{INDENT}• Dia",
    f"{INDENT}• Mengenalmu",
    "Babak II",
    f"{INDENT}• Menunggu",
    f"{INDENT}• Dua Puluh Tahun",
    f"{INDENT}• Kapan Pulang?",
    "Babak III",
    f"{INDENT}• Potret",
    f"{INDENT}• Sikapmu",
    f"{INDENT}• Berubah",
    "Babak IV",
    f"{INDENT}• Melepaskan",
    f"{INDENT}• Singgah dan Pergi",
    f"{INDENT}• Nihil",
    "Epilog"
]

nav_to_slide = {
    "Cover Utama": 1,
    "Kata Pengantar": 2,
    "Babak I": 3,
    f"{INDENT}• Bertemu": 3,
    f"{INDENT}• Dia": 3,
    f"{INDENT}• Mengenalmu": 3,
    "Babak II": 4,
    f"{INDENT}• Menunggu": 4,
    f"{INDENT}• Dua Puluh Tahun": 4,
    f"{INDENT}• Kapan Pulang?": 4,
    "Babak III": 5,
    f"{INDENT}• Potret": 5,
    f"{INDENT}• Sikapmu": 5,
    f"{INDENT}• Berubah": 5,
    "Babak IV": 6,
    f"{INDENT}• Melepaskan": 6,
    f"{INDENT}• Singgah dan Pergi": 6,
    f"{INDENT}• Nihil": 6,
    "Epilog": 7
}

slide_to_default_index = {
    1: 0,
    2: 1,
    3: 2,
    4: 6,
    5: 10,
    6: 14,
    7: 18
}

current_default_index = slide_to_default_index.get(st.session_state.slide, 0)

selected_nav = st.sidebar.radio("Lompat ke:", nav_options, index=current_default_index)
target_slide = nav_to_slide[selected_nav]

if target_slide != st.session_state.slide:
    st.session_state.slide = target_slide
    st.rerun()

# ---------------------------------------------------------
# RENDER SLIDE UTAMA
# ---------------------------------------------------------

# SLIDE 1: COVER
if st.session_state.slide == 1:
    st.write("<br><br>", unsafe_allow_html=True)
    st.markdown("<div class='cover-title'>JEJAK RASA</div>", unsafe_allow_html=True)
    st.markdown("<div class='cover-subtitle'>Perjalanan Mencari Cinta dalam 4 Babak</div>", unsafe_allow_html=True)
    st.write("<br>", unsafe_allow_html=True)
    
    st.button("Mulai Perjalanan", on_click=go_next, use_container_width=True, type="primary")

# SLIDE 2: KATA PENGANTAR
elif st.session_state.slide == 2:
    st.markdown("<div class='main-title'>JEJAK RASA</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub-title'>Kata Pengantar</div>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='intro-card'>
    <b>Selamat Datang, Reader.</b><br><br>
    <i>"Setiap perjalanan selalu meninggalkan jejak rasa—tentang mengagumi dari jauh, jeda yang membingungkan, hingga keputusan untuk mengikhlaskan."</i><br><br>
    Kumpulan puisi ini adalah catatan ringkas tentang bagaimana kita bertumbuh, merawat rindu, dan belajar berdamai dengan keadaan. Terbagi dalam 4 babak perjalanan rasa, semoga ada bait yang mampu mewakili apa yang sedang atau pernah hatimu rasakan.
    </div>
    """, unsafe_allow_html=True)

# SLIDE 3 - 6: BABAK 1 SAMPAI 4
elif 3 <= st.session_state.slide <= 6:
    act_num = st.session_state.slide - 2
    act_data = BABAK_DATA[act_num]
    
    st.markdown(f"<div class='act-header'>{act_data['title']}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='act-desc'>{act_data['desc']}</div>", unsafe_allow_html=True)
    
    for poem in act_data["poems"]:
        st.markdown(f"""
        <div class='poem-card'>
            <div class='poem-title'>{poem['title']}</div>
            <div class='poem-body'>{poem['content']}</div>
        </div>
        """, unsafe_allow_html=True)

# SLIDE 7: EPILOG
elif st.session_state.slide == 7:
    st.markdown("<div class='main-title'>EPILOG</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub-title'>Terima Kasih Telah Membaca</div>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='intro-card' style='text-align: center;'>
    Terima kasih sudah menemani perjalanan rasa ini hingga akhir.<br><br>
    Setiap luka punya caranya sendiri untuk sembuh, dan setiap keikhlasan selalu menyisa ruang untuk tumbuh. Sampai jumpa di jejak-jejak cerita berikutnya.
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# NAVIGASI BOTTOM BAR (SEJAJAR HORIZONTAL)
# ---------------------------------------------------------
if st.session_state.slide > 1:
    st.divider()
    b_col1, b_col2, b_col3 = st.columns([1, 1, 1])
    
    with b_col1:
        st.button("←", on_click=go_prev, use_container_width=True)
    with b_col2:
        st.button("🏠", on_click=go_home, use_container_width=True)
    with b_col3:
        if st.session_state.slide < 7:
            st.button("→", on_click=go_next, use_container_width=True)
