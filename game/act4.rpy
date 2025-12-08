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
image rapat:
    "rapat_room.png"
    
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

define p = Character("Putri")
define r = Character("Rahmat")
define a = Character("Adrian")
label act4:
    "Act 4 - DECISION"
    
    "Setiap masa jabatan punya satu momen penting yang menentukan arah masa depan."
    "Bagi Rahmat, itu adalah proyek renovasi jalan besar yang menghubungkan sebagian besar wilayah Jarakarta."
    "Proyek bernilai miliaran itu bisa membawa kebaikan… atau kehancuran."
    scene rapat_room with fade 
    show putri senang at stand_left 
    with dissolve
    p "Pak, semua proposal untuk proyek jalan sudah masuk. Ada tiga perusahaan besar yang mengajukan."
    show rahmat mikir at stand_right
    with dissolve
    r "Bagus. Kita perlu pilih yang paling transparan."
    hide putri senang 
    with dissolve
    "Pintu diketuk, Ardian masuk tanpa izin"
    show adrian senang at stand_left
    a "Pak Bupati, saya dengar proyek jalan itu sudah mulai ya?"
    show rahmat marah at stand_right
    r "Iya, kami sedang proses seleksi perusahaan."
    a "Kalau mau cepat, saya punya perusahaan rekanan yang siap kerja dalam waktu setengahnya. Biaya murah… hasil cepat. Bapak tinggal tanda tangan saja."
    show putri senang at stand_center
    with dissolve
    p "Perusahaan itu punya lebih dari 20 laporan kualitas buruk, Pak."
    show adrian marah at stand_left
    a "Jangan percaya semua laporan, Pak. Yang penting… kita saling menguntungkan."
    show rahmat mikir at stand_right
    r "......."
    menu:
        "Aku pilih perusahaan jujur yang ikut prosedur":
            show adrian marah at stand_left
            a "Pak… Bapak akan menyesal."
            $player_points -=1
        "Aku butuh waktu untuk memikirkan ini.":
            p "Keputusan Bapak tetap bisa mengarah ke 2 sisi, Pak."
        "Baik, Ardian. Kita kerja sama mulai sekarang":
            show adrian senang at stand_left
            a "Luar biasa, Pak. Keputusan cerdas."
            $player_points +=1
    scene dark 
    with fade
    "Keputusan Rahmat hari itu tidak langsung terasa efeknya."
    "Namun di balik dokumen yang ia tanda tangani, roda nasib mulai berputar."
    "Keputusan itu akan menentukan bukan hanya karier Rahmat…"
    "Tetapi juga keluarganya."
    
    jump act5
    return