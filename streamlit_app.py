import streamlit as st

# Konfigurasi Halaman
st.set_page_config(
    page_title="Jejak Rasa — Antologi Puisi",
    page_icon="📖",
    layout="centered"
)

# Custom CSS untuk tampilan puitis
st.markdown("""
    <style>
    .main {
        font-family: 'Georgia', serif;
    }
    .poem-title {
        font-family: 'Georgia', serif;
        font-size: 2rem;
        font-weight: bold;
        color: #2C3E50;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .poem-body {
        font-family: 'Georgia', serif;
        font-size: 1.1rem;
        line-height: 1.8;
        white-space: pre-line;
        text-align: center;
        padding: 1.5rem;
        background-color: #FDFBF7;
        border-radius: 10px;
        border: 1px solid #EAE6DF;
        box-shadow: 0 4px 6px rgba(0,0,0,0.02);
    }
    .prolog-box {
        font-style: italic;
        background-color: #F8F9FA;
        padding: 1rem;
        border-left: 4px solid #6C757D;
        border-radius: 4px;
        margin-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# Data 12 Puisi Berurutan
POEMS = [
    {
        "id": 1,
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
        "id": 2,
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
        "id": 3,
        "title": "3. Mengenalmu",
        "content": """Aku mengenalmu  
Tapi tak memahamimu  
Setiap hari kita bertemu  
Namun jarang sekali mendengarmu  

Saling belajar tentang kehidupan  
Untuk meraih sebuah impian  
Bertekad untuk menggapai masa depan  
Walau akhirnya berpasrah pada keadaan"""
    },
    {
        "id": 4,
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
        "id": 5,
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
        "id": 6,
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
    },
    {
        "id": 7,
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
        "id": 8,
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
        "id": 9,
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
    },
    {
        "id": 10,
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
        "id": 11,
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
        "id": 12,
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

# Sidebar Navigasi
st.sidebar.title("📖 Navigasi Antologi")
mode = st.sidebar.radio("Pilih Tampilan:", ["Baca Semua Puisi", "Pilih Per Judul", "Cari Kata Kunci"])

# Header Utama
st.title("JEJAK RASA")
st.subheader("Dari Mengagumi hingga Mengikhlaskan")

st.markdown("""
<div class="prolog-box">
"Setiap perjalanan selalu meninggalkan jejak rasa—tentang mengagumi dari jauh, jeda yang membingungkan, hingga keputusan untuk mengikhlaskan. Kumpulan puisi ini adalah catatan ringkas tentang bagaimana kita bertumbuh, merawat rindu, dan belajar berdamai dengan keadaan."
</div>
""", unsafe_allow_html=True)

st.divider()

# Logika Tampilan
if mode == "Baca Semua Puisi":
    for poem in POEMS:
        st.markdown(f"<div class='poem-title'>{poem['title']}</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='poem-body'>{poem['content']}</div>", unsafe_allow_html=True)
        st.write("")
        st.divider()

elif mode == "Pilih Per Judul":
    titles = [p["title"] for p in POEMS]
    selected_title = st.sidebar.selectbox("Pilih Puisi:", titles)
    
    poem = next(p for p in POEMS if p["title"] == selected_title)
    st.markdown(f"<div class='poem-title'>{poem['title']}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='poem-body'>{poem['content']}</div>", unsafe_allow_html=True)

elif mode == "Cari Kata Kunci":
    query = st.text_input("Ketik kata kunci (misal: 'sahabat', 'rindu', 'hujan'):").lower()
    if query:
        results = [p for p in POEMS if query in p["content"].lower() or query in p["title"].lower()]
        if results:
            st.success(f"Ditemukan {len(results)} puisi dengan kata '{query}':")
            for poem in results:
                st.markdown(f"<div class='poem-title'>{poem['title']}</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='poem-body'>{poem['content']}</div>", unsafe_allow_html=True)
                st.divider()
        else:
            st.warning("Kata kunci tidak ditemukan dalam antologi.")

# Footer Interaktif
st.sidebar.divider()
st.sidebar.caption("© 2026 Antologi Puisi Digital. Built with Streamlit.")
