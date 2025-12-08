# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

# define e = Character("Eileen")
define j = Character("Jokowi", color="#c8ffc8")
define r = Character("Rahmat", color="#c8c8ff")
define d = Character("Dianti", color="#ffc8c8")
define m = Character("Magawata", color="#ffffc8")
define t = Character("Ratna", color="#ffc8ff")


# The game starts here.

image jokowaw senang:
    "Partner_senang.png"

image jokowaw diam:
    "Partner_diem.png"

image jokowaw marah:
    "Partner_marah.png"

image magawata diam:
    "bawahan_diem.png"

image magawata marah:
    "bawahan_marah.png"

image magawata senang:
    "bawahan_senang.png"

image dianti diam:
    "Dianti_diem.png"

image dianti senang:
    "Dianti_senang.png"

image dianti marah:
    "Dianti_marah.png"

image dianti kaget:
    "Dianti_kaget.png"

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

image ratna senang:
    "Ratna_senang.png"

image ratna marah:
    "Ratna_marah.png"

image ratna diam:
    "Ratna_diem.png"

image ratna kaget:
    "Ratna_kaget.png"

image rumah:
    "bg_depanrumah-01.png"
    zoom 0.25

image kamar:
    "bg_kamar-01.png"
    zoom 0.25

image kamar tengah:
    "bg_rtengah1-01.png"
    zoom 0.25

transform stand_center:
    xalign 0.5
    yalign -1.0
    zoom 0.35

transform stand_left:
    xalign 0.0
    yalign -1.0
    zoom 0.35

transform stand_right:
    xalign 1.0
    yalign -1.0
    zoom 0.35

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene rumah with fade

    "Act 1 - TEMPAT BARU SUASANA BARU"

    "“Ada sebuah kota yang bernama jarakarta yang dimana kotanya itu banyak sekali yang 
    korupsi di dunia politik nya, lalu ada seseorang yang bernama Rahmat dan keluarga kecilnya
    ini"

    "Baru pindah ke Jarakarta dan juga si Rahmat ini akan berjabat sebagai Bupati di Jarakarta. 
    Apakah Rahmat akan terjerumus korupsi atau tidak terjerumus korupsi???”"

    scene rumah

    show ratna senang at stand_center with fade
    t "Akhirnya kita sampai juga ya, sayang." 
    show ratna kaget at stand_center 
    t "Rumah nya lebih besar dari perkiraan aku loh."

    show ratna senang at stand_left with moveinright
    show rahmat mikir at stand_right with easeinright

    r "hmm… iya. Semoga kita betah di sini. Kota baru, suasana baru."

    t "Ayolah, kita pasti bisa. Yang penting kita bareng bareng."

    show rahmat senang at stand_right
    r "Oke, mari kita beres2 dan Dianti, kamu bantu juga ya sayang."

    show dianti senang at stand_center with moveinbottom
    d "Siap ayah! Tapi aku mau keliling dulu yaa. Nanti aku pasti bakalan bantu beresin kok!"
    
    show dianti diam at stand_center
    "*Ratna dan Rahmat tertawa*"
    show ratna diam at stand_left
    r "haha iya nak… tetapi jangan malah main terus ya."

    show rahmat mikir at stand_right
    r "Oh iya nanti ada yang mau aku bicarakan ke kalian tentang kerjaan yg ayah!"

    show dianti senang at stand_center
    d "Okee ayah"
    show ratna senang at stand_left
    t "baik sayang"

    scene kamar tengah  with fade
    "Setelah keluarga Rahmat beres-beres"

    show ratna senang at stand_center
    t "Oke, semua sudah rapi."

    show ratna diam at stand_center
    t "Sayang, tadi kamu katanya mau bicara tentang pekerjaan baru kamu?"

    show ratna diam at stand_left with easeinleft
    show dianti diam at stand_center with moveinbottom
    d "Ayah dapet kerjaan apa sih? Aku penasaran nih."

    show dianti diam at stand_right with easeinright
    show rahmat mikir at stand_center with moveinbottom
    r "Jadi… Ayah bakal nyalon jadi Bupati Jarakarta."
    show dianti kaget at stand_right
    r "Kerjaan berat, dan kota ini…"
    show dianti diam at stand_right
    r "Terkenal banyak kasus korupsi. Jadi Ayah ingin dengar pendapat kalian."

    show dianti diam at stand_right
    show ratna senang at stand_left
    t "Kerjaaan berat? Ya, pasti. Politik itu kotor? Bisa jadi. Tapi aku percaya kamu, sayang. Kalau kamu bilang mau jujur… aku percaya kamu bakal lakuin."

    show dianti senang at stand_right
    d "Betul banget kata Bunda! Yang penting Ayah jangan kayak politisi lain yang suka korupsi, ya!"

    show rahmat senang at stand_center
    r "Hahaha… iya, iya. Ayah bakal coba tetap jadi Rahmat yang kalian kenal. Seseorang yang jujur, lurus, dan gak neko-neko."
    t "Semangat ya, sayang!"
    d "Semangatt ayah!"

    scene black with fade
    "“Setelah hari pertama di rumah baru, Rahmat resmi mencalonkan diri sebagai Bupati Jarakarta."
    "Kampanye berjalan lancar. Dukungan berdatangan, terutama dari keluarga sendiri. Dan akhirnya…"
    "hari itu datang dan Rahmat dinyatakan terpilih sebagai Bupati.”"

    "Namun, mampukah ia tetap teguh… atau justru tenggelam dalam pusaran kekuasaan dan korupsi?"

    "Act 1 completed."
    

    




    return
