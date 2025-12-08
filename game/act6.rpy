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
image ratna senang:
    "Ratna_senang.png"

image ratna marah:
    "Ratna_marah.png"

image ratna diam:
    "Ratna_diem.png"

image ratna kaget:
    "Ratna_kaget.png"

image dianti diam:
    "Dianti_diem.png"

image dianti senang:
    "Dianti_senang.png"

image dianti marah:
    "Dianti_marah.png"

image dianti kaget:
    "Dianti_kaget.png"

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
image putri tertekan:
    "bawahan_tertekan.png"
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
define d = Character("Dianti", color="#ffc8c8")
define t = Character("Ratna", color="#ffc8ff")
define a = Character("Adrian", color="#c8ffc8")
label act6:
    "Act 6 - OUTCOME"
    if(player_points>=0):
        "Di jalan yang benar, tidak semuanya berjalan mulus."
        "Fitnah datang dari arah yang tidak disangka."
        "Namun Rahmat belajar bahwa kejujuran tidak membuatnya sendirian."
        scene ruang kantor
        with fade
        show putri marah at stand_left 
        with dissolve
        p "Pak! Media memberitakan bahwa Bapak makan dana bantuan bencana!"
        show rahmat marah at stand_right
        with dissolve
        "Apa?! Itu fitnah besar!"
        show putri diam at stand_left
        p "Saya sudah cek… data palsu sedang beredar. Sepertinya ada yang sengaja menjatuhkan Bapak."
        r "Ya Tuhan… siapa lagi ini…"
        scene kamar tengah
        with fade
        show ratna kaget at stand_left
        t "Sayang… aku tahu kamu nggak mungkin lakukan itu.Kamu harus tetap kuat."
        show dianti diam at stand_right
        d "Ayah jangan nyerah ya…"
        menu: 
            "Aku akan lawan ini dengan bukti":
                $player_points +=1
            "Aku harus cari siapa dalangnya.":
                "...."
            "Kalau makin parah… aku mundur saja.":
                show ratna kaget at stand_left
                t "Ayang… jangan gitu dong…"
                $player_points-=1

        "Fitnah membuat Rahmat hampir goyah. Namun keluarganya menjadi alasan ia kembali berdiri."
    else:
        "Setiap pilihan punya harga.Dan harga korupsi… akhirnya menagih Rahmat."

        scene ruang kantor
        with fade
        show putri tertekan at stand_left
        with dissolve
        p "Pak… proyek jalan itu runtuh. Ada korban luka parah…"
        show rahmat mikir at stand_right
        with dissolve
        r "Apa…?"
        show adrian senang at stand_center
        a "Tenang Pak. Saya bisa bereskan ini. Kita rapikan laporan saja, bilang ada gempa kecil atau apalah."
        p "Pak jangan! Itu membohongi publik!"
        r ".....(bimbang)"
        menu:
            "Rapikan saja laporan itu.":
                $player_points-=1
            "Salahkan staf teknis.":
                $player_points-=1
                show putri marah at stand_left
                p "Pak...? Serius...?"
            "aku akui sebagian saja":
                a "kalau berani"
        "Dengan satu kebohongan, Rahmat terperangkap lebih dalam. Dan jalan pulang semakin kabur."
    jump act7
    return