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

image gudang:
    "gudang.jpg"
    zoom 4.0

image putri diam:
    "bawahan_diem.png"

image putri marah:
    "bawahan_marah.png"

image putri senang:
    "bawahan_senang.png"

image putri tertekan:
    "bawahan_tertekan.png"

image rahmat senang:
    "Rahmat_senang.png"

image rahmat marah:
    "Rahmat_marah.png"

image rahmat mikir:
    "Rahmat_mikir.png"

image rahmat freaky:
    "Rahmat_ModeBahlil.png"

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

label act7:
    "Act 7 - FINAL STRETCH"

    if player_points >= 0:
        scene black
        with fade
        "“Dalam gelapnya fitnah, Rahmat menemukan sesuatu: kebenaran yang selama ini disembunyikan."
        "Dan ia tidak sendiri.”"

        scene gudang
        with fade
        show putri senang at stand_center with dissolve
        p "Pak! Saya temukan dokumen transfer ilegal ke perusahaan Ardian!"

        show putri diam at stand_right with easeinright
        show rahmat senang at stand_center with dissolve
        r "Astaga… ini semua bukti korupsi mereka."

        hide putri diam at stand_right with dissolve
        show rahmat mikir at stand_center
        menu:
            "Mari kita bongkar ini terimakasih Putri.":
                show rahmat senang at stand_right with easeinright
                show putri senang at stand_left with easeinleft
                p "Terima kasih kembali, Pak! Saya tahu Bupati Rahmat orang yang jujur."
                $ player_points += 1

            "Saya akan melakukannya sendiri.":
                show rahmat marah at stand_right with easeinright
                show putri tertekan at stand_left with easeinleft
                p "baiklah pak… saya mengerti."

        scene ruang kantor
        with fade

        show rahmat diam at stand_right with easeinright
        show adrian marah at stand_left with easeinleft
        a "KAMU PIKIR KAMU SIAPA?"
        a "SEKEDAR BUPATI BARU INGIN MENGALAHKAN SAYA???"

        show rahmat marah at stand_right
        r "Saya punya bukti yang cukup untuk menjatuhkanmu."
        a "KAMU AKAN TENGGELAM BERSAMA SAYA, RAHMAT!"
        r "Kebenaran akan selalu menang, Adrian."

        scene black
        with fade
        "“Malam itu, Rahmat akhirnya memegang kendali atas hidupnya kembali."
        "Ia siap membeberkan kebenaran ke publik.”"

    else:
        scene black
        with fade
        "“Segala kebohongan yang Rahmat bangun mulai runtuh."
        "Dan orang-orang terdekatnya mulai pergi.”"

        scene kamar tengah
        with fade
        show ratna marah at stand_center with easeinbottom
        t "Aku sudah nggak tahan lagi."
        t "Ini bukan Rahmat yang aku nikahi…"

        show ratna marah at stand_left with easeinleft
        show rahmat marah at stand_center with easeinbottom
        r "Apa maksudmu?! Kamu mau pergi?!"

        show dianti marah at stand_right with easeinright
        d "Ayah sudah berubah. Ayah nggak pernah kayak gini..."

        scene ruang kantor
        with fade
        show rahmat diam at stand_right with easeinright
        show putri tertekan at stand_left with easeinleft
        p "Pak… KPK datang. Mereka punya bukti korupsi Bapak."

        show rahmat marah at stand_right
        r "Apa… dia mengkhianati aku?!"
        p "Saya sudah bilang dari awal, Pak…"

        menu:
            "Aku kabur saja.":
                $ player_points -=1
            "INI SEMUA SALAH KALIAN.":
                $ player_points -=1

    jump act8
    return