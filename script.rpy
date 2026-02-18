define cwek = Character("???")

label start:
    scene black
    pause 2.0
    $ mc = renpy.input("Masukan namamu")
    if  mc == "":
        "Masukin nama lu yang bener asem"
        $mc = "Kamu"
    pause 1.0
    scene black
    mc "Huahhhhhhhhhhhh"
    pause 1.5
    mc "*hmmm apaan ini kenyel kenyel"
    pause 0.5
    scene tidur_pake_baju
    mc "Hah?"
    pause 0.5
    scene tidur_pake_baju_lihat
    mc "Hahhhhhhhhhhhh?"
    pause 0.5
    scene pake_baju_kaget
    cwek "Akhhhhhhhhhhh"
    pause 0.5
    cwek "CABULL!!!!!!!!!"
    scene black
    mc "LAH?"
    pause 0.5
    scene kamar_pagi
    show angry0_p_h1
    pause
    mc "Kenapa kamu ada di kamar ku? "

return
    