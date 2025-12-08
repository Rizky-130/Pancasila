transform stand_left:
    xalign 0.0
    yalign -1.0
    zoom 0.35

transform stand_right:
    xalign 1.0
    yalign -1.0
    zoom 0.35
transform stand_center:
    xalign 0.5
    yalign -1.0
    zoom 0.35
image rumah:
    "bg_depanrumah-01.png"
    zoom 0.25

image kamar:
    "bg_kamar-01.png"
    zoom 0.25

image kamar tengah:
    "bg_rtengah1-01.png"
    zoom 0.25

image ruang kantor:
    "bg_kantor-01.png"
    zoom 0.25

image rahmat diam:
    "Rahmat_diem.png"

image rahmat senang:
    "Rahmat_senang.png"

image rahmat marah:
    "Rahmat_marah.png"

image rahmat mikir:
    "Rahmat_mikir.png"

image rahmat freaky:
    "Rahmat_ModeBahlil.png"
image putri diam:
    "bawahan_diem.png"

image putri marah:
    "bawahan_marah.png"

image putri senang:
    "bawahan_senang.png"

image adrian senang:
    "Partner_senang.png"

image adrian diam:
    "Partner_diem.png"

image adrian marah:
    "Partner_marah.png"


define p = Character("Putri", color= "#ffffc9")
define r = Character("Rahmat", color="#c8c8ff")
define a = Character("Adrian", color="#c8ffc8")

label act02:
    "Act 2 - THE BEGINNING"
    "Setelah masa kampanye yang melelahkan, akhrinya Rahmat resmi menjabat sebagai bupati Jarakarta. Hari pertama dimulai lebih pagi dari biasanya."
    "Gedung pemerintahan yang besar dan penuh aktivitas membuat Rahmat merasa seperti memasuki dunia baru yang jauh berbeda dari kehidupannya sebagai warga biasa"
    "Disinilah segala keputusan penting akan dibuat... termasuk godaab pertama yang menunggu tanpa ia sadari."
    scene ruang kantor
    with fade

    "Ini scene act 2"
    show putri senang at stand_left
    with dissolve
    p " Selamat pagi pak bupati, Perkenalkan saya putri, Sekretaris pribadi yang ditugaskan untuk mendampingi Bapak mulai hari ini."
    show rahmat senang at stand_right
    with dissolve
    r " Oh iya, kamu putri ya senang bertemu denganmu mulai hari ini kita kerja bareng yah"
    p " Tentu pak, saya akan membantu bapak semaksimal mungkin."
    extend " Untuk jadwal hari ini bapak ada rapat dengan staf internal."
    extend " Lalu pertemuan informal dengan beberapa pengusaha local."
    show rahmat mikir at stand_right
    with dissolve
    r "Pengusaha? di hari pertama."
    p "Biasanya mereka ingin memperkenalkan diri pak, bapak bisa memilih untuk datang atau tidak" 
    r "Baik... kita lihat nanti"
    scene 
    with fade
    scene kamar
    with fade
    show adrian senang at stand_left
    a " Pak Bupati Rahmat! Wah, akhirnya bisa ketemu langsung. Selamat atas kemenangan Bapak ya."
    show rahmat senang at stand_right
    r " Terima kasih. Maaf, Anda…?"
    a " Ardian, Pak. Saya pengusaha local. Bisa dibilang…  saya banyak membantu kelancaran kampanye Bapak kemarin. Tidak perlu sungkan, kita sudah seperti keluarga."
    show rahmat mikir at stand_right
    r " Membantu?"
    a " Tentu dong. Dunia politik itu… ya begitulah. Banyak hal yang saling menguntungkan. Oh ya, kalua Bapak ada proyek besar yang mau dipercepat, bisa bilang ke saya. Saya punya banyak koneksi yang bisa mempermudah urusan."
    show rahmat diam at stand_right
    r "....begitu ya?"
    a " Kita sama sama untung, Pak. Anggap saja hubungan bisnis kecil-kecilan."
    show putri marah at stand_center
    p " Pak… hati-hati dengan yang begituan."
    menu:
        "Maaf, saya tidak tertarik hal seperti itu":
            show adrian marah at stand_left
            a " Oh… begitu ya. Ya sudah, mungkin nanti kalau Bapak berubah pikiran."
            $ player_points +=1
        "Kita lihat nanti. Saya masih banyak yang harus dipelajari":
            show adrian senang at stand_left
            a " Betul, betul. Tidak perlu buru-buru."
        "Nanti kita atur saja. Kita cari waktu yang tepat":
            show adrian senang at stand_left
            a " Nah itu! Saya suka cara berpikir Bapak."   
            $ player_points -=1
    scene black
    with fade
    " Pertemuan singkat itu meninggalkan kesan aneh di benak Rahmat."
    "Gedung pemerintahan yang awalnya terlihat megah dan penuh harapan kini terasa seperti labirin penuh jebakan."
    "Hari pertama belum selesai, tapi Rahmat sudah merasakan beban dari kata-kata Ardian…"
    "Apakah ia akan tetap lurus, atau mulai goyah?"

    jump act3
    return