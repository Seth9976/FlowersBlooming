init -2:

    define chdissolve = Dissolve(0.3)
    define slowdissolve1 = Dissolve(0.6)
    define slowdissolve2 = Dissolve(1.2)
    define bookydissolve = Dissolve(0.7)
    
    define menudissolve = Dissolve(0.35)

    define fastdissolve1 = Dissolve(0.1)
    define fastdissolve2 = Dissolve(0.25)
    define pastd = Dissolve(0.2)
    define di13 = Dissolve(0.13)
    
    define trans1 = ImageDissolve("images/trans/trans1.png", 0.7, ramplen=64, reverse=False, alpha=True, time_warp=None)
    define trans2 = ImageDissolve("images/trans/trans2.png", 1.7, ramplen=64, reverse=False, alpha=True, time_warp=None)
    define trans2_ = ImageDissolve("images/trans/trans2.png", 0.7, ramplen=128, reverse=False, alpha=True, time_warp=None)
    define trans3 = ImageDissolve("images/trans/trans3.png", 0.7, ramplen=64, reverse=False, alpha=True, time_warp=None)
    define trans4 = ImageDissolve("images/trans/trans4.png", 1.7, ramplen=128, reverse=False, alpha=True, time_warp=None)
    define trans5 = ImageDissolve("images/trans/trans5.jpg", 1.7, ramplen=128, reverse=False, alpha=True, time_warp=None)
    define trans6 = ImageDissolve("images/trans/trans6.jpg", 1.7, ramplen=128, reverse=False, alpha=True, time_warp=None)
    define trans7 = ImageDissolve("images/trans/trans7.jpg", 1.7, ramplen=128, reverse=False, alpha=True, time_warp=None)
    define trans8 = ImageDissolve("images/trans/trans8.jpg", 1.7, ramplen=128, reverse=False, alpha=True, time_warp=None)
    define trans9 = ImageDissolve("images/trans/trans9.jpg", 1.7, ramplen=128, reverse=False, alpha=True, time_warp=None)
    define trans10 = ImageDissolve("images/trans/trans10.png", 1.7, ramplen=128, reverse=False, alpha=True, time_warp=None)
    define trans10_ = ImageDissolve("images/trans/trans10.png", 0.7, ramplen=128, reverse=False, alpha=True, time_warp=None)

    transform ch1:
        reset
        xalign 0.5 yalign 1.0 xpos 0.2 ypos 1.001 zoom 0.6
    transform ch2:
        reset
        xalign 0.5 yalign 1.0 xpos 0.3 ypos 1.001 zoom 0.6
    transform ch3:
        reset
        xalign 0.5 yalign 1.0 xpos 0.5 ypos 1.001 zoom 0.6
    transform ch4:
        reset
        xalign 0.5 yalign 1.0 xpos 0.7 ypos 1.001 zoom 0.6
    transform ch5:
        reset
        xalign 0.5 yalign 1.0 xpos 0.8 ypos 1.001 zoom 0.6
    transform ch6:
        reset
        xalign 0.5 yalign 1.0 xpos 0.5 ypos 1.677 zoom 1.0

    transform cho:
        reset
        xalign 0.5 yalign 1.0 xpos 0.5 ypos 1.3 zoom 0.73

    transform pp1:
        reset
        xalign 0.5 yalign 0.5 xpos 0.3 ypos 0.57 zoom 1.0

#init -1:
#    if persistent.say_window_alpha == None:
#        $ persistent.say_window_alpha = 0

define persistent.naralpha = 0
#init python:
    
    #style.window.background = Transform(Frame("gui/quickbutton/main.png",0,0), alpha=persistent.windowopacity)
    #def UpdateWindowOpacity():
    #    narrator = renpy.Character(' ', window_background = Transform(Frame("gui/quickbutton/main.png",0,0), alpha=persistent.windowopacity))
    #    return narrator
        #style.window.background = Transform(Frame("gui/quickbutton/main.png",0,0), alpha=persistent.windowopacity)
        #style.rebuild()


#init -1:
#    image ctc_blink:
#       "gui/quickbutton/arrow.png"
#       xpos -50
#       yalign 0.33
#       easein_circ 0.75 xpos 10 alpha 1.0
#       linear 0.4 alpha 0.0
#       pause 0.3
#       repeat 

init -1:
    image ctc_blink:
       "gui/quickbutton/arrow.png"
       yalign 0.33
       linear 0.55 alpha 1.0
       linear 0.55 alpha 0.0
       repeat 

#define 유미 = Character('유미', color="#ffffff", voice_tag="heroine2", window_background = Frame("gui/quickbutton/bg.png", 0, 0), window_xminimum = 1280, window_yminimum = 720, window_xalign=0.0, window_yalign=0.0,  window_xpos= 0, window_ypos =0,  xalign =0.5, yalign =0.5, xpos = -76 , ypos= 96, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 25.5, window_left_padding = 186, window_right_padding = 265, window_top_padding = 532, ctc="ctc_blink", ctc_position="nestled")

define smnvl = Character(' ', color="#ffffff", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled")
define smnvl_me = Character('나', color="#ffffff", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled")


define narrator = Character(' ', color="#ffffff", window_background = Frame("gui/quickbutton/main.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")
define shnvl = Character(' ', color="#ffffff", window_background = Frame("gui/quickbutton/hiding.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = 640 , ypos=360, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=35, what_font="fonts/Arita-buriSB.otf", what_size = 37, window_left_padding = 150, window_right_padding = 150,window_top_padding = -50, what_xpos = 490,what_ypos=360,what_xalign = 0.5,what_yalign = 0.5,what_text_align = 0.5,what_language = "korean-with-spaces")
define trnvl = Character(' ', color="#ffffff", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = 640 , ypos=360, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=35, what_font="fonts/Arita-buriSB.otf", what_size = 37, window_left_padding = 150, window_right_padding = 150,window_top_padding = -50, what_xpos = 490,what_ypos=360,what_xalign = 0.5,what_yalign = 0.5,what_text_align = 0.5,what_language = "korean-with-spaces")
define trnvl_so = Character('소녀', color="#ffffff", voice_tag="heroine1", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = 640 , ypos=360, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=0, what_font="fonts/Arita-buriSB.otf", what_size = 37, window_left_padding = 150, window_right_padding = 150,window_top_padding = -15, what_xpos = 490,what_ypos=360,what_xalign = 0.5,what_yalign = 0.5,what_text_align = 0.5,what_language = "korean-with-spaces")
define shnvl_me = Character('나', color="#ffffff", window_background = Frame("gui/quickbutton/hiding.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = 640 , ypos=360, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=0, what_font="fonts/Arita-buriSB.otf", what_size = 37, window_left_padding = 150, window_right_padding = 150,window_top_padding = -15, what_xpos = 490,what_ypos=360,what_xalign = 0.5,what_yalign = 0.5,what_text_align = 0.5,what_language = "korean-with-spaces")
define shnvl_hy = Character('현지', color="#ffffff", voice_tag="heroine3", window_background = Frame("gui/quickbutton/hiding.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = 640 , ypos=360, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=0, what_font="fonts/Arita-buriSB.otf", what_size = 37, window_left_padding = 150, window_right_padding = 150,window_top_padding = -15, what_xpos = 490,what_ypos=360,what_xalign = 0.5,what_yalign = 0.5,what_text_align = 0.5,what_language = "korean-with-spaces")
define shnvl_yu = Character('유미', color="#ffffff", voice_tag="heroine2", window_background = Frame("gui/quickbutton/hiding.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = 640 , ypos=360, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=0, what_font="fonts/Arita-buriSB.otf", what_size = 37, window_left_padding = 150, window_right_padding = 150,window_top_padding = -15, what_xpos = 490,what_ypos=360,what_xalign = 0.5,what_yalign = 0.5,what_text_align = 0.5,what_language = "korean-with-spaces")

define 유미 = Character('유미', color="#ffffff", voice_tag="heroine2", window_background = Frame("gui/quickbutton/main.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")
define 나 = Character('나', color="#ffffff", window_background = Frame("gui/quickbutton/main.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")
define 소녀 = Character('소녀', color="#ffffff", voice_tag="heroine1", window_background = Frame("gui/quickbutton/main.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")
define 현지 = Character('현지', color="#ffffff", voice_tag="heroine3", window_background = Frame("gui/quickbutton/main.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")

define 가연 = Character('가연', color="#ffffff", voice_tag="heroine1", window_background = Frame("gui/quickbutton/main.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")


define who = Character('***', color="#ffffff", voice_tag="other" , window_background = Frame("gui/quickbutton/main.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")

define whoso = Character('***', color="#ffffff", voice_tag="heroine1" , window_background = Frame("gui/quickbutton/main.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")

define whoyumi = Character('***', color="#ffffff", voice_tag="heroine2" , window_background = Frame("gui/quickbutton/main.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")

define whohy = Character('***', color="#ffffff", voice_tag="heroine3" , window_background = Frame("gui/quickbutton/main.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")


define maintest = Character('유미', color="#ffffff", voice_tag="heroine2", window_background = Frame("gui/quickbutton/main.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -83 , ypos=97, xalign =0.5, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=33, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 208, window_right_padding = 310, window_top_padding = 514, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")

define 나o = Character('나', color="#ffffff", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -40 , ypos=64, xalign =1.0, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=31, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 160, window_right_padding = 250, window_top_padding = 592, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")
define 가연o = Character('가연', color="#ffffff", voice_tag="heroine1", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -40 , ypos=64, xalign =1.0, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=31, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 160, window_right_padding = 250, window_top_padding = 592, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")
define 소녀o = Character('소녀', color="#ffffff", voice_tag="heroine1", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -40 , ypos=64, xalign =1.0, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=31, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 160, window_right_padding = 250, window_top_padding = 592, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")

define 남학생o = Character('남학생', color="#ffffff", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -40 , ypos=64, xalign =1.0, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=31, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 160, window_right_padding = 250, window_top_padding = 592, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")

define whoo = Character('***', color="#ffffff", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -40 , ypos=64, xalign =1.0, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=31, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 160, window_right_padding = 250, window_top_padding = 592, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")


define naro = Character(' ', color="#ffffff", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =720, xpos = -40 , ypos=64, xalign =1.0, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=31, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 160, window_right_padding = 250, window_top_padding = 592, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")

define 나l = Character('나', color="#ffffff", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =920, xpos = -40 , ypos=64, xalign =1.0, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=31, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 160, window_right_padding = 250, window_top_padding = 592, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")
define 소녀l = Character('소녀', color="#ffffff", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =920, xpos = -40 , ypos=64, xalign =1.0, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=31, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 160, window_right_padding = 250, window_top_padding = 592, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")
define 유미l = Character('유미', color="#ffffff", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =920, xpos = -40 , ypos=64, xalign =1.0, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=31, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 160, window_right_padding = 250, window_top_padding = 592, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")
define narl = Character(' ', color="#ffffff", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =920, xpos = -40 , ypos=64, xalign =1.0, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=31, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 160, window_right_padding = 250, window_top_padding = 592, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")
define whol = Character('***', color="#ffffff", window_background = Frame("gui/quickbutton/nvl.png", 0, 0), window_xminimum = 1280, window_yminimum = 720,  window_xpos= 640, window_ypos =920, xpos = -40 , ypos=64, xalign =1.0, yalign =0.5, font="fonts/Arita-buriB.otf", bold=False, size=31, what_font="fonts/NanumSquareRoundB.ttf", what_size = 24, window_left_padding = 160, window_right_padding = 250, window_top_padding = 592, ctc="ctc_blink", ctc_position="nestled",what_language = "korean-with-spaces")


init:
    image gi12_ = im.MatrixColor("images/ch/gayeon/gi 12.png",im.matrix.tint(.95,.75,.5)*im.matrix.brightness(-0.2))
    image gi17_ = im.MatrixColor("images/ch/gayeon/gi 17.png",im.matrix.tint(.95,.75,.5)*im.matrix.brightness(-0.2))
    
    image gi8_ = im.MatrixColor("images/ch/gayeon/gi 8.png",im.matrix.tint(.95,.75,.5)*im.matrix.brightness(-0.2))
    image gi9_ = im.MatrixColor("images/ch/gayeon/gi 9.png",im.matrix.tint(.95,.75,.5)*im.matrix.brightness(-0.2))
    image gi1 = im.MatrixColor("images/ch/gayeon/gi 1.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    image gi3 = im.MatrixColor("images/ch/gayeon/gi 3.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    
    image gi9 = im.MatrixColor("images/ch/gayeon/gi 9.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    image gi6 = im.MatrixColor("images/ch/gayeon/gi 6.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    image gi12 = im.MatrixColor("images/ch/gayeon/gi 12.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    image gi12black = im.MatrixColor("images/ch/gayeon/gi 12.png",im.matrix.saturation(0.0))
    image gi9black = im.MatrixColor("images/ch/gayeon/gi 9.png",im.matrix.saturation(0.0))
    image gi6black = im.MatrixColor("images/ch/gayeon/gi 6.png",im.matrix.saturation(0.0))
    image gi3black = im.MatrixColor("images/ch/gayeon/gi 3.png",im.matrix.saturation(0.0))
    image bg28black = im.MatrixColor("images/bg/bg28.jpg",im.matrix.saturation(0.0))
   
    image yu7dark = im.MatrixColor("images/ch/yumi/yu 7.png",im.matrix.tint(.67,.7,1.0)*im.matrix.brightness(-0.2)*im.matrix.saturation(0.25))
    

    image yu2 = im.MatrixColor("images/ch/yumi/yu 2.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    image yu3 = im.MatrixColor("images/ch/yumi/yu 3.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    image yu4 = im.MatrixColor("images/ch/yumi/yu 4.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    image yu10 = im.MatrixColor("images/ch/yumi/yu 10.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    image yu11 = im.MatrixColor("images/ch/yumi/yu 11.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    image yu12 = im.MatrixColor("images/ch/yumi/yu 12.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    image yu15 = im.MatrixColor("images/ch/yumi/yu 15.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    image bgef1 = im.MatrixColor("images/bg/bg11.jpg",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))
    
    image orangetest = im.MatrixColor('images/scg/base_y.png',im.matrix.tint(.95,.75,.7)*im.matrix.contrast(1.1)*im.matrix.brightness(-0.2))

    image blackz1 = Solid("#000000")
    image blackz2 = Solid("#000000")
    image blackz3 = Solid("#000000")
    image blackz4 = Solid("#000000")
    image bgpinkpurple = Solid("#edc7eb")
    image bgdarkblue = Solid("#292c3e")
    image bgskyblue = Solid("#9dcddf")
    image bgviolet = Solid("#7570bd")
    image bgpurple = Solid("#c49cff")
    image bgdarkbrown = Solid("#736157")
    image oldgray = Solid("#222222")
    image bgyellow = Solid("#e5c04e")
#im.MatrixColor("images/ch/yumi/yu 4.png",im.matrix.saturation(0.5)*im.matrix.tint(.75,.75,1.0)*im.matrix.brightness(-0.2))

init python:
    def label_callback(name, abnormal):
        store.last_label = name

    config.label_callback = label_callback

label splashscreen:
    #$ renpy.pause(1.45, hard=True)
    #return
    screen splashnullact:
        key "s" action NullAction()
    screen splashscr:
        add 'gui/logo/logobg.png'  at startimgtrans1
        add 'gui/logo/logo1.png'  at startimgtrans2_1
        add 'gui/logo/logo2.png'  at startimgtrans2_2
        #add 'gui/logo/logoblack.png'  at startimgtrans3

    show screen splashscr
    show screen splashnullact
    $ renpy.pause(2.7, hard=True)
    hide screen splashscr
    $ renpy.pause(1.4, hard=True)
    hide screen splashnullact
    return

