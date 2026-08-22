import streamlit as st

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="JEJAK RASA — Antologi Puisi",
    page_icon="📖",
    layout="centered"
)

# 2. Styling CSS (Pastel Light & Dark Mode + Hirarki Font & Alignment)
st.markdown("""
    <style>
    /* Variabel Warna Pastel */
    :root {
        --bg-card-light: #FAF7F2;
        --border-light: #E8E2D5;
        --text-main-light: #3D3A36;
        --accent-light: #8B7E74;
    }

    @media (prefers-color-scheme: dark) {
        :root {
            --bg-card-light: #2A2D32;
            --border-light: #3F444C;
            --text-main-light: #E2E8F0;
            --accent-light: #CBD5E1;
        }
    }

    /* Hirarki Ukuran & Alignment Font */
    .main-title {
        font-family: 'Georgia', serif;
        font-size: 2.3rem;
        font-weight: 700;
        text-align: center;
        color: var(--text-main-light);
        margin-bottom: 0.2rem;
    }
    
    .sub-title {
        font-family: 'Georgia', serif;
        font-size: 1.4rem;
        font-style: italic;
        text-align: center;
        color: var(--accent-light);
        margin-bottom: 1.5rem;
    }

    .act-header {
        font-family: 'Georgia', serif;
        font-size: 1.6rem;
        font-weight: 600;
        text-align: center;
        color: var(--text-main-light);
        margin-top: 1rem;
        margin-bottom: 0.5rem;
        padding-bottom: 0.5rem;
        border-bottom: 1px solid var(--border-light);
    }

    .poem-card {
        background-color: var(--bg-card-light);
        border: 1px solid var(--border-light);
        border-radius: 12px;
        padding: 1.8rem;
        margin-bottom: 2rem;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03);
    }

    .poem-title {
        font-family: 'Georgia', serif;
        font-size: 1.3rem;
        font-weight: 600;
        text-align: center;
        color: var(--text-main-light);
        margin-bottom: 1.2rem;
    }

    .poem-body {
        font-family: 'Georgia', serif;
        font-size: 1.05rem;
        line-height: 1.8;
        text-align: left;
        white-space: pre-line;
        color: var(--text-main-light);
    }

    .intro-card {
        background-color: var(--bg-card-light);
        border-left: 4px solid var(--accent-light);
        padding: 1.5rem;
        border-radius: 6px;
        font-family: 'Georgia', serif;
        line-height: 1.8;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Manajemen Navigasi Slide
if "slide" not in st.session_state:
    st.session_state.slide = 1

def go_next():
    st.session_state.slide += 1

def go_prev():
    st.session_state.slide -= 1

def go_home():
    st.session_state.slide = 1

# 4. Data 12 Puisi Terbagi dalam 4 Babak
BABAK_DATA = {
    1: {
        "title": "BABAK I: AWAL & KEKAGUMAN",
        "desc": "Tentang benih ketertarikan, mengagumi dari kejauhan, dan rasa penasaran yang mulai tumbuh.",
        "poems": [
            {
                "title": "1. Bertemu",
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
                "title": "2. Dia",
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
                "title": "3. Mengenalmu",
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
        "desc": "Dinamika perasaan yang makin dalam, doa pendewasaan, dan dilema batas hubungan.",
        "poems": [
            {
                "title": "4. Menunggu",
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
                "title": "5. Dua Puluh Tahun",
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
                "title": "6. Kapan Pulang?",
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
        "desc": "Keheningan yang membingungkan, jarak yang merenggang, dan tanya yang tak pernah terjawab.",
        "poems": [
            {
                "title": "7. Potret",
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
                "title": "8. Sikapmu",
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
                "title": "9. Berubah",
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
        "desc": "Puncak perjalanan rasa: Belajar berdamai, memaafkan luka, dan pamit dari rasa yang pernah menetap.",
        "poems": [
            {
                "title": "10. Melepaskan",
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
                "title": "11. Singgah dan Pergi",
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
                "title": "12. Nihil",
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

# ---------------------------------------------------------
# TAMPILAN SLIDE
# ---------------------------------------------------------

# SLIDE 1: LANDING PAGE
if st.session_state.slide == 1:
    st.write("<br><br>", unsafe_allow_html=True)
    st.markdown("<div class='main-title'>JEJAK RASA</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub-title'>Perjalanan Mencari Cinta dalam 4 Babak</div>", unsafe_allow_html=True)
    st.write("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.button("Mulai Perjalanan →", on_click=go_next, use_container_width=True, type="primary")

# SLIDE 2: PROLOG & PENULIS
elif st.session_state.slide == 2:
    st.markdown("<div class='main-title'>JEJAK RASA</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub-title'>Kata Pengantar & Profil Penulis</div>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='intro-card'>
    <b>Selamat Datang, Reader.</b><br><br>
    <i>"Setiap perjalanan selalu meninggalkan jejak rasa—tentang mengagumi dari jauh, jeda yang membingungkan, hingga keputusan untuk mengikhlaskan."</i><br><br>
    Kumpulan puisi ini adalah catatan ringkas tentang bagaimana kita bertumbuh, merawat rindu, dan belajar berdamai dengan keadaan. Terbagi dalam 4 babak perjalanan rasa, semoga ada bait yang mampu mewakili apa yang sedang atau pernah hatimu rasakan.
    <br><br>
    <b>Salam hangat,</b><br>
    <i>Naely Luthfiyah</i>
    </div>
    """, unsafe_allow_html=True)

# SLIDE 3 - 6: BABAK 1 SAMPAI 4
elif 3 <= st.session_state.slide <= 6:
    act_num = st.session_state.slide - 2
    act_data = BABAK_DATA[act_num]
    
    st.markdown(f"<div class='act-header'>{act_data['title']}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='sub-title' style='font-size:0.95rem;'>{act_data['desc']}</div>", unsafe_allow_html=True)
    st.write("")
    
    for poem in act_data["poems"]:
        st.markdown(f"""
        <div class='poem-card'>
            <div class='poem-title'>{poem['title']}</div>
            <div class='poem-body'>{poem['content']}</div>
        </div>
        """, unsafe_allow_html=True)

# SLIDE 7: EPILOG & INTERAKSI
elif st.session_state.slide == 7:
    st.markdown("<div class='main-title'>EPILOG</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub-title'>Terima Kasih Telah Membaca</div>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='intro-card' style='text-align: center;'>
    Terima kasih sudah menemani perjalanan rasa ini hingga akhir.<br>
    Setiap luka punya caranya sendiri untuk sembuh, dan setiap keikhlasan selalu menyisa ruang untuk tumbuh.
    </div>
    """, unsafe_allow_html=True)
    
    st.write("<br>", unsafe_allow_html=True)
    st.subheader("Bagikan Kesanmu")
    user_comment = st.text_area("Bait atau judul mana yang paling mewakili perasaanmu saat ini?", placeholder="Tuliskan ceritamu atau puisi favoritmu di sini...")
    
    if st.button("Kirim Kesan", type="primary"):
        if user_comment:
            st.success("Terima kasih sudah berbagi cerita! Kesanmu sangat berarti.")
        else:
            st.warning("Silakan tulis pesanmu terlebih dahulu.")

# ---------------------------------------------------------
# NAVIGASI BOTTOM BAR (UNTUK SLIDE 2 - 7)
# ---------------------------------------------------------
if st.session_state.slide > 1:
    st.divider()
    c1, c2, c3 = st.columns([1, 1, 1])
    
    with c1:
        st.button("← Sebelumnya", on_click=go_prev, use_container_width=True)
    with c2:
        st.button("🏠 Beranda", on_click=go_home, use_container_width=True)
    with c3:
        if st.session_state.slide < 7:
            st.button("Selanjutnya →", on_click=go_next, use_container_width=True)
    
