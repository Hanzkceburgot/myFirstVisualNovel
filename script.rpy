define cwek = Character("???")

$ makanan = 5
$ uang = 50000
$ love_meter = 0
$ Keakraban = 2
$ Days = 1
$ makan = False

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
    scene tidur_pake_baju with dissolve
    mc "Hah?"
    pause 0.5
    scene tidur_pake_baju_lihat with dissolve
    mc "Hahhhhhhhhhhhh?"
    pause 0.5
    scene pake_baju_kaget with dissolve
    cwek "Akhhhhhhhhhhh"
    scene black with fade
    with hpunch
    cwek "CAABUUUUUUUUUUULL!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!"
    scene black
    mc "LAH?"
    jump kamar
return

    
label kamar:
    scene kamar_pagi with fade
    show tere0_p_h1:
        xalign 0.80
        yalign -0.25
    with dissolve
    mc "Jawab jujur kamu ini siapa dan kamu kenapa ada di kamar ku"
    hide tere0_p_h1
    show tere1_p_h1:
        xalign 0.80
        yalign -0.25
    with dissolve
    cwek "Sejujurnya aku juga ga ingat asalku dan lain lainnya sih"
    hide tere1_p_h1
    show tere0_p_h1:
        xalign 0.80
        yalign -0.25
    with dissolve
    mc "Bahkan namamu?"
    hide tere0_p_h1
    show tere1_p_h1:
        xalign 0.80
        yalign -0.25
    with dissolve
    cwek "Aku ga ingat sama sekali"
    hide tere1_p_h1
    show tere0_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    mc "..."
    pause 2.0
    mc "*Situasinya canggung banget"
    menu:
        "Ajak makan bareng":
            jump ajakMakan
        "Ajak tinggal Bareng":
            jump ajakTinggal
return
label ajakTinggal:
    mc"omong omong kamu kan gapunya tempat tinggal"
    show tere1_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    cwek "Hmmm"
    hide tere1_p_h1
    show tere0_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    mc "Gimana kalo kamu tinggal bareng aja disini mumpung kasur ada 2 juga"
    mc "Selain itu rumah ini juga hampir ga keurus"
    hide tere0_p_h1
    show tere1_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    cwek "Hmm Boleh kok"
    pause 0.1
    cwek "Tapi aku takut ganggu kamu gapapa nih?"
    hide  tere1_p_h1
    show tere0_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    menu:
        "Jawab normal":
            jump jawabNormal
        "Jawab Gombal":
            jump Gombal
return

label ajakMakan:
    mc "Kamu lapar engga?"
    show tere1_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    cwek "Engga"
    hide tere1_p_h1
    show tere0_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    cwek "*Suara perut keroncong"
    pause 0.5
    show odoroki1_p_h1:
            xalign 0.8
            yalign -0.25
    with dissolve
    mc "Udah gaush malu malu ayok makan aku yang masak"
    pause 0.5
    show confusion0_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    cwek "ENGGAAAA!!! AKU GA LAPER "
    scene black with fade
    makan = True
    "SETELAH MAKAN"
    pause 1.0
    scene kamar_pagi with fade
    show tere0_p_h1:
            xalign 0.8
            yalign -0.25
    jump ajakTinggal
return
label jawabNormal:
    mc "Gapapa kok engga bakal ganggu"
    show tere1_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    cwek "Oke deh kalo gitu aku tinggal disini"
    pause 0.1
    cwek "Makasih ya"
    pause 0.1
    show tere0_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    mc "Iya sama sama"
    jump homeScreen
return
label Gombal:
    mc "Gapapa kok, lagipula siapa sih yang gamau tinggal bareng bidadari"
    pause 0.1
    show odoroki1_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    cwek "Eeh- eumm makasih pujian nya"
    pause 0.1
    show odoroki0_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    mc "Iya sama sama cantik"
    pause 0.1
    show confusion0_p_h1:
        xalign 0.8
        yalign -0.25
    with dissolve
    cwek "Udah ah malu tau"
    pause 0.1
    jump homeScreen
return
label homeScreen:
    scene kamar_pagi with fade
    # show normal0_p_h1:
    #     xalign 0.99
    #     yalign -0.25
    # with dissolve
    call screen woman_stand
    pause
screen woman_stand:
    imagebutton:
        xanchor 1
        yanchor 2
        xpos 0.6
        ypos 0.15
        idle "normal0_p_h1"