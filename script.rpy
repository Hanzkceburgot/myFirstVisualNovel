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
    cwek "CAABUUUUUUUUUUULL!!!!!!!!!"
    scene black
    mc "LAH?"
    pause 0.5
    jump kamar
return

    
label kamar:
    scene kamar_pagi
    show tere0_p_h1:
        xalign 0.80
        yalign -0.25
    pause
    mc "Jawab jujur kamu ini siapa dan kamu kenapa ada di kamar ku"
    pause 0.2
    hide tere0_p_h1
    show tere1_p_h1:
        xalign 0.80
        yalign -0.25
    cwek "Sejujurnya aku juga ga ingat asalku dan lain lainnya sih"
    hide tere1_p_h1
    show tere0_p_h1:
        xalign 0.80
        yalign -0.25
    mc "Bahkan namamu?"
    hide tere0_p_h1
    show tere1_p_h1:
        xalign 0.80
        yalign -0.25
    cwek "Aku ga ingat sama sekali"
    hide tere1_p_h1
    show tere0_p_h1:
        xalign 0.8
        yalign -0.25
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
    hide tere0_p_h1
    show tere1_p_h1:
        xalign 0.8
        yalign -0.25
    cwek "Hmmm"
    hide tere1_p_h1
    show tere0_p_h1:
        xalign 0.8
        yalign -0.25
    mc "Gimana kalo kamu tinggal bareng aja disini mumpung kasur ada 2 juga"
    mc "Selain itu rumah ini juga hampir ga keurus"
    hide tere0_p_h1
    show tere1_p_h1:
        xalign 0.8
        yalign -0.25
    cwek "Hmm Boleh kok"
    pause 0.1
    cwek "Tapi aku takut ganggu kamu gapapa nih?"
    hide tere1_p_h1
    show tere0_p_h1:
        xalign 0.8
        yalign -0.25
    menu:
        "Jawab normal":
            jump jawabNormal
        "Jawab Gombal":
            jump Gombal
return

label ajakMakan:
    mc "Kamu lapar engga?"
    hide tere0_p_h1
    show tere1_p_h1:
        xalign 0.8
        yalign -0.25
    cwek "Engga"
    pause 0.5
    hide tere1_p_h1
    show tere0_p_h1:
        xalign 0.8
        yalign -0.25
    cwek "*Suara perut keroncong"
    pause 0.5
    hide tere0_p_h1
    show odoroki1_p_h1:
            xalign 0.8
            yalign -0.25
    mc "Udah gaush malu malu ayok makan aku yang masak"
    pause 0.5
    hide odoroki0_p_h1
    show confusion0_p_h1:
        xalign 0.8
        yalign -0.25
    cwek "ENGGA AKU GA LAPER ~malu malu"
    scene black
    "SETELAH MAKAN"
    pause 1.0
    scene kamar_pagi
    show tere0_p_h1:
            xalign 0.8
            yalign -0.25
    jump ajakTinggal
return
label jawabNormal:
    mc "Gapapa kok engga bakal ganggu"
    hide tere0_p_h1
    show tere1_p_h1:
        xalign 0.8
        yalign -0.25
    cwek "Oke deh kalo gitu aku tinggal disini"
    pause 0.1
    cwek "Makasih ya"
    pause 0.1
    hide tere1_p_h1
    show tere0_p_h1:
        xalign 0.8
        yalign -0.25
    mc "Iya sama sama"
return
label Gombal:
    mc "Gapapa kok, lagipula siapa sih yang gamau tinggal bareng bidadari"
    pause 0.1
    hide tere0_p_h1
    show odoroki1_p_h1:
        xalign 0.8
        yalign -0.25
    cwek "Eeh- eumm makasih pujian nya"
    pause 0.1
    hide odoroki1_p_h1
    show odoroki0_p_h1:
        xalign 0.8
        yalign -0.25
    mc "Iya sama sama cantik"
    pause 0.1
    hide odoroki0_p_h1
    show confusion0_p_h1:
        xalign 0.8
        yalign -0.25
    cwek "Udah ah malu tau"
    pause 0.1
return