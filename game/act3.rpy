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

define p = Character("Putri", color= "#ffffc9")
define r = Character("Rahmat", color="#c8c8ff")
define d = Character("Dianti", color="#ffc8c8")
define t = Character("Ratna", color="#ffc8ff")
define o = Character("Pendemo", color="#ff0000")

label act3:
    "Act 3 - PRESSURE AND MINOR CRACKS"
    "“Beberapa hari setelah Rahmat resmi menjabat, masalah kota mulai bermunculan satu per satu."
    "Keluhan warga, warisan masalah pemerintahan sebelumnya, dan tekanan media pelan-pelan menumpuk."
    "Rahmat mulai merasakan bahwa memimpin bukan hanya tentang keputusan… tetapi juga mengurus orang-orang yang tidak pernah puas.”"

    scene ruang kantor
    with fade

    show putri tertekan at stand_center 
    with dissolve
    p "Pak! Ada kelompok warga yang datang mau berdemo. Mereka marah karena jalan utama belum diperbaiki."

    show putri diam at stand_left with easeinleft
    show rahmat marah at stand_right with easeinright
    r "Apa?? Saya baru menjabat seminggu dan mereka sudah seperti ini?!"

    show rahmat diam at stand_right
    p "Saya tahu, Pak. Tapi mereka pikir Bapak melanjutkan kelalaian bupati sebelumnya."

    show rahmat mikir at stand_right
    r "Astaga… baiklah, saya temui mereka."

    scene demo
    with fade
    o "Pak Bupati! Anggaran perbaikan jalan dikabarkan diselewengkan! Kami meminta penjelasan!"

    show rahmat mikir at stand_center with dissolve
    r "Itu bukan dari masa jabatan saya. Kami sudah mulai mengecek ulang data—tolong beri waktu."
    o "Janji tinggal janji! Bupati lama juga bilang begitu!"

    show rahmat marah at stand_right with easeinright
    show putri tertekan at stand_left with easeinleft
    p "Sabar, Pak… jangan terpancing."

    scene rumah
    with fade
    "Saat dimalam hari"

    scene kamar tengah
    with fade
    
    show ratna kaget at stand_center with dissolve
    t "Sayang… kamu pulang makin larut. Ada apa sebenarnya?"

    show ratna diam at stand_left with easeinleft
    show rahmat mikir at stand_right with easeinright
    r "Hari ini warga protes. Mereka pikir aku ikut menyelewengkan anggaran lama."
    
    show ratna kaget at stand_left
    t "Ya Allah… kamu baik-baik saja 'kan sayang?"

    show dianti senang at stand_center with moveinbottom
    show ratna senang at stand_left
    d "Ayah jangan sedih. Aku sayang Ayah kok…"

    show rahmat senang at stand_right
    r "Terima kasih nak… aku juga sayang kalian berdua."

    hide ratna kaget at stand_left with dissolve
    hide dianti senang at stand_center with dissolve
    show rahmat mikir at stand_center with moveinleft
    menu:
        "Kalian adalah alasan aku tetap bertahan.":
            show rahmat senang at stand_center
            show ratna senang at stand_left with easeinleft
            show dianti senang at stand_right with easeinright
            t "Sayang… kamu kuat kok aku percaya dengan itu."
            $ player_points +=1

        "Aku baik-baik saja, cuma capek.":
            show rahmat senang at stand_center
            show ratna diam at stand_left with easeinleft
            show dianti diam at stand_right with easeinright
            t "Ya sudah sayang, istirahat yang cukup ya."

        "Tolong… jangan bahas kerjaan. Aku sudah pusing.":
            show rahmat marah at stand_center
            show ratna kaget at stand_left with easeinleft
            show dianti kaget at stand_right with easeinright
            t "Sayang…"
            d "Ayah… marah?"
            $ player_points -=1

    scene black
    with fade
    "“Malam itu Rahmat duduk lama di ruang tamu, memandangi lampu kota dari jendela."
    "Tekanan pekerjaan mulai mempengaruhi suasana rumah."
    "Ratna mulai khawatir, Dianti mulai takut…"
    "Dan Rahmat mulai bertanya dalam hati—apakah dia mampu bertahan dalam dunia ini?”"

    jump act4
    return