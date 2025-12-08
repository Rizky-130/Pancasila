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

image demo:
    "demo.jpg"
    zoom 2.0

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

label act5:
    "Act 5 - CONTINUATION"
    if player_points >=0:
        scene black
        with fade
        "“Rahmat yang memilih perusahaan jujur mulai merasakan tekanan."
        "Beberapa pejabat mulai menjauhinya, beberapa rekan mulai memandang sinis."
        "Tapi ada hal yang tetap membuat Rahmat bertahan—dukungan keluarganya.”"

        scene kamar tengah
        with fade
        show ratna kaget at stand_center with dissolve
        t "Sayang… kamu kelihatan makin capek akhir-akhir ini. Ada yang berat ya?"

        show ratna diam at stand_left with easeinleft
        show rahmat marah at stand_center with dissolve
        r "Iya. Beberapa orang nggak suka sama keputusan aku kemarin."
        r "Tapi aku tahu itu yang paling benar."

        show ratna senang at stand_left
        show rahmat mikir at stand_center
        t "Itu yang membuat aku percaya sama kamu, Sayang."
        t "Dari dulu kamu nggak pernah mau jalan yang kotor."

        show rahmat senang at stand_right with easeinright
        show dianti senang at stand_center with easeinbottom
        d "Ayah hebat dan Ayah jujur!"
        r "Hahaha… iya, Ayah akan mencoba terus kok."

        hide ratna senang at stand_left with dissolve
        hide dianti senang at stand_center with dissolve
        show rahmat mikir at stand_center with moveinleft
        menu:
            "Aku lakukan ini untuk kalian, karena aku sayang kalian berdua.":
                show rahmat senang at stand_right with moveinright
                show ratna senang at stand_left with moveinleft
                show dianti senang at stand_center with moveinbottom
                t "Kamu memang ayah dan suami yang selalu berusaha jadi teladan…"
                d "Ayah bupati yang keren!!!"
                $ player_points +=1

            "Aku cuma menjalankan tugas, itu saja.":
                show rahmat marah at stand_right with easeinright
                show ratna senang at stand_left with easeinleft
                show dianti senang at stand_center with easeinbottom
                r "Yang penting kamu tetap lurus."

            "Kadang aku merasa salah pilih jalur…":
                show rahmat mikir at stand_right with dissolve
                show ratna kaget at stand_left with easeinleft
                show dianti diam at stand_center with easeinbottom
                t "Sayang… jangan bicara gitu. Kamu nggak sendirian loh…"
                $ player_points -=1

        scene black
        with fade
        "Keluarga memberi Rahmat kekuatan."
        "Ia tahu jalan yang ia pilih tidak mudah… tapi ia tidak sendirian."

    else:
        scene black
        with fade
        "Setelah memilih perusahaan Ardian, keadaan berubah."
        "Rahmat mulai merasakan betapa manisnya kemudahan instan."
        "Tapi di balik itu, keluarganya perlahan menjauh."

        scene ruang kantor
        with fade

        show adrian senang at stand_center with dissolve
        a "Wah, Pak Bupati! Keputusan kemarin luar biasa."
        a "Proyek langsung jalan, duit langsung muter."

        show adrian senang at stand_left with easeinleft
        show rahmat freaky at stand_center with dissolve
        r "Bagus… kita pastikan beres cepat."

        show rahmat diam at stand_center
        show putri tertekan at stand_right with easeinright
        p "Pak… perusahaan ini punya banyak kasus kualitas buruk…"

        show rahmat marah at stand_center
        r "Putri, jangan masuk terlalu jauh. Fokus kepada pekerjaanmu saja."
        p "Tapi Pak…"
        p "... Baik, pak."

        scene kamar tengah
        with fade
        "Malam pun tiba."

        show rahmat diam at stand_center with dissolve
        show ratna kaget at stand_left with easeinleft
        t "Sayang… akhir-akhir ini kamu sering pulang telat. Ada apa?"

        show ratna diam at stand_left
        show rahmat marah at stand_center
        r "Aku cuma capek. Kerjaan banyak. Jangan ditanya terus."

        show dianti kaget at stand_right with easeinright
        d "Ayah… kenapa? ayah marah?"

        r "Aku cuma capek kerjaan banyak."
        show ratna kaget at stand_left
        r "Jangan tanya aku terus."

        hide ratna kaget at stand_left with dissolve
        hide dianti kaget at stand_right with dissolve

        menu:
            "Maaf… aku cuma lelah.":
                show rahmat mikir at stand_center
                show ratna senang at stand_left with easeinleft
                show dianti diam at stand_right with easeinright
                t "Ya sudah sayang, istirahat yang cukup ya."
                show dianti senang at stand_right
                d "Iya Ayah, Ayah istirahat yang banyakkk."

            "KALIAN GA TAU TEKANAN AKU!!":
                show rahmat marah at stand_center
                show ratna kaget at stand_left with easeinleft
                show dianti kaget at stand_right with easeinright
                t "Rahmat..."
                d "Ayah…?"
                $ player_points -=1

            "(langsung tidur tanpa bicara)":
                scene kamar
                with fade

                show rahmat mikir at stand_center
                r "..."

                scene black
                with fade
                "“Retakan kecil mulai berubah menjadi luka."
                "Rahmat tenggelam dalam pekerjaannya, sementara keluarganya perlahan menjauh.”"

    # jump act6
    return