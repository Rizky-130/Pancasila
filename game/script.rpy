# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")
define j = Character("Jokowi", color="#c8ffc8")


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

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show jokowaw senang at stand_center

    show rahmat senang at stand_left

    show dianti senang at stand_right

    # These display lines of dialogue.

    j "Selamat Datang anak anaku sekalian"

    j "Kamu telah membuat sebuah kemajuan yang bagus, ini sepeda buat kamu" 
    # This ends the game.

    return
