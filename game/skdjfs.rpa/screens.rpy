

#init -100:
#    image extra_ecg_g_1 = Movie(channel="extra_ecg_g_1", play="gui/def72.webm")
#    image extra_ecg_g_2 = Movie(channel="extra_ecg_g_2", play="gui/def72.webm")
#    image extra_ecg_g_3 = Movie(channel="extra_ecg_g_3", play="gui/def72.webm")
#    image extra_ecg_g_4 = Movie(channel="extra_ecg_g_4", play="gui/def72.webm")
#    image extra_ecg_g_5 = Movie(channel="extra_ecg_g_5", play="gui/def72.webm")
#    image extra_ecg_g_6 = Movie(channel="extra_ecg_g_6", play="gui/def72.webm")
#    image extra_ecg_g_7 = Movie(channel="extra_ecg_g_7", play="gui/def72.webm")
#    image extra_ecg_g_8 = Movie(channel="extra_ecg_g_8", play="gui/def72.webm")
#    image extra_ecg_g_9 = Movie(channel="extra_ecg_g_9", play="gui/def72.webm")
#    image extra_ecg_g_10 = Movie(channel="extra_ecg_g_10", play="gui/def72.webm")
#    image extra_ecg_g_11 = Movie(channel="extra_ecg_g_11", play="gui/def72.webm")
#    image extra_ecg_g_12 = Movie(channel="extra_ecg_g_12", play="gui/def72.webm")
#    image extra_ecg_g_13 = Movie(channel="extra_ecg_g_13", play="gui/def72.webm")
#    image extra_ecg_g_14 = Movie(channel="extra_ecg_g_14", play="gui/def72.webm")
#    image extra_ecg_g_15 = Movie(channel="extra_ecg_g_15", play="gui/def72.webm")
#    image extra_ecg_g_16 = Movie(channel="extra_ecg_g_16", play="gui/def72.webm")
#    image extra_ecg_g_17 = Movie(channel="extra_ecg_g_17", play="gui/def72.webm")
#    image extra_ecg_g_18 = Movie(channel="extra_ecg_g_18", play="gui/def72.webm")
#    image extra_ecg_g_19 = Movie(channel="extra_ecg_g_19", play="gui/def72.webm")
#    image extra_ecg_y_1 = Movie(channel="extra_ecg_y_1", play="gui/def72.webm")
#    image extra_ecg_y_2 = Movie(channel="extra_ecg_y_2", play="gui/def72.webm")
#    image extra_ecg_y_3 = Movie(channel="extra_ecg_y_3", play="gui/def72.webm")
#    image extra_ecg_y_4 = Movie(channel="extra_ecg_y_4", play="gui/def72.webm")
#    image extra_ecg_y_5 = Movie(channel="extra_ecg_y_5", play="gui/def72.webm")
#    image extra_ecg_y_6 = Movie(channel="extra_ecg_y_6", play="gui/def72.webm")
#    image extra_ecg_y_7 = Movie(channel="extra_ecg_y_7", play="gui/def72.webm")
#    image extra_ecg_y_8 = Movie(channel="extra_ecg_y_8", play="gui/def72.webm")
#    image extra_ecg_h_1 = Movie(channel="extra_ecg_h_1", play="gui/def72.webm")
#    image extra_ecg_h_2 = Movie(channel="extra_ecg_h_2", play="gui/def72.webm")
#    image extra_ecg_h_3 = Movie(channel="extra_ecg_h_3", play="gui/def72.webm")
#    image extra_ecg_h_4 = Movie(channel="extra_ecg_h_4", play="gui/def72.webm")
#    image extra_ecg_h_5 = Movie(channel="extra_ecg_h_5", play="gui/def72.webm")
#    image extra_ecg_h_6 = Movie(channel="extra_ecg_h_6", play="gui/def72.webm")
#    image extra_ecg_h_7 = Movie(channel="extra_ecg_h_7", play="gui/def72.webm")
#    image extra_ecg_h_8 = Movie(channel="extra_ecg_h_8", play="gui/def72.webm")

##############################################################################
# 대사 화면
#
# ADV모드 대사를 표시할 때 사용하는 스크린.
# http://www.renpy.org/doc/html/screen_special.html#say

screen say:

    # side_image 와 two_window 의 기본값
    default side_image = None
    default two_window = False

    # 창을 1개 사용할지, 2개 사용할지 결정합니다.
    if not two_window:

        # 창을 1개 쓰는 대사창
        window:
            id "window"
            has vbox:
                style "say_vbox"

            if who:
                text who id "who"

            text what id "what"

    else:

        # 이름과 대사, 창을 2개 쓰는 대사창
        vbox:
            style "say_two_window_vbox"

            if who:
                window:
                    style "say_who_window"

                    text who:
                        id "who"

            window:
                id "window"

                has vbox:
                    style "say_vbox"

                text what id "what"

    # 사이드 이미지가 있다면 텍스트 위에 표시한다.
    if side_image:
        add side_image
    else:
        add SideImage() xalign 0.0 yalign 1.0

    # Use the quick menu.
    use quick_menu


##############################################################################
# 선택지 화면
#
# 게임 내 선택지를 표시할 때 사용하는 스크린.
# http://www.renpy.org/doc/html/screen_special.html#choice

    



screen choice:

    window:
        style "menu_window"
        xalign 0.5
        yalign 0.5

        
        if testmode == False:
            add 'gui/choice/choice_bg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
            add 'gui/quickbutton/tray.png' xpos 1015 ypos 555
    
            imagebutton idle 'gui/quickbutton/btn4blank.png' hover 'gui/quickbutton/btn4blank.png' action ShowMenu('noskip') xalign 0.0 yalign 0.0 xpos 1076 ypos 610
            
            hbox:
                style_group "quick"
                spacing 5
                xalign 0.0
                yalign 0.0
                xpos 1016
                ypos 546
                vbox:
                    spacing 5
                    xalign 0.0
                    yalign 0.0
                    imagebutton idle 'gui/quickbutton/btn1_idle.png' hover 'gui/quickbutton/btn1_hover.png' action ShowMenu("text_history") xalign 0.5 yalign 0.5
                    imagebutton idle 'gui/quickbutton/btn2_idle.png' hover 'gui/quickbutton/btn2_hover.png' action renpy.curried_call_in_new_context("_hide_windows") xalign 0.5 yalign 0.5
                vbox:
                    spacing 5
                    xalign 0.0
                    yalign 0.0
                    if preferences.afm_enable == True:
                        imagebutton idle 'gui/quickbutton/btn3_hover.png' hover 'gui/quickbutton/btn3_hover.png' action Preference("auto-forward", "toggle") xalign 0.5 yalign 0.5
                    else:
                        imagebutton idle 'gui/quickbutton/btn3_idle.png' hover 'gui/quickbutton/btn3_idle.png' action Preference("auto-forward", "toggle") xalign 0.5 yalign 0.5
                    imagebutton idle 'gui/quickbutton/btn4_idle.png' hover 'gui/quickbutton/btn4_hover.png' action Skip() xalign 0.5 yalign 0.5
                vbox:
                    spacing 5
                    xalign 0.0
                    yalign 0.0
                    imagebutton idle 'gui/quickbutton/btn5_idle.png' hover 'gui/quickbutton/btn5_hover.png' action QuickSave() xalign 0.5 yalign 0.5
                    imagebutton idle 'gui/quickbutton/btn6_idle.png' hover 'gui/quickbutton/btn6_hover.png' action QuickLoad() xalign 0.5 yalign 0.5

            imagebutton idle 'gui/quickbutton/btnopen_idle.png' hover 'gui/quickbutton/btnopen_hover.png' action ShowMenu("navi") xalign 1.0 yalign 0.5 xpos 1280 ypos 360
        else:
            add 'gui/testui3.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0

        #else:
        #    imagebutton idle 'gui/testui4.png' hover 'gui/testui5.png' action ShowMenu("main_menu") xalign 1.0 yalign 0.5 xpos 1255 ypos 360
        vbox:
            style "menu"
            
            if testmode == False:
                xalign 0.5
                yalign 1.0
                xpos 640
                ypos 500
                spacing 0
            else:
                xalign 0.5
                yalign 0.5
                xpos 640
                ypos 360
                spacing 6


            for caption, action, chosen in items:

                if action:
                    window:
                        background None
                        xalign 0.5
                        yalign 0.5
                        if testmode == False:
                            xsize 685
                            ysize 112
                        else:
                            xsize 937
                            ysize 39
                        left_padding 0
                        right_padding 0
                        top_padding 0
                        bottom_padding 0
                        if testmode == False:
                            imagebutton action action idle 'gui/choice/choice_idle.png' hover 'gui/choice/choice_hover.png'
                            label caption style "menu_choice" text_size 30 text_font "fonts/NanumSquareB.ttf"
                        else:
                            imagebutton action action idle 'gui/testui1.png' hover 'gui/testui2.png'
                            label caption style "menu_choice" text_size 24

                else:
                    text caption style "menu_caption"
            #if testmode != False:
            #    text "{alpha=0.5}테스트용 빌드에서만 보이는 화면입니다. 실제 출시되는 버전에서는 옵션 없이 처음부터 바로 시작됩니다.{/alpha}" xalign 0.5

init -2:
    $ config.narrator_menu = True

    style menu_window is default

    style menu_choice is button_text:
        clear

    style menu_choice_button is button:
        xminimum int(config.screen_width * 0.75)
        xmaximum int(config.screen_width * 0.75)


##############################################################################
# 텍스트 입력 화면
#
# renpy.input을 나타낼 때 사용하는 스크린.
# http://www.renpy.org/doc/html/screen_special.html#input

screen input:

    window style "input_window":
        has vbox

        text prompt style "input_prompt"
        input id "input" style "input_text"

    use quick_menu

##############################################################################
# 비주얼노벨 대사 화면
#
# NVL모드의 대사와 선택지를 나타낼 때 사용하는 스크린.
# http://www.renpy.org/doc/html/screen_special.html#nvl

screen nvl:

    window:
        style "nvl_window"

        has vbox:
            style "nvl_vbox"

        # 대사를 표시한다.
        for who, what, who_id, what_id, window_id in dialogue:
            window:
                id window_id

                has hbox:
                    spacing 10

                if who is not None:
                    text who id who_id

                text what id what_id

        # 선택지가 있다면 선택지를 나타낸다.
        if items:

            vbox:
                id "menu"

                for caption, action, chosen in items:

                    if action:

                        button:
                            style "nvl_menu_choice_button"
                            action action

                            text caption style "nvl_menu_choice"

                    else:

                        text caption style "nvl_dialogue"

    add SideImage() xalign 0.0 yalign 1.0

    use quick_menu

##############################################################################
# 메인 메뉴 화면
#
# 렌파이 게임이 처음 시작되었을 때 나타나는 메인 메뉴를 표시하는 스크린
# http://www.renpy.org/doc/html/screen_special.html#main-menu




init -2:
    
    # 모든 메인 메뉴 버튼이 같은 크기가 되도록 한다.
    style mm_button:
        size_group "mm"
    


    if persistent.uihigh == 1:
        transform imgtrans2:
            on show:
                xpos 1280
                ypos 0
                alpha 0.0
                pause 0.0
                easein_expo .7 xpos -1 ypos 0 alpha 1.0
        transform imgtransnewbg:
            on show:
                xpos 1280
                ypos 0
                alpha 0.0
                pause 0.1
                easein_expo .7 xpos -1 ypos 0 alpha 1.0

        transform btntrans1:
            on show:
                xalign 1.0
                yalign 1.0
                xpos 0
                ypos 0
                
                alpha 0.0
                pause 0.0
                easein_expo .7 xpos 640 ypos 360 alpha 1.0
        
        transform btntrans2:
            on show:
                xalign 0
                yalign 1.0
                xpos 1280
                ypos 0
                
                alpha 0.0
                pause 0.1
                easein_expo .7 xpos 640 ypos 360 alpha 1.0
        
        transform btntrans3:
            on show:
                xalign 1.0
                yalign 0
                xpos 0
                ypos 720
                
                alpha 0.0
                pause 0.2
                easein_expo .7 xpos 640 ypos 360 alpha 1.0
        
        transform btntrans4:
            on show:
                xalign 0
                yalign 0
                xpos 1280
                ypos 720
                
                alpha 0.0
                pause 0.3
                easein_expo .7 xpos 640 ypos 360 alpha 1.0
        
        transform windowtrans:
            on show:
                xalign 0.0
                yalign 0.0
                xpos -1280
                ypos 0
                alpha 0.0
                easein_expo .7 xpos 0 ypos 0 alpha 1.0
            on hide:
                xalign 0.0
                yalign 0.0
                xpos 0
                ypos 0
                alpha 1.0
                ease_cubic .7 xpos -1280 ypos 0 alpha 0.0


        transform imgtrans1:
            on show:
                xpos 0
                ypos 720
                alpha 0.0
                ease_cubic .7 xpos 0 ypos 0 alpha 1
        
        transform crosstrans:
            on show:
                xalign 0.5
                yalign 0.5
                xpos 1920
                ypos 360
                
                alpha 0
                pause 0.0
                easein_expo .7  alpha 1.0 xpos 640
        transform btntrans5:
            on show:
                xpos 640
                ypos 360
                xalign 0.5
                yalign 0.5
                alpha 0
                zoom 0.5
                pause 0.1
                ease_back .7 zoom 1.0 alpha 1.0

        transform btntrans6:
            on show:
                alpha 1.0
                ease_back .7 alpha 0.0
        
        transform btntrans7:
            on show:
                xpos 640
                ypos 360
                zoom 0.5
                alpha 0
                pause 0.1
                ease_back .7 zoom 1.0 alpha 1.0
        transform sidebtntrans1:
            on show:
                xpos 1280
                ypos 556
                alpha 0
                pause 0.1
                ease_back .7 xpos 1096 alpha 1.0
        transform sidebtntrans2:
            on show:
                xpos 1280
                ypos 627
                alpha 0
                pause 0.2
                ease_back .7 xpos 1096 alpha 1.0

        transform menutrans:
            on replace:
                alpha 0.0
                ease_back .7 alpha 1.0

        transform maintrans:
            on show:
                xpos 640
                ypos 360
                xalign 0.5
                yalign 0.5
                alpha 0.3
                pause 0.6
                ease_cubic .6 alpha 1.0 
                pause 0.6
                ease_cubic .6 alpha 0.3
                
                repeat


        transform maintagtrans1:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 51
                ypos 544
                alpha 0.0
                pause 2.6
                ease_cubic 1.5 xpos 51 ypos 394 alpha 1.0


        transform maintagtrans2:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 234
                ypos 130
                alpha 0.0
                pause 2.3
                ease_cubic 1.5 xpos 234 ypos -2 alpha 1.0

        transform menutagtrans2:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 234
                ypos 130
                alpha 0.0
                pause 0.2
                ease_cubic 1.5 xpos 234 ypos -2 alpha 1.0

        transform maintagtrans3:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 794
                ypos 720
                alpha 0.0
                pause 2.6
                ease_cubic 1.5 xpos 794 ypos 580 alpha 1.0

        transform mainbtntrans1:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 48
                ypos 197
                alpha 0.0
                pause 2.4
                ease_cubic 1.5 xpos 48 ypos 67 alpha 1.0

        transform mainbtntrans2:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 48
                ypos 281
                alpha 0.0
                pause 2.5
                ease_cubic 1.5 xpos 48 ypos 151 alpha 1.0

        transform mainbtntrans3:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 1130
                ypos 197
                alpha 0.0
                pause 2.4
                ease_cubic 1.5 xpos 1130 ypos 67 alpha 1.0

        transform mainbtntrans4:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 1130
                ypos 281
                alpha 0.0
                pause 2.5
                ease_cubic 1.5 xpos 1130 ypos 151 alpha 1.0


        transform mainbtntrans5:
            on show:
                xalign 0.5
                yalign 0.5
                xpos 1182
                ypos 381
                alpha 0.0
                pause 2.4
                zoom 0.1
                ease_cubic 1.5 alpha 1.0 zoom 1.0

        transform mainbgtrans1:
            on show:
                xalign 0.5
                yalign 0.5
                xpos 640
                ypos 460
                alpha 0.0
                rotate 50
                #size (1920,1080)
                zoom 3.0
                ease_cubic 3.1 xpos 640 ypos 360 alpha 1.0 rotate 0 zoom 1.0
        
        transform mainbgtrans1_:
            on show:
                xpos 9999
                pause 3.1
                xalign 0.0
                yalign 0.0
                xpos 0
                ypos 0

        transform mainbgtrans2:
            on show:
                xalign 0.5
                yalign 0.5
                xpos 640
                ypos 460
                zoom 1.3
                alpha 0.0
                ease_cubic 2.1 xpos 640 ypos 360 alpha 1.0 zoom 1.0

        transform menubgtrans1:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 0
                ypos 1020
                alpha 0.0
                pause 0.0
                ease_cubic 0.9 xpos 0 ypos 0 alpha 1.0

        transform menubgtrans2:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 0
                ypos 1020
                alpha 0.0
                pause 0.1
                ease_cubic 0.9 xpos 0 ypos 0 alpha 1.0

        transform menubtntrans1:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 48
                ypos 197
                alpha 0.0
                pause 0.3
                ease_cubic 1.5 xpos 48 ypos 67 alpha 1.0

        transform menubtntrans2:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 48
                ypos 281
                alpha 0.0
                pause 0.4
                ease_cubic 1.5 xpos 48 ypos 151 alpha 1.0

        transform menubtntrans3:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 1130
                ypos 197
                alpha 0.0
                pause 0.3
                ease_cubic 1.5 xpos 1130 ypos 67 alpha 1.0

        transform menubtntrans4:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 1130
                ypos 281
                alpha 0.0
                pause 0.4
                ease_cubic 1.5 xpos 1130 ypos 151 alpha 1.0

        transform menuclosetrans:
            on replace:
                xalign 0.5
                yalign 0.0
                xpos 640
                ypos 80
                alpha 0.0
                pause 0.5
                ease_cubic 1.5 xpos 640 ypos 0 alpha 1.0

        transform menubbtntrans1:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 0
                ypos 501
                alpha 0.0
                pause 0.6
                ease_cubic 1.5 xpos 0 ypos 301 alpha 1.0
        transform menubbtntrans2:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 299
                ypos 501
                alpha 0.0
                pause 0.7
                ease_cubic 1.5 xpos 299 ypos 301 alpha 1.0
        transform menubbtntrans3:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 531
                ypos 501
                alpha 0.0
                pause 0.8
                ease_cubic 1.5 xpos 531 ypos 301 alpha 1.0
        transform menubbtntrans4:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 767
                ypos 501
                alpha 0.0
                pause 0.9
                ease_cubic 1.5 xpos 767 ypos 301 alpha 1.0
        transform menubbtntrans5:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 997
                ypos 501
                alpha 0.0
                pause 1.0
                ease_cubic 1.5 xpos 997 ypos 301 alpha 1.0

        transform privacytrans:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 1113
                ypos 720
                alpha 0.0
                pause 1.1
                ease_cubic 1.5 xpos 1113 ypos 657 alpha 1.0

        transform mainblur:
            on show:
                xpos 0
                ypos 0
                alpha 0.0
                linear .4 xpos 0 ypos 0 alpha 1.0
            on hide:
                xpos 0
                ypos 0
                alpha 1.0
                linear .4 xpos 0 ypos 0 alpha 0.0

        transform notifytrans:
            on show:
                xalign 0.5
                yalign 0.0
                xpos 1064
                ypos 520
                alpha 0.0
                zoom 0.9
                easein_expo .7 ypos 420 alpha 1 zoom 1.0
            on hide:
                ease_cubic .3 alpha 0.0

        transform notifytrans_old:
            on show:
                xalign 0.5
                yalign 0.0
                xpos 1093
                ypos 605
                alpha 0.0
                zoom 0.9
                easein_expo .7 ypos 505 alpha 1 zoom 1.0
            on hide:
                ease_cubic .3 alpha 0.0

        transform skiptrans:
            on show:
                xpos 0
                ypos 0
                alpha 0.0
                linear .2 alpha 1.0
            on hide:
                xpos 0
                ypos 0
                alpha 1.0
                linear .2 alpha 0.0


        transform yesnotrans_1:
            on show:
                xalign 0
                yalign 0
                xpos -1280
                ypos 0
                alpha 0.0
                easein_expo .7 xpos 0 ypos 0 alpha 1.0
            on hide:
                xalign 0
                yalign 0
                xpos 0
                ypos 0
                alpha 1.0
                pause 0.1
                ease_cubic .7 xpos -1280 ypos 0 alpha 0.0
        transform yesnotrans_2:
            on show:
                xalign 0
                yalign 1.0
                xpos -600
                ypos 524
                alpha 0.0
                easein_expo .7 xpos 63 ypos 524 alpha 1.0
            on hide:
                xalign 0
                yalign 1.0
                xpos 63
                ypos 524
                alpha 1.0
                pause 0.1
                ease_cubic .7 xpos -600 ypos 524 alpha 0.0
        transform yesnotrans_3:
            on show:
                xalign 0
                yalign 0
                xpos 57
                ypos 772
                alpha 0.0
                easein_expo .7 xpos 57 ypos 572 alpha 1.0
            on hide:
                xalign 0
                yalign 0
                xpos 57
                ypos 572
                alpha 1.0
                pause 0.1
                ease_cubic .7 xpos 57 ypos 772 alpha 0.0
        transform yesnotrans_4:
            on show:
                xalign 0
                yalign 0
                xpos 180
                ypos 772
                alpha 0.0
                pause 0.1
                easein_expo .7 xpos 180 ypos 572 alpha 1.0
            on hide:
                xalign 0
                yalign 0
                xpos 180
                ypos 572
                alpha 1.0
                pause 0.0
                ease_cubic .7 xpos 180 ypos 772 alpha 0.0
        
        transform voicetrans_bg:
            on show:
                xpos 0
                ypos 720
                alpha 0.0
                ease_cubic .7 xpos 0 ypos 0 alpha 1.0
            on hide:
                xpos 0
                ypos 0
                alpha 1.0
                pause 0.2
                ease_cubic .7 xpos 0 ypos 720 alpha 0.0
        transform voicetrans_close:
            on show:
                xpos 1009
                ypos 576
                alpha 0.0
                pause 0.1
                ease_cubic .7 xpos 1009 ypos 376 alpha 1.0
            on hide:
                xpos 1009
                ypos 376
                alpha 1.0
                pause 0.1
                ease_cubic .7 xpos 1009 ypos 576 alpha 0.0
        transform voicetrans_bar:
            on show:
                xpos 864
                ypos 697
                alpha 0.0
                pause 0.2
                ease_cubic .7 xpos 864 ypos 497 alpha 1.0
            on hide:
                xpos 864
                ypos 497
                alpha 1.0
                ease_cubic .7 xpos 864 ypos 697 alpha 0.0

        transform helptrans_bg:
            on show:
                xpos 0
                ypos 720
                alpha 0.0
                ease_cubic .7 xpos 0 ypos 0 alpha 1.0
            on hide:
                xpos 0
                ypos 0
                alpha 1.0
                pause 0.2
                ease_cubic .7 xpos 0 ypos 720 alpha 0.0
        transform helptrans:
            on show:
                xpos 0
                ypos 200
                alpha 0.0
                pause 0.1
                ease_cubic .7 xpos 0 ypos 0 alpha 1.0
            on hide:
                xpos 0
                ypos 0
                alpha 1.0
                pause 0.1
                ease_cubic .7 xpos 0 ypos 200 alpha 0.0
        transform helptrans_icon:
            on show:
                xpos 1133
                ypos 765
                alpha 0.0
                pause 0.2
                ease_cubic .7 xpos 1133 ypos 565 alpha 1.0
            on hide:
                xpos 1133
                ypos 565
                alpha 1.0

                ease_cubic .7 xpos 1133 ypos 765 alpha 0.0
        transform btnzoomtr:
            xalign 0.5
            yalign 0.5
            xpos 0.5
            ypos 0.5
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
        transform icon11tr:
            xalign 0.5
            yalign 0.5
            xpos 38
            ypos 20
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
        transform icon12tr:
            xalign 0.5
            yalign 0.5
            xpos 38
            ypos 34
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
        transform icon13tr:
            xalign 0.5
            yalign 0.5
            xpos 34
            ypos 50
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
        transform icon3tr:
            xalign 0.5
            yalign 0.5
            xpos 44
            ypos 32
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
        transform icon51tr:
            xalign 0.5
            yalign 0.5
            xpos 24
            ypos 38
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
        transform icon52tr:
            xalign 0.5
            yalign 0.5
            xpos 52
            ypos 34
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
    #0.10

        transform one1:
            xalign 0.5
            yalign 0.5
            xpos 0.76
            ypos 0.5
            alpha 0.0
            #pause 0.2
            easein_cubic .7 alpha 1.0 xpos 0.24
            easein_cubic .3 alpha 0.0
            pause 0.2
            repeat
        transform one2:
            xalign 0.5
            yalign 0.5
            xpos 0.24
            ypos 0.5
            alpha 0.0
            #pause 0.2
            easein_cubic .7 alpha 1.0 xpos 0.76
            easein_cubic .3 alpha 0.0
            pause 0.2
            repeat
        transform one3:
            xalign 0.5
            yalign 0.5
            xpos 0.5
            ypos 0.24
            alpha 0.0
            #pause 0.2
            easein_cubic .7 alpha 1.0 ypos 0.76
            easein_cubic .3 alpha 0.0
            pause 0.2
            repeat
        transform one4:
            xalign 0.5
            yalign 0.5
            xpos 0.5
            ypos 0.76
            alpha 0.0
            #pause 0.2
            easein_cubic .7 alpha 1.0 ypos 0.24
            easein_cubic .3 alpha 0.0
            pause 0.2
            repeat

        transform ecgthumbtrans:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 0
                ypos -40
                alpha 0.0
                easein_cubic .7 ypos 0 alpha 1.0
            on hide:
                easein_cubic .7 ypos 40 alpha 0.0
    else:
        transform imgtrans2:
            on show:
                xpos 20
                ypos 0
                linear .2 xpos 0
        transform imgtransnewbg:
            on show:
                xpos 20
                ypos 0
                linear .2 xpos 0

        transform btntrans1:
            on show:
                xalign 1.0
                yalign 1.0
                xpos 660
                ypos 360
                linear .2 xpos 640
        
        transform btntrans2:
            on show:
                xalign 0
                yalign 1.0
                xpos 660
                ypos 360
                linear .2 xpos 640
        
        transform btntrans3:
            on show:
                xalign 1.0
                yalign 0
                xpos 660
                ypos 360
                linear .2 xpos 640
        
        transform btntrans4:
            on show:
                xalign 0
                yalign 0
                xpos 660
                ypos 360
                linear .2 xpos 640

        transform windowtrans:
            on show:
                xalign 0.0
                yalign 0.0
                xpos -20
                ypos 0
                linear .2 xpos 0
            on hide:
                alpha 1.0
                linear .2 alpha 0.0


        transform imgtrans1:
            on show:
                xpos 0
                ypos 0


        transform crosstrans:
            on show:
                xalign 0.5
                yalign 0.5
                xpos 640
                ypos 360

        transform btntrans5:
            on show:
                xalign 0.5
                yalign 0.5
                xpos 660
                ypos 360
                linear .2 xpos 640

        transform btntrans6:
            on show:
                alpha 1.0
                linear .2 alpha 0.0
        
        transform btntrans7:
            on show:
                xpos 640
                ypos 360

        transform sidebtntrans1:
            on show:
                xpos 1096
                ypos 556

        transform sidebtntrans2:
            on show:
                xpos 1096
                ypos 627

        transform menutrans:
            on replace:
                alpha 0.0
                ease_back .7 alpha 1.0


        transform maintagtrans1:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 51
                ypos 544
                alpha 0.0
                pause 2.6
                ease_cubic 1.5 xpos 51 ypos 394 alpha 1.0


        transform maintagtrans2:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 234
                ypos 130
                alpha 0.0
                pause 2.3
                ease_cubic 1.5 xpos 234 ypos -2 alpha 1.0

        transform menutagtrans2:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 234
                ypos -2

        transform maintagtrans3:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 794
                ypos 720
                alpha 0.0
                pause 2.6
                ease_cubic 1.5 xpos 794 ypos 580 alpha 1.0

        transform mainbtntrans1:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 48
                ypos 197
                alpha 0.0
                pause 2.4
                ease_cubic 1.5 xpos 48 ypos 67 alpha 1.0

        transform mainbtntrans2:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 48
                ypos 281
                alpha 0.0
                pause 2.5
                ease_cubic 1.5 xpos 48 ypos 151 alpha 1.0

        transform mainbtntrans3:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 1130
                ypos 197
                alpha 0.0
                pause 2.4
                ease_cubic 1.5 xpos 1130 ypos 67 alpha 1.0

        transform mainbtntrans4:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 1130
                ypos 281
                alpha 0.0
                pause 2.5
                ease_cubic 1.5 xpos 1130 ypos 151 alpha 1.0


        transform mainbtntrans5:
            on show:
                xalign 0.5
                yalign 0.5
                xpos 1182
                ypos 381
                alpha 0.0
                pause 2.4
                zoom 0.1
                ease_cubic 1.5 alpha 1.0 zoom 1.0

        transform mainbgtrans1:
            on show:
                xalign 0.5
                yalign 0.5
                xpos 640
                ypos 460
                alpha 0.0
                rotate 50
                #size (1920,1080)
                zoom 3.0
                ease_cubic 3.1 xpos 640 ypos 360 alpha 1.0 rotate 0 zoom 1.0
        
        transform mainbgtrans1_:
            on show:
                xpos 9999
                pause 3.1
                xalign 0.0
                yalign 0.0
                xpos 0
                ypos 0
        if renpy.ios == True:
            transform mainbgtrans2:
                on show:
                    xalign 0.5
                    yalign 0.5
                    xpos 640
                    ypos 460
                    zoom 1.3
                    alpha 0.0
                    ease_cubic 2.1 xpos 640 ypos 360 alpha 1.0 zoom 1.001
        else:
            transform mainbgtrans2:
                on show:
                    xalign 0.5
                    yalign 0.5
                    xpos 640
                    ypos 460
                    zoom 1.3
                    alpha 0.0
                    ease_cubic 2.1 xpos 640 ypos 360 alpha 1.0 zoom 1.0

        transform menubgtrans1:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 0
                ypos 0

        transform menubgtrans2:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 0
                ypos 0

        transform menubtntrans1:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 48
                ypos 67

        transform menubtntrans2:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 48
                ypos 151

        transform menubtntrans3:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 1130
                ypos 67

        transform menubtntrans4:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 1130
                ypos 151

        transform menuclosetrans:
            on replace:
                xalign 0.5
                yalign 0.0
                xpos 640
                ypos 40
                alpha 0.0
                linear .2 xpos 640 ypos 0 alpha 1.0

        transform menubbtntrans1:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 0
                ypos 341
                alpha 0.0
                pause 0.02
                linear .2 xpos 0 ypos 301 alpha 1.0
        transform menubbtntrans2:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 299
                ypos 341
                alpha 0.0
                pause 0.04
                linear .2 xpos 299 ypos 301 alpha 1.0
        transform menubbtntrans3:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 531
                ypos 341
                alpha 0.0
                pause 0.06
                linear .2 xpos 531 ypos 301 alpha 1.0
        transform menubbtntrans4:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 767
                ypos 341
                alpha 0.0
                pause 0.08
                linear .2 xpos 767 ypos 301 alpha 1.0
        transform menubbtntrans5:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 997
                ypos 341
                alpha 0.0
                pause 0.1
                linear .2 xpos 997 ypos 301 alpha 1.0

        transform privacytrans:
            on replace:
                xalign 0.0
                yalign 0.0
                xpos 1113
                ypos 677
                alpha 0.0
                pause 0.1
                linear .2 xpos 1113 ypos 657 alpha 1.0

        transform mainblur:
            on show:
                xpos 0
                ypos 0
                alpha 0.0
                linear .4 xpos 0 ypos 0 alpha 1.0
            on hide:
                xpos 0
                ypos 0
                alpha 1.0
                linear .4 xpos 0 ypos 0 alpha 0.0

        transform notifytrans:
            on show:
                xalign 0.5
                yalign 0.0
                xpos 1064
                ypos 440
                alpha 0.0
                linear .2 ypos 420 alpha 1
            on hide:
                linear .2 alpha 0.0

        transform notifytrans_old:
            on show:
                xalign 0.5
                yalign 0.0
                xpos 1093
                ypos 525
                alpha 0.0
                linear .2 ypos 505 alpha 1
            on hide:
                linear .2 alpha 0.0

        transform skiptrans:
            on show:
                xpos 0
                ypos 0
                alpha 0.0
                linear .2 alpha 1.0
            on hide:
                xpos 0
                ypos 0
                alpha 1.0
                linear .2 alpha 0.0


        transform yesnotrans_1:
            on show:
                xalign 0
                yalign 0
                xpos -20
                ypos 0
                alpha 0.0
                linear .2 xpos 0 alpha 1.0
            on hide:
                xalign 0
                yalign 0
                xpos 0
                ypos 0
                alpha 1.0
                linear .2 alpha 0.0
        transform yesnotrans_2:
            on show:
                xalign 0
                yalign 1.0
                xpos 43
                ypos 524
                alpha 0.0
                linear .2 xpos 63 alpha 1.0
            on hide:
                xalign 0
                yalign 1.0
                xpos 63
                ypos 524
                alpha 1.0
                linear .2 alpha 0.0
        transform yesnotrans_3:
            on show:
                xalign 0
                yalign 0
                xpos 57
                ypos 572
            on hide:
                xalign 0
                yalign 0
                xpos 57
                ypos 572
                alpha 1.0
                linear .2 alpha 0.0
        transform yesnotrans_4:
            on show:
                xalign 0
                yalign 0
                xpos 180
                ypos 572
            on hide:
                xalign 0
                yalign 0
                xpos 180
                ypos 572
                alpha 1.0
                linear .2 alpha 0.0
        

        transform voicetrans_bg:
            on show:
                xpos 0
                ypos 20
                alpha 0.0
                linear .2 ypos 0 alpha 1.0
            on hide:
                xpos 0
                ypos 0
                alpha 1.0
                linear .2 ypos 20 alpha 0.0
        transform voicetrans_close:
            on show:
                xpos 1009
                ypos 396
                alpha 0.0
                linear .2 ypos 376 alpha 1.0
            on hide:
                xpos 1009
                ypos 376
                alpha 1.0
                linear .2 ypos 396 alpha 0.0
        transform voicetrans_bar:
            on show:
                xpos 864
                ypos 497
                alpha 0.0
                linear .2 alpha 1.0
            on hide:
                xpos 864
                ypos 497
                linear .2 alpha 0.0

        transform helptrans_bg:
            on show:
                xpos 0
                ypos 0
                alpha 0.0
                linear .2 alpha 1.0
            on hide:
                xpos 0
                ypos 0
                alpha 1.0
                linear .2 alpha 0.0
        transform helptrans:
            on show:
                xpos 0
                ypos 0
                alpha 0.0
                linear .2 alpha 1.0
            on hide:
                xpos 0
                ypos 0
                alpha 1.0
                linear .2 alpha 0.0
        transform helptrans_icon:
            on show:
                xpos 1133
                ypos 565
                alpha 0.0
                linear .2 xpos 1133 ypos 565 alpha 1.0
            on hide:
                xpos 1133
                ypos 565
                alpha 1.0

                linear .2 xpos 1133 ypos 565 alpha 0.0


        transform btnzoomtr:
            xalign 0.5
            yalign 0.5
            xpos 0.5
            ypos 0.5
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
        transform icon11tr:
            xalign 0.5
            yalign 0.5
            xpos 38
            ypos 20
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
        transform icon12tr:
            xalign 0.5
            yalign 0.5
            xpos 38
            ypos 34
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
        transform icon13tr:
            xalign 0.5
            yalign 0.5
            xpos 34
            ypos 50
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
        transform icon3tr:
            xalign 0.5
            yalign 0.5
            xpos 44
            ypos 32
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
        transform icon51tr:
            xalign 0.5
            yalign 0.5
            xpos 24
            ypos 38
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
        transform icon52tr:
            xalign 0.5
            yalign 0.5
            xpos 52
            ypos 34
            alpha 1.0
            #pause 0.2
            easein_cubic .3 zoom 0.5 alpha 0.7
            easein_back .3 zoom 1.0 alpha 1.0
            pause 0.6
            repeat
    #0.10

        transform one1:
            xalign 0.5
            yalign 0.5
            xpos 0.76
            ypos 0.5
            alpha 0.0
            #pause 0.2
            easein_cubic .7 alpha 1.0 xpos 0.24
            easein_cubic .3 alpha 0.0
            pause 0.2
            repeat
        transform one2:
            xalign 0.5
            yalign 0.5
            xpos 0.24
            ypos 0.5
            alpha 0.0
            #pause 0.2
            easein_cubic .7 alpha 1.0 xpos 0.76
            easein_cubic .3 alpha 0.0
            pause 0.2
            repeat
        transform one3:
            xalign 0.5
            yalign 0.5
            xpos 0.5
            ypos 0.24
            alpha 0.0
            #pause 0.2
            easein_cubic .7 alpha 1.0 ypos 0.76
            easein_cubic .3 alpha 0.0
            pause 0.2
            repeat
        transform one4:
            xalign 0.5
            yalign 0.5
            xpos 0.5
            ypos 0.76
            alpha 0.0
            #pause 0.2
            easein_cubic .7 alpha 1.0 ypos 0.24
            easein_cubic .3 alpha 0.0
            pause 0.2
            repeat

        transform ecgthumbtrans:
            on show:
                xalign 0.0
                yalign 0.0
                xpos 0
                ypos -27
                alpha 0.0
                linear .2 ypos 0 alpha 1.0
            on hide:
                linear .2 ypos 27 alpha 0.0
        


    





screen main_menu_menu:

    tag menu
    
    modal True
    #tag menu

    ############### 추후 주석 수정 요망 (PC에서 모바일 아이콘 관련)
    if persistent.gameend == 1:
        if persistent.giveher == 1:
            if renpy.android == True or renpy.ios == True:
                add 'gui/blur/0/android/main.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
            else:
                add 'gui/blur/0/steam/main.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
        else:
            if renpy.android == True or renpy.ios == True:
                add 'gui/blur/1/android/main.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
            else:
                add 'gui/blur/1/steam/main.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
    else:
        #add 'gui/blur/0/steam/main.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
        if renpy.android == True or renpy.ios == True:
            add 'gui/blur/0/android/main.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
        else:
            add 'gui/blur/0/steam/main.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
    
    add 'gui/main/menu/front_1.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at menubgtrans1
    add 'gui/main/menu/front_2.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at menubgtrans2
    imagebutton idle 'gui/main/main/tag_2.png' xalign 0.0 yalign 0.0 xpos 234 ypos -2 at menutagtrans2
    if renpy.android == True or renpy.ios == True:
        imagebutton idle 'gui/main/menu/close.png' hover 'gui/main/menu/close_.png' action Return() xalign 0.0 yalign 0.0 xpos 0 ypos 0 at menuclosetrans
    else:
        imagebutton idle 'gui/main/menu/close_pc.png' hover 'gui/main/menu/close_pc_.png' action Return() xalign 0.0 yalign 0.0 xpos 0 ypos 0 at menuclosetrans

    ############### 추후 주석 수정 요망 (PC에서 모바일 아이콘 관련)
    #imagebutton idle 'gui/main/menu/btn_1steam.png' hover 'gui/main/menu/btn_1steam_.png' action OpenURL("https://store.steampowered.com/app/1173010/Flowers_Blooming_at_the_End_of_Summer/") xalign 0.0 yalign 0.0 xpos 48 ypos 67 at menubtntrans1 
    imagebutton idle 'gui/main/menu/btn_1.png' hover 'gui/main/menu/btn_1_.png' action OpenURL("https://twitter.com/MidnightWorks__") xalign 0.0 yalign 0.0 xpos 48 ypos 67 at menubtntrans1
    imagebutton idle 'gui/main/menu/btn_2.png' hover 'gui/main/menu/btn_2_.png' action OpenURL("https://www.youtube.com/c/MidnightWorks") xalign 0.0 yalign 0.0 xpos 48 ypos 151 at menubtntrans2
    imagebutton idle 'gui/main/menu/btn_3.png' hover 'gui/main/menu/btn_3_.png' action OpenURL("https://blog.naver.com/midnightworks") xalign 0.0 yalign 0.0 xpos 1130 ypos 67 at menubtntrans3
    imagebutton idle 'gui/main/menu/btn_4.png' hover 'gui/main/menu/btn_4_.png' action OpenURL("https://cafe.naver.com/midnightworks") xalign 0.0 yalign 0.0 xpos 1130 ypos 151 at menubtntrans4
    
    imagebutton idle 'gui/main/menu/bbtn_1.png' hover 'gui/main/menu/bbtn_1_.png' action Start() xalign 0.0 yalign 0.0 xpos 0 ypos 301 at menubbtntrans1
    if persistent.saveloadpage == 1:
        imagebutton idle 'gui/main/menu/bbtn_2.png' hover 'gui/main/menu/bbtn_2_.png' action ShowMenu("load") xalign 0.0 yalign 0.0 xpos 299 ypos 301 at menubbtntrans2 
    else:
        imagebutton idle 'gui/main/menu/bbtn_2.png' hover 'gui/main/menu/bbtn_2_.png' action [ ShowMenu("load"), FilePage("1") ] xalign 0.0 yalign 0.0 xpos 299 ypos 301 at menubbtntrans2 
    imagebutton idle 'gui/main/menu/bbtn_3.png' hover 'gui/main/menu/bbtn_3_.png' action ShowMenu("extra") xalign 0.0 yalign 0.0 xpos 531 ypos 301 at menubbtntrans3 # ShowMenu("music_room") ShowMenu("extra")
    imagebutton idle 'gui/main/menu/bbtn_4.png' hover 'gui/main/menu/bbtn_4_.png' action [ ShowMenu("staff"), SetVariable("staffwindow", 1) ] xalign 0.0 yalign 0.0 xpos 767 ypos 301 at menubbtntrans4 #action ShowMenu("staff")
    imagebutton idle 'gui/main/menu/bbtn_5.png' hover 'gui/main/menu/bbtn_5_.png' action ShowMenu("preferences") xalign 0.0 yalign 0.0 xpos 997 ypos 301 at menubbtntrans5
    
    imagebutton idle 'gui/main/menu/privacypolicy_idle.png' hover 'gui/main/menu/privacypolicy_hover.png' action OpenURL("http://midnightworks.info/flowernovel-privacypolicy/") xalign 0.0 yalign 0.0 xpos 1113 ypos 657 at privacytrans
    
init -3:
    #PC용으로만 활성화하기
    $ persistent.uihigh = 1

#init -3:
#    #모바일용으로 활성화하기
#    $ persistent.falsecursormove = 1

init -3:
    $ mainwindow = True
    #$ persistent.gameend = 1
    #$ persistent.saveloadpage = 1
    $ staffwindow = 1
    $ extrawindow = 1
    $ ecg_page_ch = 1
    $ ecg_page_g = 1
    $ ecgthumbpg = 1
    $ ecg_scenemove_scene = "chapter1"
    $ ecg_scenemove_true = 0
    $ video_menu_hide = 0
    $ eastervalue = 0

    #$ persistent.scene1 = 1
    #$ persistent.scene2 = 1
    #$ persistent.scene3 = 1
    #$ persistent.scene4 = 1
    #$ persistent.scene5 = 1
    #$ persistent.scene6 = 1
    #$ persistent.scene7 = 1
    #$ persistent.scenev = 1
    #$ persistent.ecg_g_1 = 1
    #$ persistent.ecg_g_2 = 1
    #$ persistent.ecg_g_3 = 1
    #$ persistent.ecg_g_4 = 1
    #$ persistent.ecg_g_5 = 1
    #$ persistent.ecg_g_6 = 1
    #$ persistent.ecg_g_7 = 1
    #$ persistent.ecg_g_8 = 1
    #$ persistent.ecg_g_9 = 1
    #$ persistent.ecg_g_10 = 1
    #$ persistent.ecg_g_11 = 1
    #$ persistent.ecg_g_12 = 1
    #$ persistent.ecg_g_13 = 1
    #$ persistent.ecg_g_14 = 1
    #$ persistent.ecg_g_15 = 1
    #$ persistent.ecg_g_16 = 1
    #$ persistent.ecg_g_17 = 1
    #$ persistent.ecg_g_18 = 1
    #$ persistent.ecg_g_19 = 1
    #$ persistent.ecg_g_20 = 1

screen main_menu_demo:
    tag menu
    add 'gui/bgdemo.png'
    frame:
        style_group "mm"
        xalign 0.5
        yalign 0.5

        has vbox

        textbutton _("Start Game") action Start()
        if persistent.saveloadpage == 1:
            textbutton _("Load Game") action ShowMenu("load")
        else:
            textbutton _("Load Game") action [ ShowMenu("load"), FilePage("1") ]
        textbutton _("추가요소") action ShowMenu("extra")
        textbutton _("제작진") action ShowMenu("staff")
        textbutton _("Preferences") action ShowMenu("preferences")
        textbutton _("기존메뉴") action ShowMenu("main_menu_demo")
        textbutton _("Quit") action Quit(confirm=False)

screen main_menu:
    
    # 다른 메뉴 스크린과 교체될 수 있도록 태그를 지정한다.
    
    tag menu

    # 메인 메뉴 배경 화면.
    #window:
    #    style "mm_root"

    #add "gui/bg.png" xalign 0.0 yalign 0.0 xpos 0 ypos 0
    #add 'gui/logo/logo.png' at maintrans
    $ mainwindow = True
    add 'gui/main/main/black.png'
    if persistent.gameend == 1:
        if persistent.giveher == 1:
            add 'gui/main/main/bg_1.png'  at mainbgtrans1 #action ShowMenu("load")
            imagebutton idle 'gui/main/main/bg_1.png' hover 'gui/main/main/bg_1.png' action ShowMenu("main_menu_menu")  at mainbgtrans1_ #action ShowMenu("load")
        else:
            add 'gui/main/main/bg_2.png'  at mainbgtrans1 #action ShowMenu("load")
            imagebutton idle 'gui/main/main/bg_2.png' hover 'gui/main/main/bg_2.png' action ShowMenu("main_menu_menu")  at mainbgtrans1_ #action ShowMenu("load")
    else:
        add 'gui/main/main/bg_1.png'  at mainbgtrans1 #action ShowMenu("load")
        imagebutton idle 'gui/main/main/bg_1.png' hover 'gui/main/main/bg_1.png' action ShowMenu("main_menu_menu")  at mainbgtrans1_ #action ShowMenu("load")
    add 'gui/main/main/bg_front.png' at mainbgtrans2
    
    imagebutton idle 'gui/main/main/tag_1.png' xalign 0.0 yalign 0.0 xpos 51 ypos 394 at maintagtrans1
    imagebutton idle 'gui/main/main/tag_2.png' xalign 0.0 yalign 0.0 xpos 234 ypos -2 at maintagtrans2
    if renpy.android == True or renpy.ios == True:
        imagebutton idle 'gui/main/main/tag_3.png' xalign 0.0 yalign 0.0 xpos 794 ypos 580 at maintagtrans3
    else:
        imagebutton idle 'gui/main/main/tag_3_pc.png' xalign 0.0 yalign 0.0 xpos 794 ypos 580 at maintagtrans3

    #add "ecgback1"
    ############### 추후 주석 수정 요망 (PC에서 모바일 아이콘 관련)
    #imagebutton idle 'gui/main/main/btn_1steam.png' hover 'gui/main/main/btn_1steam_.png' action OpenURL("https://store.steampowered.com/app/1173010/Flowers_Blooming_at_the_End_of_Summer/") xalign 0.0 yalign 0.0 xpos 48 ypos 67 at mainbtntrans1 
    imagebutton idle 'gui/main/main/btn_1.png' hover 'gui/main/main/btn_1_.png' action OpenURL("https://twitter.com/MidnightWorks__") xalign 0.0 yalign 0.0 xpos 48 ypos 67 at mainbtntrans1
    imagebutton idle 'gui/main/main/btn_2.png' hover 'gui/main/main/btn_2_.png' action OpenURL("https://www.youtube.com/c/MidnightWorks") xalign 0.0 yalign 0.0 xpos 48 ypos 151 at mainbtntrans2 
    imagebutton idle 'gui/main/main/btn_3.png' hover 'gui/main/main/btn_3_.png' action OpenURL("https://blog.naver.com/midnightworks") xalign 0.0 yalign 0.0 xpos 1130 ypos 67 at mainbtntrans3
    imagebutton idle 'gui/main/main/btn_4.png' hover 'gui/main/main/btn_4_.png' action OpenURL("https://cafe.naver.com/midnightworks") xalign 0.0 yalign 0.0 xpos 1130 ypos 151 at mainbtntrans4
    imagebutton idle 'gui/main/main/btn_5.png' hover 'gui/main/main/btn_5_.png' action Quit(confirm=False) xalign 0.5 yalign 0.5 xpos 1182 ypos 381 at mainbtntrans5
    

default entfunction = ""

screen entfunctionscreen():
    key "s" action NullAction()
    modal True

    zorder 200

    style_prefix "confirm"
    key "game_menu" action Hide("entfunctionscreen")
    
    #key "K_RETURN" action [Play("sound", gui.activate_sound)]
    


    window:
        top_margin 0
        bottom_margin 0
        left_margin 0
        right_margin 0
        top_padding 0
        bottom_padding 0
        left_padding 0
        right_padding 0
        background None
        foreground None
        xalign 0
        yalign 0
        xpos 0
        ypos 0
        at helptrans
        add "gui/settings/voiceshd.png"
        add "gui/settings/voiceshd.png"
        vbox:
            xalign 0.5
            yalign 0.0
            xpos 640
            ypos 270
            spacing 5
            text "{alpha=0.5}Console{/alpha}" xalign 0.5 size 40
            text "{alpha=0.5}명령어를 입력하세요.{/alpha}" xalign 0.5 size 17
        vbox:
            xalign .5
            yalign .5
            xpos 640
            ypos 500
            spacing 30

            #label _("What will be your guess?"):
            #    style "confirm_prompt"
            #    xalign 0.5

            input default "None" value VariableInputValue("entfunction") xalign 0.5 size 51.81 color "#ffffff" length 26

            hbox:
                xalign 0.5
                spacing 10
                imagebutton idle 'gui/window/btn1_idle.png' hover 'gui/window/btn1_hover.png' action Start("entfunctionlabel")
                imagebutton idle 'gui/window/btn2_idle.png' hover 'gui/window/btn2_hover.png' action Hide("entfunctionscreen")
    key "K_RETURN" action Start("entfunctionlabel")



label entfunctionlabel:
    #$ player_name = player_name.strip()#this removes spaces at the end

    if entfunction == "allclear":
        $ persistent.gameend = 1
        $ persistent.scene1 = 1
        $ persistent.scene2 = 1
        $ persistent.scene3 = 1
        $ persistent.scene4 = 1
        $ persistent.scene5 = 1
        $ persistent.scene6 = 1
        $ persistent.scene7 = 1
        $ persistent.scenev = 1
        $ persistent.ecg_g_1 = 1
        $ persistent.ecg_g_2 = 1
        $ persistent.ecg_g_3 = 1
        $ persistent.ecg_g_4 = 1
        $ persistent.ecg_g_5 = 1
        $ persistent.ecg_g_6 = 1
        $ persistent.ecg_g_7 = 1
        $ persistent.ecg_g_8 = 1
        $ persistent.ecg_g_9 = 1
        $ persistent.ecg_g_10 = 1
        $ persistent.ecg_g_11 = 1
        $ persistent.ecg_g_12 = 1
        $ persistent.ecg_g_13 = 1
        $ persistent.ecg_g_14 = 1
        $ persistent.ecg_g_15 = 1
        $ persistent.ecg_g_16 = 1
        $ persistent.ecg_g_17 = 1
        $ persistent.ecg_g_18 = 1
        $ persistent.ecg_g_19 = 1
        $ persistent.ecg_g_20 = 1
        $ persistent.giveher = 0
        return

    if entfunction == "allreset":
        $ persistent.gameend = 0
        $ persistent.scene1 = 0
        $ persistent.scene2 = 0
        $ persistent.scene3 = 0
        $ persistent.scene4 = 0
        $ persistent.scene5 = 0
        $ persistent.scene6 = 0
        $ persistent.scene7 = 0
        $ persistent.scenev = 0
        $ persistent.ecg_g_1 = 0
        $ persistent.ecg_g_2 = 0
        $ persistent.ecg_g_3 = 0
        $ persistent.ecg_g_4 = 0
        $ persistent.ecg_g_5 = 0
        $ persistent.ecg_g_6 = 0
        $ persistent.ecg_g_7 = 0
        $ persistent.ecg_g_8 = 0
        $ persistent.ecg_g_9 = 0
        $ persistent.ecg_g_10 = 0
        $ persistent.ecg_g_11 = 0
        $ persistent.ecg_g_12 = 0
        $ persistent.ecg_g_13 = 0
        $ persistent.ecg_g_14 = 0
        $ persistent.ecg_g_15 = 0
        $ persistent.ecg_g_16 = 0
        $ persistent.ecg_g_17 = 0
        $ persistent.ecg_g_18 = 0
        $ persistent.ecg_g_19 = 0
        $ persistent.ecg_g_20 = 0
        $ persistent.giveher = 0
        return

    if entfunction == "giveherback":
        if persistent.gameend == 1:
            $ persistent.giveher = 1
            return
        return

    if entfunction == "goodbye":
        $ persistent.giveher = 0
        return

    return
    #hide screen entfunctionscreen



screen help_menu:
    modal True
    add 'gui/help/helpbgunder.png' at helptrans_bg
    window:
        top_margin 0
        bottom_margin 0
        left_margin 0
        right_margin 0
        top_padding 0
        bottom_padding 0
        left_padding 0
        right_padding 0
        background None
        foreground None
        xalign 0
        yalign 0
        xpos 0
        ypos 0
        at helptrans
        add 'gui/help/helpbg.png'
        
        if renpy.android == True or renpy.ios == True:
            window:
                top_margin 0
                bottom_margin 0
                left_margin 0
                right_margin 0
                top_padding 0
                bottom_padding 0
                left_padding 0
                right_padding 0
                background None
                foreground None
                xalign 0
                yalign 0
                xpos 951
                ypos 144
                xmaximum 76
                ymaximum 76
                xminimum 76
                yminimum 76
                add 'gui/help/btn1.png' xalign 0.5 yalign 0.5 xpos 0.5 ypos 0.5 at btnzoomtr
            window:
                top_margin 0
                bottom_margin 0
                left_margin 0
                right_margin 0
                top_padding 0
                bottom_padding 0
                left_padding 0
                right_padding 0
                background None
                foreground None
                xalign 0
                yalign 0
                xpos 951
                ypos 218
                xmaximum 76
                ymaximum 76
                xminimum 76
                yminimum 76
                add 'gui/help/btn2.png' xalign 0.5 yalign 0.5 xpos 0.5 ypos 0.5 at btnzoomtr

            window:
                top_margin 0
                bottom_margin 0
                left_margin 0
                right_margin 0
                top_padding 0
                bottom_padding 0
                left_padding 0
                right_padding 0
                background None
                foreground None
                xalign 0
                yalign 0
                xpos 951
                ypos 294
                xmaximum 76
                ymaximum 76
                xminimum 76
                yminimum 76
                add 'gui/help/bar1.png'
                add 'gui/help/one.png' at one1
            #window:
            #    top_margin 0
            #    bottom_margin 0
            #    left_margin 0
            #    right_margin 0
            #    top_padding 0
            #    bottom_padding 0
            #    left_padding 0
            #    right_padding 0
            #    background None
            #    foreground None
            #    xalign 0
            #    yalign 0
            #    xpos 951
            #    ypos 294
            #    xmaximum 76
            #    ymaximum 76
            #    xminimum 76
            #    yminimum 76
            #    add 'gui/help/bar2.png'
            #    add 'gui/help/one.png' at one2
            window:
                top_margin 0
                bottom_margin 0
                left_margin 0
                right_margin 0
                top_padding 0
                bottom_padding 0
                left_padding 0
                right_padding 0
                background None
                foreground None
                xalign 0
                yalign 0
                xpos 951
                ypos 370
                xmaximum 76
                ymaximum 76
                xminimum 76
                yminimum 76
                add 'gui/help/bar3.png'
                add 'gui/help/one.png' at one3
            window:
                top_margin 0
                bottom_margin 0
                left_margin 0
                right_margin 0
                top_padding 0
                bottom_padding 0
                left_padding 0
                right_padding 0
                background None
                foreground None
                xalign 0
                yalign 0
                xpos 951
                ypos 451
                xmaximum 76
                ymaximum 76
                xminimum 76
                yminimum 76
                add 'gui/help/bar4.png'
                add 'gui/help/one.png' at one4
        else:
            window:
                top_margin 0
                bottom_margin 0
                left_margin 0
                right_margin 0
                top_padding 0
                bottom_padding 0
                left_padding 0
                right_padding 0
                background None
                foreground None
                xalign 0
                yalign 0
                xpos 951
                ypos 144
                xmaximum 76
                ymaximum 76
                xminimum 76
                yminimum 76
                add 'gui/help/pc/bg_1.png'
                if renpy.macintosh == True:
                    add 'gui/help/pc/icon_1_1_mac.png' at icon11tr
                else:
                    add 'gui/help/pc/icon_1_1.png' at icon11tr
                add 'gui/help/pc/icon_1_2.png' at icon12tr
                add 'gui/help/pc/icon_1_3.png' at icon13tr

            window:
                top_margin 0
                bottom_margin 0
                left_margin 0
                right_margin 0
                top_padding 0
                bottom_padding 0
                left_padding 0
                right_padding 0
                background None
                foreground None
                xalign 0
                yalign 0
                xpos 951
                ypos 218
                xmaximum 76
                ymaximum 76
                xminimum 76
                yminimum 76
                add 'gui/help/pc/icon_2.png' xalign 0.5 yalign 0.5 xpos 0.5 ypos 0.5 at btnzoomtr

            window:
                top_margin 0
                bottom_margin 0
                left_margin 0
                right_margin 0
                top_padding 0
                bottom_padding 0
                left_padding 0
                right_padding 0
                background None
                foreground None
                xalign 0
                yalign 0
                xpos 951
                ypos 294
                xmaximum 76
                ymaximum 76
                xminimum 76
                yminimum 76
                add 'gui/help/pc/bg_3.png'
                add 'gui/help/pc/icon_3.png' at icon3tr


            #window:
            #    top_margin 0
            #    bottom_margin 0
            #    left_margin 0
            #    right_margin 0
            #    top_padding 0
            #    bottom_padding 0
            #    left_padding 0
            #    right_padding 0
            #    background None
            #    foreground None
            #    xalign 0
            #    yalign 0
            #    xpos 951
            #    ypos 294
            #    xmaximum 76
            #    ymaximum 76
            #    xminimum 76
            #    yminimum 76
            #    add 'gui/help/pc/icon_4.png' xalign 0.5 yalign 0.5 xpos 0.5 ypos 0.5 at btnzoomtr
            window:
                top_margin 0
                bottom_margin 0
                left_margin 0
                right_margin 0
                top_padding 0
                bottom_padding 0
                left_padding 0
                right_padding 0
                background None
                foreground None
                xalign 0
                yalign 0
                xpos 951
                ypos 370
                xmaximum 76
                ymaximum 76
                xminimum 76
                yminimum 76
                add 'gui/help/pc/bg_5.png'
                add 'gui/help/pc/icon_5_1.png' at icon51tr
                add 'gui/help/pc/icon_5_2.png' at icon52tr
            window:
                top_margin 0
                bottom_margin 0
                left_margin 0
                right_margin 0
                top_padding 0
                bottom_padding 0
                left_padding 0
                right_padding 0
                background None
                foreground None
                xalign 0
                yalign 0
                xpos 951
                ypos 451
                xmaximum 76
                ymaximum 76
                xminimum 76
                yminimum 76
                add 'gui/help/pc/icon_6.png' xalign 0.5 yalign 0.5 xpos 0.5 ypos 0.5 at btnzoomtr
    imagebutton idle 'gui/settings/btnclose_idle.png' hover 'gui/settings/btnclose_hover.png' action Hide("help_menu") at helptrans_icon

    # 메인 메뉴 버튼.
screen tempframe:
    frame:
        style_group "mm"
        xalign 0.5
        yalign 0.5
        
        xpos 1080
        ypos 560

        has vbox
        spacing 17
        
        textbutton _("Start Game") action Start()
        if persistent.saveloadpage == 1:
            textbutton _("Load Game") action ShowMenu("load")
        else:
            textbutton _("Load Game") action [ ShowMenu("load"), FilePage("1") ]
        textbutton _("Preferences") action ShowMenu("preferences")
        #textbutton _("Help") action Help() Preference("display", "fullscreen") Preference("display", "window")
        #textbutton _("Quit") action Quit(confirm=False)
        textbutton _("풀스크린") action Preference("display", "fullscreen")
        textbutton _("일반") action Preference("display", "window")




##############################################################################
# 네비게이션 화면
#
# 게임 메뉴 네비게이션 버튼과 배경 화면을 표시하는 스크린이 포함된 스크린.
# http://www.renpy.org/doc/html/screen_special.html#navigation
screen navigation:

    # 게임 메뉴 배경 화면.
    #window:
        #style "gm_root"

    # 여러 가지 버튼.
    #frame:
        #style_group "gm_nav"
        #xalign .98
        #yalign .98

        #has vbox
        add "gui/saveload/bgback.png" xalign 0.0 yalign 0.0 xpos 0 ypos 0
        #imagebutton idle 'gui/menu/btnclose_idle.png' hover 'gui/menu/btnclose_hover.png' action Quit()  xpos 1180 ypos 60
    
#    textbutton _("Return") action Return()
#    textbutton _("Preferences") action ShowMenu("preferences")
#    textbutton _("Save Game") action ShowMenu("save")
#    textbutton _("Load Game") action ShowMenu("load")
#    textbutton _("Main Menu") action MainMenu()
#    textbutton _("Help") action Help()
#    textbutton _("Quit") action Quit()


screen navi:

    # 게임 메뉴 배경 화면.
    #window:
        #style "gm_root"

    # 여러 가지 버튼.
    #frame:
        #style_group "gm_nav"
        #xalign .98
        #yalign .98

        #has vbox
        key "s" action NullAction()
        #key "n" action NullAction()
        if persistent.falsecursormove != 1:
            on "show":
                action MouseMove(x=640, y=360, duration=.3)
        add 'gui/menu/bg.png'  at imgtrans2
        add 'gui/menu/bgnew.png'  at imgtransnewbg
        if renpy.android == True:
            if savestop == True:
                imagebutton idle 'gui/menu/btn1_hover.png' hover 'gui/menu/btn1_hover.png' xalign 1.0 yalign 1.0 xpos 640 ypos 360 at btntrans1
            else:
                if persistent.saveloadpage == 1:
                    imagebutton idle 'gui/menu/btn1_idle.png' hover 'gui/menu/btn1_idle.png' action ShowMenu("save") xalign 1.0 yalign 1.0 xpos 640 ypos 360 at btntrans1
                else:
                    imagebutton idle 'gui/menu/btn1_idle.png' hover 'gui/menu/btn1_idle.png' action [ ShowMenu("save"), FilePage("1") ] xalign 1.0 yalign 1.0 xpos 640 ypos 360 at btntrans1
        else:
            if savestop == True:
                imagebutton idle 'gui/menu/btn1_hover.png' hover 'gui/menu/btn1_hover.png' xalign 1.0 yalign 1.0 xpos 640 ypos 360 at btntrans1
            else:
                if persistent.saveloadpage == 1:
                    imagebutton idle 'gui/menu/btn1_idle.png' hover 'gui/menu/btn1_hover.png' action ShowMenu("save") xalign 1.0 yalign 1.0 xpos 640 ypos 360 at btntrans1
                else:
                    imagebutton idle 'gui/menu/btn1_idle.png' hover 'gui/menu/btn1_hover.png' action [ ShowMenu("save"), FilePage("1") ] xalign 1.0 yalign 1.0 xpos 640 ypos 360 at btntrans1
        if persistent.saveloadpage == 1:
            imagebutton idle 'gui/menu/btn2_idle.png' hover 'gui/menu/btn2_hover.png' action ShowMenu("load") xalign 0.0 yalign 1.0 xpos 640 ypos 360 at btntrans2
        else:
            imagebutton idle 'gui/menu/btn2_idle.png' hover 'gui/menu/btn2_hover.png' action [ ShowMenu("load"), FilePage("1") ] xalign 0.0 yalign 1.0 xpos 640 ypos 360 at btntrans2
        imagebutton idle 'gui/menu/btn3_idle.png' hover 'gui/menu/btn3_hover.png' action MainMenu() at btntrans3
        imagebutton idle 'gui/menu/btn4_idle.png' hover 'gui/menu/btn4_hover.png' action ShowMenu("preferences") at btntrans4
        imagebutton idle 'gui/menu/btnclose_idle.png' hover 'gui/menu/btnclose_hover.png' action Return() at btntrans5
        imagebutton idle 'gui/menu/sidebtn1_idle.png' hover 'gui/menu/sidebtn1_hover.png' action ShowMenu("help_menu") at sidebtntrans1
        imagebutton idle 'gui/menu/sidebtn2_idle.png' hover 'gui/menu/sidebtn2_hover.png' action Quit() at sidebtntrans2
        
        add 'gui/menu/cross.png' at crosstrans
    
#    textbutton _("Return") action Return()
#    textbutton _("Preferences") action ShowMenu("preferences")
#    textbutton _("Save Game") action ShowMenu("save")
#    textbutton _("Load Game") action ShowMenu("load")
#    textbutton _("Main Menu") action MainMenu()
#    textbutton _("Help") action Help()
#    textbutton _("Quit") action Quit()


#init -2:

    # 모든 네비게이션 버튼이 같은 크기가 되도록 한다.
#    style gm_nav_button:
#        size_group "gm_nav"


    



init python:

    # Step 1. Create a MusicRoom instance.
    mr = MusicRoom(fadeout=0.0)

    # Step 2. Add music files.
    mr.add("sounds/demobgm.ogg", always_unlocked=True)
    mr.add("sounds/demo1.ogg")
    mr.add("sounds/demo2.ogg")
    mr.add("sounds/ademo1.ogg")
    mr.add("sounds/ademo2.ogg")
    mr.add("sounds/bdemo1.ogg")
    mr.add("sounds/bdemo2.ogg")
    mr.add("sounds/bdemo3.ogg")
    mr.add("sounds/bdemo4.ogg")

# Step 3. Create the music room screen.




screen choice_hy:
    modal True
    add 'gui/choice/choicebg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0




screen music_room:

    tag menu
    add 'gui/player/bg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
    


#    side "c b r":
    

    viewport id "vp":
        area (70,225,408,480)
        draggable True
        mousewheel True
        vbox:
            spacing 20
            imagebutton idle 'gui/player/lists/1.png' hover 'gui/player/lists/1.png' selected_idle 'gui/player/lists/1_.png' selected_hover 'gui/player/lists/1_.png' action mr.Play("sounds/demobgm.ogg")
            imagebutton idle 'gui/player/lists/2.png' hover 'gui/player/lists/2.png' selected_idle 'gui/player/lists/2_.png' selected_hover 'gui/player/lists/2_.png' action mr.Play("sounds/demo1.ogg")
            imagebutton idle 'gui/player/lists/3.png' hover 'gui/player/lists/3.png' selected_idle 'gui/player/lists/3_.png' selected_hover 'gui/player/lists/3_.png' action mr.Play("sounds/demo2.ogg")
            imagebutton idle 'gui/player/lists/4.png' hover 'gui/player/lists/4.png' selected_idle 'gui/player/lists/4_.png' selected_hover 'gui/player/lists/4_.png' action mr.Play("sounds/ademo1.ogg")
            imagebutton idle 'gui/player/lists/5.png' hover 'gui/player/lists/5.png' selected_idle 'gui/player/lists/5_.png' selected_hover 'gui/player/lists/5_.png' action mr.Play("sounds/ademo2.ogg")
            imagebutton idle 'gui/player/lists/6.png' hover 'gui/player/lists/6.png' selected_idle 'gui/player/lists/6_.png' selected_hover 'gui/player/lists/6_.png' action mr.Play("sounds/bdemo1.ogg")
            imagebutton idle 'gui/player/lists/7.png' hover 'gui/player/lists/7.png' selected_idle 'gui/player/lists/7_.png' selected_hover 'gui/player/lists/7_.png' action mr.Play("sounds/bdemo2.ogg")
            imagebutton idle 'gui/player/lists/8.png' hover 'gui/player/lists/8.png' selected_idle 'gui/player/lists/8_.png' selected_hover 'gui/player/lists/8_.png' action mr.Play("sounds/bdemo3.ogg")
            imagebutton idle 'gui/player/lists/9.png' hover 'gui/player/lists/9.png' selected_idle 'gui/player/lists/9_.png' selected_hover 'gui/player/lists/9_.png' action mr.Play("sounds/bdemo4.ogg")

        #bar value XScrollValue("vp")
        #vbar value YScrollValue("vp")
        

    # Start the music playing on entry to the music room.
    imagebutton idle 'gui/player/btnplay.png' hover 'gui/player/btnplay.png' selected_idle 'gui/player/btnplay.png' selected_hover 'gui/player/btnplay.png' xalign 0.5 yalign 0.5 xpos 1004 ypos 310 action mr.Play()
    imagebutton idle 'gui/player/btnnext.png' hover 'gui/player/btnnext.png' selected_idle 'gui/player/btnnext.png' selected_hover 'gui/player/btnnext.png' xalign 0.5 yalign 0.5 xpos 1160 ypos 314 action mr.Next()
    imagebutton idle 'gui/player/btnback.png' hover 'gui/player/btnback.png' selected_idle 'gui/player/btnback.png' selected_hover 'gui/player/btnback.png' xalign 0.5 yalign 0.5 xpos 853 ypos 315 action mr.Previous()
    imagebutton idle 'gui/player/btnstop.png' hover 'gui/player/btnstop.png' selected_idle 'gui/player/btnstop.png' selected_hover 'gui/player/btnstop.png' xalign 0.5 yalign 0.5 xpos 1002 ypos 159 action mr.Stop()
    imagebutton idle 'gui/player/btnpause.png' hover 'gui/player/btnpause.png' selected_idle 'gui/player/btnpause_.png' selected_hover 'gui/player/btnpause_.png' xalign 0.5 yalign 0.5 xpos 1004 ypos 463 action PauseAudio("music", "toggle")
    imagebutton idle 'gui/player/btnrepeat.png' hover 'gui/player/btnrepeat.png' selected_idle 'gui/player/btnrepeat_.png' selected_hover 'gui/player/btnrepeat_.png' xalign 0.5 yalign 0.5 xpos 845 ypos 600 action mr.ToggleLoop()
    imagebutton idle 'gui/player/btnsingle.png' hover 'gui/player/btnsingle.png' selected_idle 'gui/player/btnsingle_.png' selected_hover 'gui/player/btnsingle_.png' xalign 0.5 yalign 0.5 xpos 1001 ypos 600 action mr.ToggleSingleTrack()
    imagebutton idle 'gui/player/btnshuffle.png' hover 'gui/player/btnshuffle.png' selected_idle 'gui/player/btnshuffle_.png' selected_hover 'gui/player/btnshuffle_.png' xalign 0.5 yalign 0.5 xpos 1156 ypos 600 action mr.ToggleShuffle()

    imagebutton idle 'gui/saveload/btnclose_idle.png' hover 'gui/saveload/btnclose_hover.png' action Return() xpos 640 ypos 360 xalign 0.5 yalign 0.5
    bar value AudioPositionValue(channel='music'):
        xalign 0.0 yalign 0.0
        xpos 0 ypos 716
        xmaximum 1280
        ymaximum 4
        left_bar Frame("gui/player/bar_full.png", 33, 0)
        right_bar Frame("gui/player/bar_empty.png", 33, 0)
        #thumb_offset 37
        #left_gutter 25
        #right_gutter 25
        #thumb "gui/bar/bar_thumb.png"
    on "replace" action mr.Play()
    
    # Restore the main menu music upon leaving.
    on "replaced" action Play("music", "sounds/main.ogg")


##############################################################################
# 저장하기, 불러오기 화면
#
# 게임을 저장하거나 불러올 수 있는 화면.
# http://www.renpy.org/doc/html/screen_special.html#save
# http://www.renpy.org/doc/html/screen_special.html#load

# 저장하기와 불러오기는 기능이 비슷하기 때문에, file_picker라는 스크린 하나에 통합했습니다.
# 그리고 file_picker 스크린을 load 및 save 스크린에 간단히 추가했습니다.



    

screen file_picker:
    key "s" action NullAction()
    #key "n" action NullAction()
    if mainwindow == True:
        if persistent.gameend == 1:
            if persistent.giveher == 1:
                if renpy.android == True or renpy.ios == True:
                    add 'gui/blur/0/android/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
                else:
                    add 'gui/blur/0/steam/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
            else:
                if renpy.android == True or renpy.ios == True:
                    add 'gui/blur/1/android/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
                else:
                    add 'gui/blur/1/steam/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
        else:
            if renpy.android == True or renpy.ios == True:
                add 'gui/blur/0/android/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
            else:
                add 'gui/blur/0/steam/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur


    window:
        top_margin 0
        bottom_margin 0
        left_margin 0
        right_margin 0
        top_padding 0
        bottom_padding 0
        left_padding 0
        right_padding 0
        background None
        foreground None
        xalign 0
        yalign 0
        xpos 0
        ypos 0
        at windowtrans
        if save:
            add 'gui/saveload/bg1.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
        else:
            add 'gui/saveload/bg2.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
        default page_name_value = FilePageNameInputValue(pattern=_("{}페이지"), auto=_("자동저장"), quick=_("퀵세이브 목록"))
        default page_name_value_eng = FilePageNameInputValue(pattern=_("PAGE{}"), auto=_("AUTOSAVE"), quick=_("QUICKSAVE"))
        default setpg = FilePageName(auto='a', quick='q')
        
        if save:
            imagebutton idle 'gui/settings/btnclose_idle.png' hover 'gui/settings/btnclose_hover.png' action Hide("save") xpos 1130 ypos 360 xalign 0.5 yalign 0.5
        else:
            imagebutton idle 'gui/settings/btnclose_idle.png' hover 'gui/settings/btnclose_hover.png' action Hide("load") xpos 1130 ypos 360 xalign 0.5 yalign 0.5
        


        if setpg == 'a' or setpg == 'q':
            imagebutton idle 'gui/saveload/alpha.png' hover 'gui/saveload/alpha.png' action FilePage("1")
            vbox:
                xalign 0.0
                yalign 0.5
                xpos 866
                ypos 360
                spacing 9
                imagebutton idle 'gui/saveload/btnprevious_hover.png' hover 'gui/saveload/btnprevious_hover.png'
                imagebutton idle 'gui/saveload/btnnext_hover.png' hover 'gui/saveload/btnnext_hover.png'    
        else:
            vbox:
                xalign 0.0
                yalign 0.5
                xpos 866
                ypos 360
                spacing 9
                if setpg == '1':
                    imagebutton idle 'gui/saveload/btnprevious_hover.png' hover 'gui/saveload/btnprevious_hover.png'
                else:
                    imagebutton idle 'gui/saveload/btnprevious_idle.png' hover 'gui/saveload/btnprevious_hover.png' action FilePagePrevious()                 
                imagebutton idle 'gui/saveload/btnnext_idle.png' hover 'gui/saveload/btnnext_hover.png' action FilePageNext()    
        

        input:
            #style "page_label_text"
            color "#e3e3e3"
            size 31.75
            xalign 0.0
            yalign 0.0
            xpos 65
            ypos 595
            font 'fonts/NanumSquareB.ttf'
            value page_name_value 
        input:
            #style "page_label_text"
            color "#e3e3e3"
            size 11.5
            xalign 0.0
            yalign 0.0
            xpos 67
            ypos 633
            kerning 17
            font 'fonts/NanumSquareB.ttf'
            value page_name_value_eng

        
        for slotpage in range(0, 3):
            for slot in range(0, 2):
                window:
                    top_margin 0
                    bottom_margin 0
                    left_margin 0
                    right_margin 0
                    top_padding 0
                    bottom_padding 0
                    left_padding 0
                    right_padding 0
                    background None
                    foreground None
                    xalign 0
                    yalign 0
                    xpos 315 + slot * 265
                    ypos 69 + slotpage * 204
                    xminimum 258
                    yminimum 186
                    xmaximum 258
                    ymaximum 186
                    if save:
                        if setpg == 'q':
                            imagebutton idle 'gui/saveload/slot_idle.png' hover 'gui/saveload/slot_hover.png'
                        else:
                            imagebutton idle 'gui/saveload/slot_idle.png' hover 'gui/saveload/slot_hover.png' action FileSave(slotpage*2+slot+1)
                    else:
                        imagebutton idle 'gui/saveload/slot_idle.png' hover 'gui/saveload/slot_hover.png' action FileLoad(slotpage*2+slot+1)
                    vbox:
                        xalign 0.5
                        yalign 0.5
                        xpos 0.5
                        ypos 0.56
                        spacing 5
                        add FileScreenshot(slotpage*2+slot+1) xzoom 0.5 yzoom 0.5
                        $ description = "%s \n%s" % (
                            FileTime(slotpage*2+slot+1, empty="빈 슬롯"),
                            FileSaveName(slotpage*2+slot+1))
                        text description size 19 align (0.5, 0.5)

        #if setpg == 'a':
        #    imagebutton idle 'gui/saveload/btnprevious_hover.png' hover 'gui/saveload/btnprevious_hover.png' xalign 0.0 yalign 0.0 xpos 865 ypos 293
        #else:
        #    imagebutton idle 'gui/saveload/btnprevious_idle.png' hover 'gui/saveload/btnprevious_hover.png' action FilePagePrevious() xalign 0.0 yalign 0.0 xpos 865 ypos 293
        #imagebutton idle 'gui/saveload/btnnext_idle.png' hover 'gui/saveload/btnnext_hover.png' action FilePageNext() xalign 0.0 yalign 0.0 xpos 865 ypos 371
        

        
        if save:
            if setpg == 'a':
                imagebutton idle 'gui/saveload/wblank.png' hover 'gui/saveload/wblank.png' action ShowMenu("autoslot") xpos 315 ypos 69 xalign 0.0 yalign 0.0
            if setpg == 'q':
                imagebutton idle 'gui/saveload/wblank.png' hover 'gui/saveload/wblank.png' action ShowMenu("qsaveslot") xpos 315 ypos 69 xalign 0.0 yalign 0.0


        vbox:
            xalign 0.0
            yalign 1.0
            xpos 866
            ypos 655
            spacing 9
            if setpg == 'a':
                imagebutton idle 'gui/saveload/btnq_hover.png' hover 'gui/saveload/btnq_hover.png' action FilePage("quick")
                add 'gui/saveload/btna_idle.png'
            else:
                if setpg == 'q':
                    add 'gui/saveload/btnq_hover.png'
                    #imagebutton idle 'gui/saveload/btna_hover.png' hover 'gui/saveload/btna_hover.png' action FilePage("auto")
                else:
                    imagebutton idle 'gui/saveload/btnq_idle.png' hover 'gui/saveload/btnq_hover.png' action FilePage("quick")
                    #imagebutton idle 'gui/saveload/btna_hover.png' hover 'gui/saveload/btna_idle.png' action FilePage("auto")




            #vbox:
            #    xalign 0.0
            #    yalign 1.0
            #    xpos 866
            #    ypos 641
            #    spacing 9
            #    imagebutton idle 'gui/saveload/btnq_hover.png' hover 'gui/saveload/btnq_idle.png' action FilePage("quick")
            #    imagebutton idle 'gui/saveload/btna_hover.png' hover 'gui/saveload/btna_idle.png' action FilePage("auto")
        #imagebutton idle 'gui/saveload/btns6_idle.png' hover 'gui/saveload/btns6_hover.png' action FilePage("auto") xalign 0.5 yalign 0.5 xpos 980 ypos 650

screen logtest:
    text "%d" % preferences.text_cps size 19 align (0.5, 0.5)

screen noskip:
    key "s" action NullAction()
    #key "n" action NullAction()
    if persistent.falsecursormove != 1:
        on "show":
            action MouseMove(x=110, y=620, duration=.3)
    modal True
    
    add 'gui/window/bg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at yesnotrans_1
    text "읽지 않은 부분은 스킵이 불가능해요.\n환경설정에서 설정을 변경해주세요!":
        xalign 0
        yalign 1.0
        xpos 57
        ypos 524
        line_leading 13
        size 51.81
        at yesnotrans_2
        

    
        #thumb_shadow "selfexplanitory.png"
    imagebutton idle 'gui/window/btn1_idle.png' hover 'gui/window/btn1_hover.png' xpos 57 ypos 572 action Return() at yesnotrans_3
    imagebutton idle 'gui/window/btn2_idle.png' hover 'gui/window/btn2_hover.png' xpos 180 ypos 572 action Return() at yesnotrans_4
    # 마우스 우클릭과 esc 키는 No 버튼과 같다.
    key "game_menu" action Return()

screen autoslot:
    key "s" action NullAction()
    #key "n" action NullAction()
    if persistent.falsecursormove != 1:
        on "show":
            action MouseMove(x=110, y=620, duration=.3)
    modal True
    
    add 'gui/window/bg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at yesnotrans_1
    text "자동저장에는 임의로 저장할 수 없어요!\n대신 1페이지로 넘어갈까요?":
        xalign 0
        yalign 1.0
        xpos 57
        ypos 524
        line_leading 13
        size 51.81
        at yesnotrans_2
        

    
        #thumb_shadow "selfexplanitory.png"
    imagebutton idle 'gui/window/btn1_idle.png' hover 'gui/window/btn1_hover.png' xpos 57 ypos 572 action [FilePage(1), Hide('autoslot')] at yesnotrans_3
    imagebutton idle 'gui/window/btn2_idle.png' hover 'gui/window/btn2_hover.png' xpos 180 ypos 572 action Hide('autoslot') at yesnotrans_4



    # 마우스 우클릭과 esc 키는 No 버튼과 같다.
    key "game_menu" action Hide('autoslot')


screen qsaveslot:
    key "s" action NullAction()
    #key "n" action NullAction()
    if persistent.falsecursormove != 1:
        on "show":
            action MouseMove(x=110, y=620, duration=.3)
    modal True
    
    add 'gui/window/bg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at yesnotrans_1
    text "퀵세이브에는 임의로 저장할 수 없어요!\n대신 1페이지로 넘어갈까요?":
        xalign 0
        yalign 1.0
        xpos 57
        ypos 524
        line_leading 13
        size 51.81
        at yesnotrans_2
        

    
        #thumb_shadow "selfexplanitory.png"
    imagebutton idle 'gui/window/btn1_idle.png' hover 'gui/window/btn1_hover.png' xpos 57 ypos 572 action [FilePage(1), Hide('qsaveslot')] at yesnotrans_3
    imagebutton idle 'gui/window/btn2_idle.png' hover 'gui/window/btn2_hover.png' xpos 180 ypos 572 action Hide('qsaveslot') at yesnotrans_4



    # 마우스 우클릭과 esc 키는 No 버튼과 같다.
    key "game_menu" action Hide('qsaveslot')




screen save:
    # 다른 메뉴 스크린으로 교체할 수 있도록 태그를 추가한다.
    modal True
    #tag menu
    
    #imagebutton idle 'gui/saveload/bg1.png' hover 'gui/saveload/bg1.png' action ShowMenu("navigation") xalign 0.0 yalign 0.0 xpos 0 ypos 0
    $save = True
    #use navigation
    use file_picker

screen load:
    modal True
    # 다른 메뉴 스크린으로 교체할 수 있도록 태그를 추가한다.
    #tag menu
    
    #imagebutton idle 'gui/saveload/bg2.png' hover 'gui/saveload/bg2.png' action ShowMenu("navigation") xalign 0.0 yalign 0.0 xpos 0 ypos 0
    $save = False
    use file_picker



init -2:
    style file_picker_frame is menu_frame
    style file_picker_nav_button is small_button
    style file_picker_nav_button_text is small_button_text
    style file_picker_button is large_button
    style file_picker_text is large_button_text
    $ btnx = 0
    $ btny = 0
    $ saveloadpage = 1
    $ save = True


screen skip_indicator():

    add 'gui/skip/skip.png' at skiptrans

screen extra:
    #tag menu
    modal True

    if mainwindow == True:
        if persistent.gameend == 1:
            if persistent.giveher == 1:
                if renpy.android == True or renpy.ios == True:
                    add 'gui/blur/0/android/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
                else:
                    add 'gui/blur/0/steam/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
            else:
                if renpy.android == True or renpy.ios == True:
                    add 'gui/blur/1/android/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
                else:
                    add 'gui/blur/1/steam/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
        else:
            if renpy.android == True or renpy.ios == True:
                add 'gui/blur/0/android/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
            else:
                add 'gui/blur/0/steam/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur

    window:
        top_margin 0
        bottom_margin 0
        left_margin 0
        right_margin 0
        top_padding 0
        bottom_padding 0
        left_padding 0
        right_padding 0
        background None
        foreground None
        xalign 0
        yalign 0
        xpos 0
        ypos 0
        at windowtrans
        add 'gui/extra/extrabg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
        #imagebutton idle 'gui/extra/btnclose_idle.png' hover 'gui/extra/btnclose_hover.png' action Hide("extra") xpos 1130 ypos 360 xalign 0.5 yalign 0.5
        

   
        if extrawindow == 3:
            imagebutton idle 'gui/extra/btn3_on.png' hover 'gui/extra/btn3_off.png' xpos 39 ypos 403 xalign 0.0 yalign 0.0
            imagebutton idle 'gui/extra/btn2_off.png' hover 'gui/extra/btn2_on.png' action SetVariable("extrawindow", 2) xpos 39 ypos 488 xalign 0.0 yalign 0.0
            imagebutton idle 'gui/extra/btn1_off.png' hover 'gui/extra/btn1_on.png' action SetVariable("extrawindow", 1) xpos 39 ypos 573 xalign 0.0 yalign 0.0
            imagebutton idle 'gui/extra/btnclose_idle.png' hover 'gui/extra/btnclose_hover.png' action Hide("extra") xpos 1130 ypos 360 xalign 0.5 yalign 0.5
        if extrawindow == 2:
            imagebutton idle 'gui/extra/btn3_off.png' hover 'gui/extra/btn3_on.png' action SetVariable("extrawindow", 3) xpos 39 ypos 403 xalign 0.0 yalign 0.0
            imagebutton idle 'gui/extra/btn2_on.png' hover 'gui/extra/btn2_off.png' xpos 39 ypos 488 xalign 0.0 yalign 0.0
            imagebutton idle 'gui/extra/btn1_off.png' hover 'gui/extra/btn1_on.png' action SetVariable("extrawindow", 1) xpos 39 ypos 573 xalign 0.0 yalign 0.0
            imagebutton idle 'gui/extra/btnclose_idle.png' hover 'gui/extra/btnclose_hover.png' action Hide("extra") xpos 1130 ypos 360 xalign 0.5 yalign 0.5
        if extrawindow == 1:
            imagebutton idle 'gui/extra/btn3_off.png' hover 'gui/extra/btn3_on.png' action SetVariable("extrawindow", 3) xpos 39 ypos 403 xalign 0.0 yalign 0.0
            imagebutton idle 'gui/extra/btn2_off.png' hover 'gui/extra/btn2_on.png' action SetVariable("extrawindow", 2) xpos 39 ypos 488 xalign 0.0 yalign 0.0
            imagebutton idle 'gui/extra/btn1_on.png' hover 'gui/extra/btn1_off.png' xpos 39 ypos 573 xalign 0.0 yalign 0.0
            imagebutton idle 'gui/extra/btnclose_idle.png' hover 'gui/extra/btnclose_hover.png' action Hide("extra") xpos 1130 ypos 360 xalign 0.5 yalign 0.5
        

        if extrawindow == 1:
            vbox:
                xalign 0.0
                yalign 0.0
                xpos 307
                ypos 75
                spacing 12
                hbox:
                    spacing 10
                    if persistent.scene1 == 1 or persistent.gameend == 1:
                        imagebutton idle 'gui/extra/1/sc1_idle.png' hover 'gui/extra/1/sc1_hover.png' action [ SetVariable("ecg_scenemove_scene", "chapter1"), Show("chapter_scenemove") ]
                    else:
                        imagebutton idle 'gui/extra/1/scnone.png' hover 'gui/extra/1/scnone.png'
                    if persistent.scene2 == 1 or persistent.gameend == 1:
                        imagebutton idle 'gui/extra/1/sc2_idle.png' hover 'gui/extra/1/sc2_hover.png' action [ SetVariable("ecg_scenemove_scene", "chapter2"), Show("chapter_scenemove") ]
                    else:
                        imagebutton idle 'gui/extra/1/scnone.png' hover 'gui/extra/1/scnone.png'
                hbox:
                    spacing 10
                    if persistent.scene3 == 1 or persistent.gameend == 1:
                        imagebutton idle 'gui/extra/1/sc3_idle.png' hover 'gui/extra/1/sc3_hover.png' action [ SetVariable("ecg_scenemove_scene", "chapter3"), Show("chapter_scenemove") ]
                    else:
                        imagebutton idle 'gui/extra/1/scnone.png' hover 'gui/extra/1/scnone.png'
                    if persistent.scene4 == 1 or persistent.gameend == 1:
                        imagebutton idle 'gui/extra/1/sc4_idle.png' hover 'gui/extra/1/sc4_hover.png' action [ SetVariable("ecg_scenemove_scene", "chapter4"), Show("chapter_scenemove") ]
                    else:
                        imagebutton idle 'gui/extra/1/scnone.png' hover 'gui/extra/1/scnone.png'
                hbox:
                    spacing 10
                    if persistent.scene5 == 1 or persistent.gameend == 1:
                        imagebutton idle 'gui/extra/1/sc5_idle.png' hover 'gui/extra/1/sc5_hover.png' action [ SetVariable("ecg_scenemove_scene", "chapter5"), Show("chapter_scenemove") ]
                    else:
                        imagebutton idle 'gui/extra/1/scnone.png' hover 'gui/extra/1/scnone.png'
                    if persistent.scene6 == 1 or persistent.gameend == 1:
                        imagebutton idle 'gui/extra/1/sc6_idle.png' hover 'gui/extra/1/sc6_hover.png' action [ SetVariable("ecg_scenemove_scene", "chapter6"), Show("chapter_scenemove") ]
                    else:
                        imagebutton idle 'gui/extra/1/scnone.png' hover 'gui/extra/1/scnone.png'
                hbox:
                    spacing 10
                    if persistent.scene7 == 1 or persistent.gameend == 1:
                        imagebutton idle 'gui/extra/1/sc7_idle.png' hover 'gui/extra/1/sc7_hover.png' action [ SetVariable("ecg_scenemove_scene", "chapter7"), Show("chapter_scenemove") ]
                    else:
                        imagebutton idle 'gui/extra/1/scnone.png' hover 'gui/extra/1/scnone.png'
                    if persistent.scenev == 1 or persistent.gameend == 1:
                        imagebutton idle 'gui/extra/1/sc8_idle.png' hover 'gui/extra/1/sc8_hover.png' action [ SetVariable("ecg_scenemove_scene", "chapter7_lastwish"), Show("chapter_scenemove") ]
                    else:
                        imagebutton idle 'gui/extra/1/scnone.png' hover 'gui/extra/1/scnone.png'

        if extrawindow == 2:
            if ecg_page_g == 1:
                vbox:
                    xalign 0.0
                    yalign 0.5
                    xpos 866
                    ypos 360
                    spacing 9
                    imagebutton idle 'gui/extra/btnprevious_hover.png' hover 'gui/extra/btnprevious_idle.png'
                    imagebutton idle 'gui/extra/btnnext_idle.png' hover 'gui/extra/btnnext_hover.png' action SetVariable("ecg_page_g", ecg_page_g + 1)
            else:
                if ecg_page_g == 4:
                    vbox:
                        xalign 0.0
                        yalign 0.5
                        xpos 866
                        ypos 360
                        spacing 9
                        imagebutton idle 'gui/extra/btnprevious_idle.png' hover 'gui/extra/btnprevious_hover.png' action SetVariable("ecg_page_g", ecg_page_g - 1)
                        imagebutton idle 'gui/extra/btnnext_hover.png' hover 'gui/extra/btnnext_idle.png'
                else:
                    vbox:
                        xalign 0.0
                        yalign 0.5
                        xpos 866
                        ypos 360
                        spacing 9
                        imagebutton idle 'gui/extra/btnprevious_idle.png' hover 'gui/extra/btnprevious_hover.png' action SetVariable("ecg_page_g", ecg_page_g - 1)
                        imagebutton idle 'gui/extra/btnnext_idle.png' hover 'gui/extra/btnnext_hover.png' action SetVariable("ecg_page_g", ecg_page_g + 1)
            text "%d / 4" % ecg_page_g size 16.06 color "#c4c0c2" xalign 0.5 yalign 1.0 xpos 899 ypos 470
            
            if ecg_page_g == 1:
                hbox:
                    xalign 0.0
                    yalign 0.0
                    xpos 303
                    ypos 72
                    spacing 8
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_1 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_1.png' hover 'gui/extra/2/g_1_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_1") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg1_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_2 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_2.png' hover 'gui/extra/2/g_2_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_2") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg2_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'  
                hbox:
                    xalign 0.0
                    yalign 0.0
                    xpos 303
                    ypos 278
                    spacing 8
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_3 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_3.png' hover 'gui/extra/2/g_3_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_3") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg3_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_4 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_4.png' hover 'gui/extra/2/g_4_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_4") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg4_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                hbox:
                    xalign 0.0
                    yalign 0.0
                    xpos 303
                    ypos 484
                    spacing 8
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_5 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_5.png' hover 'gui/extra/2/g_5_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_5") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg5_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_6 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_6.png' hover 'gui/extra/2/g_6_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_6") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg6_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
            if ecg_page_g == 2:
                hbox:
                    xalign 0.0
                    yalign 0.0
                    xpos 303
                    ypos 72
                    spacing 8
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_7 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_7.png' hover 'gui/extra/2/g_7_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_7") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg7_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_8 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_8.png' hover 'gui/extra/2/g_8_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_8") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg8_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'  
                hbox:
                    xalign 0.0
                    yalign 0.0
                    xpos 303
                    ypos 278
                    spacing 8
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_9 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_9.png' hover 'gui/extra/2/g_9_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_9") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg9_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_10 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_10.png' hover 'gui/extra/2/g_10_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_10") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg10_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                hbox:
                    xalign 0.0
                    yalign 0.0
                    xpos 303
                    ypos 484
                    spacing 8
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_11 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_11.png' hover 'gui/extra/2/g_11_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_11") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg11_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_12 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_12.png' hover 'gui/extra/2/g_12_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_12") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg12_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
            if ecg_page_g == 3:
                hbox:
                    xalign 0.0
                    yalign 0.0
                    xpos 303
                    ypos 72
                    spacing 8
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_13 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_13.png' hover 'gui/extra/2/g_13_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_13") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg13_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_14 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_14.png' hover 'gui/extra/2/g_14_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_14") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg14_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'  
                hbox:
                    xalign 0.0
                    yalign 0.0
                    xpos 303
                    ypos 278
                    spacing 8
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_15 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_15.png' hover 'gui/extra/2/g_15_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_15") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "ecg15_label"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_16 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_16.png' hover 'gui/extra/2/g_16_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_16") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action ShowMenu("ecg_scenemove_lastwish")
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                hbox:
                    xalign 0.0
                    yalign 0.0
                    xpos 303
                    ypos 484
                    spacing 8
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_17 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_17.png' hover 'gui/extra/2/g_17_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_17") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action ShowMenu("ecg_scenemove_lastwish")
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_18 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_18.png' hover 'gui/extra/2/g_18_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_18") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action ShowMenu("ecg_scenemove_lastwish")
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
            if ecg_page_g == 4:
                hbox:
                    xalign 0.0
                    yalign 0.0
                    xpos 303
                    ypos 72
                    spacing 8
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_19 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_19.png' hover 'gui/extra/2/g_19_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_19") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "chapter7_1"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'
                    vbox:
                        xalign 0.0
                        yalign 0.0
                        spacing 0
                        if persistent.ecg_g_20 == 1 or persistent.gameend == 1:
                            imagebutton idle 'gui/extra/2/g_20.png' hover 'gui/extra/2/g_20_.png' action [ SetVariable("ecgthumbpg", 1), ShowMenu("ecg_g_20") ]
                            imagebutton idle 'gui/extra/2/readback_idle.png' hover 'gui/extra/2/readback_hover.png' action [ SetVariable("ecg_scenemove_scene", "chapter7_3"), Show("ecg_scenemove") ]
                        else:
                            imagebutton idle 'gui/extra/2/ecgnone.png' hover 'gui/extra/2/ecgnone.png'  
        if extrawindow == 3:
            vbox:
                xalign 0.0
                yalign 0.0
                xpos 297
                ypos 80
                spacing 5
                if persistent.gameend == 1:
                    imagebutton idle 'gui/extra/3/btn1.png' hover 'gui/extra/3/btn1_.png' action [ SetVariable("ecg_scenemove_scene", "chapter7_2"), Show("chapter_scenemove") ]
                    imagebutton idle 'gui/extra/3/btn2.png' hover 'gui/extra/3/btn2_.png' action [ SetVariable("ecg_scenemove_scene", "lastedmovie"), Show("chapter_scenemove") ]
                else:
                    imagebutton idle 'gui/extra/3/endnone1.png'
                    imagebutton idle 'gui/extra/3/endnone2.png'


screen ecg_g_1:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a1.jpg' action Hide("ecg_g_1") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_2:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a2.jpg' action Hide("ecg_g_2") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_3:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a3_1.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 2:
        imagebutton idle 'gui/extra/2/ecgthumbs/a3_2.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 3:
        imagebutton idle 'gui/extra/2/ecgthumbs/a3_3.jpg' action Hide("ecg_g_3") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_4:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a4_1.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 2:
        imagebutton idle 'gui/extra/2/ecgthumbs/a4_2.jpg' action Hide("ecg_g_4") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_5:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a5.jpg' action Hide("ecg_g_5") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_6:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a6_1.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 2:
        imagebutton idle 'gui/extra/2/ecgthumbs/a6_2.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 3:
        imagebutton idle 'gui/extra/2/ecgthumbs/a6_3.jpg' action Hide("ecg_g_6") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_7:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a7_1.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 2:
        imagebutton idle 'gui/extra/2/ecgthumbs/a7_2.jpg' action Hide("ecg_g_7") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_8:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a8_1.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 2:
        imagebutton idle 'gui/extra/2/ecgthumbs/a8_2.jpg' action Hide("ecg_g_8") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_9:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a9.jpg' action Hide("ecg_g_9") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_10:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a10_1.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 2:
        imagebutton idle 'gui/extra/2/ecgthumbs/a10_2.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 3:
        imagebutton idle 'gui/extra/2/ecgthumbs/a10_3.jpg' action Hide("ecg_g_10") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_11:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a11.jpg' action Hide("ecg_g_11") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_12:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a12.jpg' action Hide("ecg_g_12") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_13:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a13_1.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 2:
        imagebutton idle 'gui/extra/2/ecgthumbs/a13_2.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 3:
        imagebutton idle 'gui/extra/2/ecgthumbs/a13_3.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 4:
        imagebutton idle 'gui/extra/2/ecgthumbs/a13_4.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 5:
        imagebutton idle 'gui/extra/2/ecgthumbs/a13_5.jpg' action Hide("ecg_g_13") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_14:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a14_1.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 2:
        imagebutton idle 'gui/extra/2/ecgthumbs/a14_2.jpg' action Hide("ecg_g_14") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_15:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a15_1.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 2:
        imagebutton idle 'gui/extra/2/ecgthumbs/a15_2.jpg' action Hide("ecg_g_15") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_16:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a16.jpg' action Hide("ecg_g_16") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_17:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a17.jpg' action Hide("ecg_g_17") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_18:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a18_1.jpg' action SetVariable("ecgthumbpg", ecgthumbpg + 1) xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans
    if ecgthumbpg == 2:
        imagebutton idle 'gui/extra/2/ecgthumbs/a18_2.jpg' action Hide("ecg_g_18") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_19:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a19.jpg' action Hide("ecg_g_19") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_g_20:
    if ecgthumbpg == 1:
        imagebutton idle 'gui/extra/2/ecgthumbs/a20.jpg' action Hide("ecg_g_20") xalign 0.0 yalign 0.0 xpos 0.0 ypos 0.0 at ecgthumbtrans

screen ecg_scenemove:
    if persistent.falsecursormove != 1:
        on "show":
            action MouseMove(x=110, y=620, duration=.3)
    modal True
    
    add 'gui/window/bg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at yesnotrans_1
    text "해당 장면으로 바로 이동할까요?":
        xalign 0
        yalign 1.0
        xpos 57
        ypos 524
        line_leading 13
        size 51.81
        at yesnotrans_2
        

    
        #thumb_shadow "selfexplanitory.png"
    imagebutton idle 'gui/window/btn1_idle.png' hover 'gui/window/btn1_hover.png' xpos 57 ypos 572 action [ SetVariable("ecg_scenemove_true", 1), Start("ecg_scenemove_label") ] at yesnotrans_3
    imagebutton idle 'gui/window/btn2_idle.png' hover 'gui/window/btn2_hover.png' xpos 180 ypos 572 action Hide("ecg_scenemove") at yesnotrans_4
    # 마우스 우클릭과 esc 키는 No 버튼과 같다.
    key "game_menu" action Hide("ecg_scenemove")



screen chapter_scenemove:
    if persistent.falsecursormove != 1:
        on "show":
            action MouseMove(x=110, y=620, duration=.3)
    modal True
    
    add 'gui/window/bg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at yesnotrans_1
    text "해당 장면으로 바로 이동할까요?": #\n{size=30}컷 신을 UI 없이 보려면 설정에서 '컷 신 UI 숨기기'를 활성화해주세요.{/size}":
        xalign 0.0
        yalign 1.0
        xpos 57
        ypos 524
        line_leading 13
        size 51.81
        at yesnotrans_2
        

    
        #thumb_shadow "selfexplanitory.png"
    imagebutton idle 'gui/window/btn1_idle.png' hover 'gui/window/btn1_hover.png' xpos 57 ypos 572 action Start("ecg_scenemove_label") at yesnotrans_3
    imagebutton idle 'gui/window/btn2_idle.png' hover 'gui/window/btn2_hover.png' xpos 180 ypos 572 action Hide("chapter_scenemove") at yesnotrans_4
    # 마우스 우클릭과 esc 키는 No 버튼과 같다.
    key "game_menu" action Hide("chapter_scenemove")



screen ecg_scenemove_lastwish:
    if persistent.falsecursormove != 1:
        on "show":
            action MouseMove(x=110, y=620, duration=.3)
    modal True
    
    add 'gui/window/bg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at yesnotrans_1
    text "'마지막 소원'에서 다시 볼 수 있어요.\n'장면' 탭으로 바로 이동할까요?":
        xalign 0
        yalign 1.0
        xpos 57
        ypos 524
        line_leading 13
        size 51.81
        at yesnotrans_2
        

    
        #thumb_shadow "selfexplanitory.png"
    imagebutton idle 'gui/window/btn1_idle.png' hover 'gui/window/btn1_hover.png' xpos 57 ypos 572 action [ SetVariable("extrawindow", 1), Hide("ecg_scenemove_lastwish") ] at yesnotrans_3
    imagebutton idle 'gui/window/btn2_idle.png' hover 'gui/window/btn2_hover.png' xpos 180 ypos 572 action Hide("ecg_scenemove_lastwish") at yesnotrans_4
    # 마우스 우클릭과 esc 키는 No 버튼과 같다.
    key "game_menu" action Hide("ecg_scenemove_lastwish")


screen beautiful_ux_1:
    key "s" action NullAction()
    #key "n" action NullAction()
    if persistent.falsecursormove != 1:
        on "show":
            action MouseMove(x=110, y=620, duration=.3)
    modal True
    
    add 'gui/window/bg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at yesnotrans_1
    text "정말로 종료할까요?\n{size=30}'유려한 인터페이스'를 적용하려면 종료 후 재시작이 필요합니다.\n종료된 후, 다시 앱을 실행해주세요.{/size}":
        xalign 0.0
        yalign 1.0
        xpos 57
        ypos 524
        line_leading 13
        size 51.81
        at yesnotrans_2

    
        #thumb_shadow "selfexplanitory.png"
    imagebutton idle 'gui/window/btn1_idle.png' hover 'gui/window/btn1_hover.png' xpos 57 ypos 572 action [ SetVariable("persistent.uihigh", 1), Quit(confirm=False) ] at yesnotrans_3
    imagebutton idle 'gui/window/btn2_idle.png' hover 'gui/window/btn2_hover.png' xpos 180 ypos 572 action Hide("beautiful_ux_1") at yesnotrans_4
    # 마우스 우클릭과 esc 키는 No 버튼과 같다.
    key "game_menu" action Hide("beautiful_ux_1")


screen beautiful_ux_0:
    key "s" action NullAction()
    #key "n" action NullAction()
    if persistent.falsecursormove != 1:
        on "show":
            action MouseMove(x=110, y=620, duration=.3)
    modal True
    
    add 'gui/window/bg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at yesnotrans_1
    text "정말로 종료할까요?\n{size=30}'유려한 인터페이스'를 해제하려면 종료 후 재시작이 필요합니다.\n종료된 후, 다시 앱을 실행해주세요.{/size}":
        xalign 0.0
        yalign 1.0
        xpos 57
        ypos 524
        line_leading 13
        size 51.81
        at yesnotrans_2

    
        #thumb_shadow "selfexplanitory.png"
    imagebutton idle 'gui/window/btn1_idle.png' hover 'gui/window/btn1_hover.png' xpos 57 ypos 572 action [ SetVariable("persistent.uihigh", 0), Quit(confirm=False) ] at yesnotrans_3
    imagebutton idle 'gui/window/btn2_idle.png' hover 'gui/window/btn2_hover.png' xpos 180 ypos 572 action Hide("beautiful_ux_0") at yesnotrans_4
    # 마우스 우클릭과 esc 키는 No 버튼과 같다.
    key "game_menu" action Hide("beautiful_ux_0")


screen staff:
    #tag menu
    modal True

    if mainwindow == True:
        if persistent.gameend == 1:
            if persistent.giveher == 1:
                if renpy.android == True or renpy.ios == True:
                    add 'gui/blur/0/android/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
                else:
                    add 'gui/blur/0/steam/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
            else:
                if renpy.android == True or renpy.ios == True:
                    add 'gui/blur/1/android/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
                else:
                    add 'gui/blur/1/steam/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
        else:
            if renpy.android == True or renpy.ios == True:
                add 'gui/blur/0/android/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
            else:
                add 'gui/blur/0/steam/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur

    window:
        top_margin 0
        bottom_margin 0
        left_margin 0
        right_margin 0
        top_padding 0
        bottom_padding 0
        left_padding 0
        right_padding 0
        background None
        foreground None
        xalign 0
        yalign 0
        xpos 0
        ypos 0
        at windowtrans
        add 'gui/staff/staffbg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
#        imagebutton idle 'gui/staff/btnclose_idle.png' hover 'gui/staff/btnclose_hover.png' action Hide("staff") xpos 1130 ypos 360 xalign 0.5 yalign 0.5
        #imagebutton idle 'gui/staff/btn2_on.png' hover 'gui/staff/btn2_off.png' action SetVariable("staffwindow", 2) xpos 39 ypos 488 xalign 0.0 yalign 0.0
        #imagebutton idle 'gui/staff/btn1_on.png' hover 'gui/staff/btn1_off.png' action SetVariable("staffwindow", 1) xpos 39 ypos 573 xalign 0.0 yalign 0.0
        #imagebutton idle 'gui/staff/ofl.png' hover 'gui/staff/ofl_.png' action OpenURL("https://www.renpy.org/doc/html/license.html") xpos 59 ypos 238

        if staffwindow == 2:
            add 'gui/staff/btn2_on.png' xpos 39 ypos 488
            imagebutton idle 'gui/staff/btn1_off.png' hover 'gui/staff/btn1_on.png' action SetVariable("staffwindow", 1) xpos 39 ypos 573 xalign 0.0 yalign 0.0
        if staffwindow == 1:
            imagebutton idle 'gui/staff/btn2_off.png' hover 'gui/staff/btn2_on.png' action SetVariable("staffwindow", 2) xpos 39 ypos 488 xalign 0.0 yalign 0.0
            add 'gui/staff/btn1_on.png' xpos 39 ypos 573
        

        add 'gui/staff/thanksto.png' xpos 58 ypos 286


        if staffwindow == 2:
            viewport id "support_scroll":
                area (280,68,650,595)
                draggable True
                mousewheel True
                vbox:
                    #spacing 20
                    add 'gui/staff/supporterlist.png' 
            vbar value YScrollValue("support_scroll"):
                xalign 0.0 yalign 0.0
                xpos 955 ypos 76
                xminimum 30
                ymaximum 580
                base_bar None
                thumb "gui/bar/bar_thumb_scroll.png"
            imagebutton idle 'gui/staff/btnclose_idle.png' hover 'gui/staff/btnclose_hover.png' action Hide("staff") xpos 1130 ypos 360 xalign 0.5 yalign 0.5
            imagebutton idle 'gui/staff/ofl.png' hover 'gui/staff/ofl_.png' action OpenURL("https://www.renpy.org/doc/html/license.html") xpos 59 ypos 238
        if staffwindow == 1:
            window:
                top_margin 0
                bottom_margin 0
                left_margin 0
                right_margin 0
                top_padding 0
                bottom_padding 0
                left_padding 0
                right_padding 0
                background None
                foreground None
                xalign 0
                yalign 0
                xpos 271
                ypos 70
                add 'gui/staff/staffs.png'
                imagebutton idle 'gui/staff/btnsns_idle.png' hover 'gui/staff/btnsns_hover.png' action OpenURL("https://twitter.com/luetipmidnightw") xpos 268 ypos 78 xalign 0.0 yalign 0.0
                #imagebutton idle 'gui/staff/btnsns_idle.png' hover 'gui/staff/btnsns_hover.png' action OpenURL("https://twitter.com/pomeloid") xpos 599 ypos 78 xalign 0.0 yalign 0.0
                imagebutton idle 'gui/staff/btnsns_idle.png' hover 'gui/staff/btnsns_hover.png' action OpenURL("https://twitter.com/uxu_oxo_") xpos 268 ypos 277 xalign 0.0 yalign 0.0
                #imagebutton idle 'gui/staff/btnsns_idle.png' hover 'gui/staff/btnsns_hover.png' action OpenURL("https://twitter.com/hyunesis") xpos 599 ypos 277 xalign 0.0 yalign 0.0
                imagebutton idle 'gui/staff/btnhp_idle.png' hover 'gui/staff/btnhp_hover.png' action OpenURL("http://midnightworks.info/") xpos 534 ypos 512 xalign 0.0 yalign 0.0
            imagebutton idle 'gui/staff/btnclose_idle.png' hover 'gui/staff/btnclose_hover.png' action Hide("staff") xpos 1130 ypos 360 xalign 0.5 yalign 0.5
            imagebutton idle 'gui/staff/ofl.png' hover 'gui/staff/ofl_.png' action OpenURL("https://www.renpy.org/doc/html/license.html") xpos 59 ypos 238
##############################################################################
# 환경설정 화면
#
# 환경설정을 변경할 수 있는 스크린.
# http://www.renpy.org/doc/html/screen_special.html#prefereces

screen preferences:
    #tag menu
    key "s" action NullAction()
    #key "n" action NullAction()
    modal True
    if mainwindow == True:
        if persistent.gameend == 1:
            if persistent.giveher == 1:
                if renpy.android == True or renpy.ios == True:
                    add 'gui/blur/0/android/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
                else:
                    add 'gui/blur/0/steam/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
            else:
                if renpy.android == True or renpy.ios == True:
                    add 'gui/blur/1/android/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
                else:
                    add 'gui/blur/1/steam/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
        else:
            if renpy.android == True or renpy.ios == True:
                add 'gui/blur/0/android/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
            else:
                add 'gui/blur/0/steam/menu.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at mainblur
    window:
        top_margin 0
        bottom_margin 0
        left_margin 0
        right_margin 0
        top_padding 0
        bottom_padding 0
        left_padding 0
        right_padding 0
        background None
        foreground None
        xalign 0
        yalign 0
        xpos 0
        ypos 0
        at windowtrans

        # 네비게이션 스크린을 포함한다.
        #use navigation
        if mainwindow == True:
            imagebutton idle 'gui/settings/easter.png' hover 'gui/settings/easter.png' action If(eastervalue >= 9, true = [ ShowMenu("entfunctionscreen"), SetVariable("eastervalue", 0)], false = SetVariable("eastervalue", eastervalue + 1)) xalign 0.0 yalign 0.0 xpos 164 ypos 135
        add 'gui/settings/bg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
        #if mainwindow == True:
        #    imagebutton idle 'gui/settings/btnclose_idle.png' hover 'gui/settings/btnclose_hover.png' action Return() xpos 1130 ypos 360 xalign 0.5 yalign 0.5
        #else:
        #    imagebutton idle 'gui/settings/btnclose_idle.png' hover 'gui/settings/btnclose_hover.png' action Hide("preferences") xpos 1130 ypos 360 xalign 0.5 yalign 0.5
        imagebutton idle 'gui/settings/btnclose_idle.png' hover 'gui/settings/btnclose_hover.png' action [ Hide("preferences"), SetVariable("eastervalue", 0) ] xpos 1130 ypos 360 xalign 0.5 yalign 0.5
        bar value Preference("text speed"):
            xalign 0.0 yalign 0.0
            xpos 379 ypos 160
            xmaximum 361
            ymaximum 72
            left_bar Frame("gui/bar/bar_empty.png", 33, 0)
            right_bar Frame("gui/bar/bar_full.png", 33, 0)
            thumb_offset 37
            left_gutter 20
            right_gutter 20
            thumb "gui/bar/bar_thumb.png"
        bar value Preference("auto-forward time"):
            xalign 0.0 yalign 0.0
            xpos 379 ypos 269
            xmaximum 361
            ymaximum 72
            left_bar Frame("gui/bar/bar_empty.png", 33, 0)
            right_bar Frame("gui/bar/bar_full.png", 33, 0)
            thumb_offset 37
            left_gutter 20
            right_gutter 20
            bar_invert True
            thumb "gui/bar/bar_thumb.png"
        bar value Preference("music volume"):
            xalign 0.0 yalign 0.0
            xpos 379 ypos 465
            xmaximum 361
            ymaximum 72
            left_bar Frame("gui/bar/bar_empty.png", 33, 0)
            right_bar Frame("gui/bar/bar_full.png", 33, 0)
            thumb_offset 37
            left_gutter 20
            right_gutter 20
            thumb "gui/bar/bar_thumb.png"
        bar value Preference("sound volume"):
            xalign 0.0 yalign 0.0
            xpos 379 ypos 574
            xmaximum 361
            ymaximum 72
            left_bar Frame("gui/bar/bar_empty.png", 33, 0)
            right_bar Frame("gui/bar/bar_full.png", 33, 0)
            thumb_offset 37
            left_gutter 20
            right_gutter 20
            thumb "gui/bar/bar_thumb.png"
        
        imagebutton idle 'gui/settings/btnchr1_idle.png' hover 'gui/settings/btnchr1_hover.png' action ShowMenu("preferences_voice1") xpos 751 ypos 438 xalign 0.0 yalign 0.0
        imagebutton idle 'gui/settings/btnchr2_idle.png' hover 'gui/settings/btnchr2_hover.png' action ShowMenu("preferences_voice2") xpos 751 ypos 513 xalign 0.0 yalign 0.0
        imagebutton idle 'gui/settings/btnchr3_idle.png' hover 'gui/settings/btnchr3_hover.png' action ShowMenu("preferences_voice3") xpos 751 ypos 583 xalign 0.0 yalign 0.0
        imagebutton idle 'gui/settings/btnchr4_idle.png' hover 'gui/settings/btnchr4_hover.png' action ShowMenu("preferences_voice4") xpos 867 ypos 616 xalign 0.0 yalign 0.0
        
        vbox:
            #style_group "quick"
            spacing 25
            xalign 0.0
            yalign 1.0
            xpos 62
            ypos 657
            if renpy.ios or renpy.android != True:
                if persistent.falsecursormove == 1:
                    imagebutton idle 'gui/settings/useful4_2.png' hover 'gui/settings/useful4_2.png' action SetVariable("persistent.falsecursormove", 0)
                else:
                    imagebutton idle 'gui/settings/useful4_1.png' hover 'gui/settings/useful4_1.png' action SetVariable("persistent.falsecursormove", 1)
            if renpy.android == True:
                if persistent.uihigh == 1:
                    imagebutton idle 'gui/settings/useful3_1.png' hover 'gui/settings/useful3_1.png' action ShowMenu("beautiful_ux_0")
                else:
                    imagebutton idle 'gui/settings/useful3_2.png' hover 'gui/settings/useful3_2.png' action ShowMenu("beautiful_ux_1")
            if persistent.saveloadpage == 1:
                imagebutton idle 'gui/settings/useful2_1.png' hover 'gui/settings/useful2_1.png' action SetVariable("persistent.saveloadpage", 0)
            else:
                imagebutton idle 'gui/settings/useful2_2.png' hover 'gui/settings/useful2_2.png' action SetVariable("persistent.saveloadpage", 1)
            if preferences.voice_sustain == True:
                imagebutton idle 'gui/settings/useful1_2.png' hover 'gui/settings/useful1_2.png' action Preference("voice sustain", "disable")
            else:
                if preferences.voice_sustain == False:
                    imagebutton idle 'gui/settings/useful1_1.png' hover 'gui/settings/useful1_1.png' action Preference("voice sustain", "enable")
            

        #imagebutton idle 'gui/settings/btnchk_idle.png' hover 'gui/settings/btnchk_hover.png' action Play("sound", config.sample_sound) xpos 1180 ypos 490 xalign 0.5 yalign 0.5
        if preferences.skip_unseen == False:
            add 'gui/settings/btn1_hover.png' xpos 774 ypos 203
            imagebutton idle 'gui/settings/btn2_idle.png' hover 'gui/settings/btn2_hover.png' action Preference("skip", "all") xpos 774 ypos 288 xalign 0.0 yalign 0.0
        else:
            imagebutton idle 'gui/settings/btn1_idle.png' hover 'gui/settings/btn1_hover.png' action Preference("skip", "seen") xpos 774 ypos 203 xalign 0.0 yalign 0.0
            add 'gui/settings/btn2_hover.png' xpos 774 ypos 288
        
        if preferences.fullscreen == True:
            imagebutton idle 'gui/settings/btn_screen_window_hover.png' hover 'gui/settings/btn_screen_window_idle.png' action Preference("display", "window") xpos 719 ypos 85 xalign 0.0 yalign 0.0
            add 'gui/settings/btn_screen_full_idle.png' xpos 783 ypos 85
        else:
            add 'gui/settings/btn_screen_window_idle.png' xpos 719 ypos 85
            imagebutton idle 'gui/settings/btn_screen_full_hover.png' hover 'gui/settings/btn_screen_full_idle.png' action Preference("display", "fullscreen") xpos 783 ypos 85 xalign 0.0 yalign 0.0




screen preferences_voice1:
    #tag menu
    key "s" action NullAction()
    #key "n" action NullAction()
    modal True
    add 'gui/settings/voiceshd.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at voicetrans_bg
    imagebutton idle 'gui/settings/btnclose_idle.png' hover 'gui/settings/btnclose_hover.png' action Hide("preferences_voice1") xpos 1009 ypos 376 xalign 0.0 yalign 0.0  at voicetrans_close
    window:
        top_margin 0
        bottom_margin 0
        left_margin 0
        right_margin 0
        top_padding 0
        bottom_padding 0
        left_padding 0
        right_padding 0
        background None
        foreground None
        xalign 0
        yalign 0
        xpos 864
        ypos 497
        at voicetrans_bar
        add 'gui/settings/voicebarbg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
        bar value SetCharacterVolume("heroine1"):
            xalign 0.0 yalign 0.0
            xpos 23 ypos 4
            xmaximum 361
            ymaximum 72
            left_bar Frame("gui/bar/bar_empty.png", 33, 0)
            right_bar Frame("gui/bar/bar_full.png", 33, 0)
            thumb_offset 37
            left_gutter 20
            right_gutter 20
            thumb "gui/bar/bar_thumb.png"
        text "{alpha=0.5}소녀{/alpha}" size 25 xalign 0.5 yalign 0.0 xpos 204 ypos 110
        if GetCharacterVolume("heroine1") == 0.0:
            imagebutton idle 'gui/settings/voicex_hover.png' action SetCharacterVolume("heroine1", 1.0) xalign 0.0 yalign 0.0 xpos 324 ypos 107
        else:
            imagebutton idle 'gui/settings/voicex_idle.png' action SetCharacterVolume("heroine1", 0.0) xalign 0.0 yalign 0.0 xpos 324 ypos 107


    
screen preferences_voice2:
    #tag menu
    key "s" action NullAction()
    #key "n" action NullAction()
    modal True
    add 'gui/settings/voiceshd.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at voicetrans_bg
    imagebutton idle 'gui/settings/btnclose_idle.png' hover 'gui/settings/btnclose_hover.png' action Hide("preferences_voice2") xpos 1009 ypos 376 xalign 0.0 yalign 0.0  at voicetrans_close
    window:
        top_margin 0
        bottom_margin 0
        left_margin 0
        right_margin 0
        top_padding 0
        bottom_padding 0
        left_padding 0
        right_padding 0
        background None
        foreground None
        xalign 0
        yalign 0
        xpos 864
        ypos 497
        at voicetrans_bar
        add 'gui/settings/voicebarbg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
        bar value SetCharacterVolume("heroine2"):
            xalign 0.0 yalign 0.0
            xpos 23 ypos 4
            xmaximum 361
            ymaximum 72
            left_bar Frame("gui/bar/bar_empty.png", 33, 0)
            right_bar Frame("gui/bar/bar_full.png", 33, 0)
            thumb_offset 37
            left_gutter 20
            right_gutter 20
            thumb "gui/bar/bar_thumb.png"
        text "{alpha=0.5}유미{/alpha}" size 25 xalign 0.5 yalign 0.0 xpos 204 ypos 110
        if GetCharacterVolume("heroine2") == 0.0:
            imagebutton idle 'gui/settings/voicex_hover.png' action SetCharacterVolume("heroine2", 1.0) xalign 0.0 yalign 0.0 xpos 324 ypos 107
        else:
            imagebutton idle 'gui/settings/voicex_idle.png' action SetCharacterVolume("heroine2", 0.0) xalign 0.0 yalign 0.0 xpos 324 ypos 107



screen preferences_voice3:
    #tag menu
    key "s" action NullAction()
    #key "n" action NullAction()
    modal True
    add 'gui/settings/voiceshd.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at voicetrans_bg
    imagebutton idle 'gui/settings/btnclose_idle.png' hover 'gui/settings/btnclose_hover.png' action Hide("preferences_voice3") xpos 1009 ypos 376 xalign 0.0 yalign 0.0  at voicetrans_close
    window:
        top_margin 0
        bottom_margin 0
        left_margin 0
        right_margin 0
        top_padding 0
        bottom_padding 0
        left_padding 0
        right_padding 0
        background None
        foreground None
        xalign 0
        yalign 0
        xpos 864
        ypos 497
        at voicetrans_bar
        add 'gui/settings/voicebarbg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
        bar value SetCharacterVolume("heroine3"):
            xalign 0.0 yalign 0.0
            xpos 23 ypos 4
            xmaximum 361
            ymaximum 72
            left_bar Frame("gui/bar/bar_empty.png", 33, 0)
            right_bar Frame("gui/bar/bar_full.png", 33, 0)
            thumb_offset 37
            left_gutter 20
            right_gutter 20
            thumb "gui/bar/bar_thumb.png"
        text "{alpha=0.5}현지{/alpha}" size 25 xalign 0.5 yalign 0.0 xpos 204 ypos 110
        if GetCharacterVolume("heroine3") == 0.0:
            imagebutton idle 'gui/settings/voicex_hover.png' action SetCharacterVolume("heroine3", 1.0) xalign 0.0 yalign 0.0 xpos 324 ypos 107
        else:
            imagebutton idle 'gui/settings/voicex_idle.png' action SetCharacterVolume("heroine3", 0.0) xalign 0.0 yalign 0.0 xpos 324 ypos 107



init -2:
    style pref_frame:
        xfill True
        xmargin 5
        top_margin 5

    style pref_vbox:
        xfill True

    style pref_button:
        size_group "pref"
        xalign 1.0

    style pref_slider:
        xmaximum 192
        xalign 1.0

    style soundtest_button:
        xalign 1.0
    $ readchange = False
    


screen preferences_voice4:
    #tag menu
    key "s" action NullAction()
    #key "n" action NullAction()
    modal True
    add 'gui/settings/voiceshd.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at voicetrans_bg
    imagebutton idle 'gui/settings/btnclose_idle.png' hover 'gui/settings/btnclose_hover.png' action Hide("preferences_voice4") xpos 1009 ypos 376 xalign 0.0 yalign 0.0  at voicetrans_close
    window:
        top_margin 0
        bottom_margin 0
        left_margin 0
        right_margin 0
        top_padding 0
        bottom_padding 0
        left_padding 0
        right_padding 0
        background None
        foreground None
        xalign 0
        yalign 0
        xpos 864
        ypos 497
        at voicetrans_bar
        add 'gui/settings/voicebarbg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0
        bar value SetCharacterVolume("othervoices"):
            xalign 0.0 yalign 0.0
            xpos 23 ypos 4
            xmaximum 361
            ymaximum 72
            left_bar Frame("gui/bar/bar_empty.png", 33, 0)
            right_bar Frame("gui/bar/bar_full.png", 33, 0)
            thumb_offset 37
            left_gutter 20
            right_gutter 20
            thumb "gui/bar/bar_thumb.png"
        text "{alpha=0.5}기타 등장인물{/alpha}" size 25 xalign 0.5 yalign 0.0 xpos 204 ypos 110
        if GetCharacterVolume("othervoices") == 0.0:
            imagebutton idle 'gui/settings/voicex_hover.png' action SetCharacterVolume("othervoices", 1.0) xalign 0.0 yalign 0.0 xpos 324 ypos 107
        else:
            imagebutton idle 'gui/settings/voicex_idle.png' action SetCharacterVolume("othervoices", 0.0) xalign 0.0 yalign 0.0 xpos 324 ypos 107



init -2:
    style pref_frame:
        xfill True
        xmargin 5
        top_margin 5

    style pref_vbox:
        xfill True

    style pref_button:
        size_group "pref"
        xalign 1.0

    style pref_slider:
        xmaximum 192
        xalign 1.0

    style soundtest_button:
        xalign 1.0
    $ readchange = False

##############################################################################
# 예/아니오 확인 화면
#
# 예 또는 아니오를 묻는 스크린.
# http://www.renpy.org/doc/html/screen_special.html#yesno-prompt



screen yesno_prompt:
    key "s" action NullAction()
    #key "n" action NullAction()
    if persistent.falsecursormove != 1:
        on "show":
            action MouseMove(x=110, y=620, duration=.3)
    modal True
    
    add 'gui/window/bg.png' xalign 0.0 yalign 0.0 xpos 0 ypos 0 at yesnotrans_1
    text _(message):
        xalign 0
        yalign 1.0
        xpos 57
        ypos 524
        line_leading 13
        size 51.81
        at yesnotrans_2
        

    
        #thumb_shadow "selfexplanitory.png"
    imagebutton idle 'gui/window/btn1_idle.png' hover 'gui/window/btn1_hover.png' xpos 57 ypos 572 action yes_action at yesnotrans_3
    imagebutton idle 'gui/window/btn2_idle.png' hover 'gui/window/btn2_hover.png' xpos 180 ypos 572 action no_action at yesnotrans_4



    # 마우스 우클릭과 esc 키는 No 버튼과 같다.
    key "game_menu" action no_action

init -2:
    style yesno_button:
        size_group "yesno"

    style yesno_label_text:
        text_align 0.5
        layout "subtitle"



##############################################################################
# 단축 메누 화면
#
# say 스크린에 기본적으로 포함되어 일부 유용한 기능을
# 빠르게 사용할 수 있는 버튼이 포함된 스크린.

screen notify(message):
    #if message == "Quick save complete.":
    #    if oldthink == True:
    #        add 'gui/notify/notify.png' at notifytrans_old
    #    else:
    #        add 'gui/notify/notify.png' at notifytrans

    if renpy.get_screen("main_menu"):
        timer 1 action Hide('notify')
    else:
        if renpy.get_screen("main_menu_menu"):
            timer 1 action Hide('notify')
        else:
            if store.last_label != "splashscreen":
                if oldthink == True:
                    add 'gui/notify/notify.png' at notifytrans_old
                    timer 1 action Hide('notify')
                else:
                    add 'gui/notify/notify.png' at notifytrans
                    timer 1 action Hide('notify')

    #label "[message!tq]" xalign 0.5 yalign 0.5 xpos 640 ypos 550 text_size 40

    #timer 1 action Hide('notify')

screen video_menu:
    key "s" action NullAction()
    imagebutton idle 'gui/quickbutton/btnopen_hover.png' action ShowMenu("navi") xalign 1.0 yalign 0.5 xpos 1280 ypos 360

screen video_menu_sub1:
    key "s" action NullAction()
    if video_menu_hide == 1:
        imagebutton idle 'gui/quickbutton/fulltray.png' action SetVariable("video_menu_hide", 0) xalign 0.0 yalign 0.0 xpos 0 ypos 0
    else:
        imagebutton idle 'gui/quickbutton/fulltray.png' action NullAction() xalign 0.0 yalign 1.0 xpos 1 ypos 0
        imagebutton idle 'gui/quickbutton/btnopen_hover.png' action ShowMenu("navi") xalign 1.0 yalign 0.5 xpos 1280 ypos 360
        vbox:
            xalign 1.0
            yalign 0.0
            xpos 1257
            if renpy.ios == True:
                ypos 30
            else:
                ypos 60
            spacing 8
            imagebutton idle 'gui/quickbutton/movieskip_idle.png' hover 'gui/quickbutton/movieskip_hover.png' action Call("chapter7_lastwish_skip") xalign 1.0
            imagebutton idle 'gui/quickbutton/moviehide_idle.png' hover 'gui/quickbutton/moviehide_hover.png' action SetVariable("video_menu_hide", 1) xalign 1.0

screen video_menu_sub2:
    key "s" action NullAction()
    if video_menu_hide == 1:
        imagebutton idle 'gui/quickbutton/fulltray.png' action SetVariable("video_menu_hide", 0) xalign 0.0 yalign 0.0 xpos 0 ypos 0
    else:
        imagebutton idle 'gui/quickbutton/fulltray.png' action NullAction() xalign 0.0 yalign 1.0 xpos 1 ypos 0
        imagebutton idle 'gui/quickbutton/btnopen_hover.png' action ShowMenu("navi") xalign 1.0 yalign 0.5 xpos 1280 ypos 360
        vbox:
            xalign 1.0
            yalign 0.0
            xpos 1257
            ypos 30
            spacing 8
            imagebutton idle 'gui/quickbutton/movieskip_idle.png' hover 'gui/quickbutton/movieskip_hover.png' action Call("lastedmovie_skip") xalign 1.0
            imagebutton idle 'gui/quickbutton/moviehide_idle.png' hover 'gui/quickbutton/moviehide_hover.png' action SetVariable("video_menu_hide", 1) xalign 1.0



screen button_lastwish_return:
    imagebutton idle 'gui/quickbutton/replay_idle.png' hover 'gui/quickbutton/replay_hover.png' action Call("chapter7_lastwish_return") xalign 0.0 yalign 0.0 xpos 50 ypos 50
    text "{alpha=0.34}하단의 LOG에서도 지나간 대사를 볼 수 있어요.{/alpha}" size 17 xalign 0.0 yalign 0.0 xpos 60 ypos 130

screen testbuildscreen:
    imagebutton idle 'gui/quickbutton/replay_idle.png' hover 'gui/quickbutton/replay_hover.png' action Call("chapter7_lastwish_return") xalign 0.0 yalign 0.0 xpos 50 ypos 50
    text "{alpha=0.5}테스트용 빌드에서만 보이는 화면입니다. 실제 출시되는 버전에서는 옵션 없이 처음부터 바로 시작됩니다.{/alpha}" size 20 xalign 0.5 yalign 1.0 xpos 640 ypos 710




screen quick_menu:

    # 게임 내 단축 메뉴를 추가한다.


    
    
    if quickhide == True:
        add 'gui/quickbutton/btn1_idle_.png' xpos 1920
    else:
        imagebutton idle 'gui/quickbutton/btnopen_idle.png' hover 'gui/quickbutton/btnopen_hover.png' action ShowMenu("navi") xalign 1.0 yalign 0.5 xpos 1280 ypos 360
        if oldthink == True:
            add 'gui/quickbutton/tray.png' xpos 1089 ypos 616
            imagebutton idle 'gui/quickbutton/btn4blank_.png' hover 'gui/quickbutton/btn4blank_.png' action ShowMenu('noskip') xalign 0.0 yalign 0.0 xpos 1151 ypos 670
            
            hbox:
                style_group "quick"
                spacing 3
                xalign 0.0
                yalign 0.0
                xpos 1095
                ypos 623
                vbox:
                    spacing 3
                    xalign 0.0
                    yalign 0.0
                    imagebutton idle 'gui/quickbutton/btn1_idle_.png' hover 'gui/quickbutton/btn1_hover_.png' action ShowMenu("text_history") xalign 0.5 yalign 0.5
                    imagebutton idle 'gui/quickbutton/btn2_idle_.png' hover 'gui/quickbutton/btn2_hover_.png' action renpy.curried_call_in_new_context("_hide_windows") xalign 0.5 yalign 0.5
                vbox:
                    spacing 3
                    xalign 0.0
                    yalign 0.0
                    if preferences.afm_enable == True:
                        imagebutton idle 'gui/quickbutton/btn3_hover_.png' hover 'gui/quickbutton/btn3_hover_.png' action Preference("auto-forward", "toggle") xalign 0.5 yalign 0.5
                    else:
                        imagebutton idle 'gui/quickbutton/btn3_idle_.png' hover 'gui/quickbutton/btn3_idle_.png' action Preference("auto-forward", "toggle") xalign 0.5 yalign 0.5
                    imagebutton idle 'gui/quickbutton/btn4_idle_.png' hover 'gui/quickbutton/btn4_hover_.png' action Skip() xalign 0.5 yalign 0.5
                vbox:
                    spacing 3
                    xalign 0.0
                    yalign 0.0
                    imagebutton idle 'gui/quickbutton/btn5_idle_.png' hover 'gui/quickbutton/btn5_hover_.png' action QuickSave() xalign 0.5 yalign 0.5
                    imagebutton idle 'gui/quickbutton/btn6_idle_.png' hover 'gui/quickbutton/btn6_hover_.png' action QuickLoad() xalign 0.5 yalign 0.5
        else:#일반
            add 'gui/quickbutton/tray.png' xpos 1015 ypos 555
            imagebutton idle 'gui/quickbutton/btn4blank.png' hover 'gui/quickbutton/btn4blank.png' action ShowMenu('noskip') xalign 0.0 yalign 0.0 xpos 1076 ypos 610
            
            hbox:
                style_group "quick"
                spacing 5
                xalign 0.0
                yalign 0.0
                xpos 1016
                ypos 546
                vbox:
                    spacing 5
                    xalign 0.0
                    yalign 0.0
                    imagebutton idle 'gui/quickbutton/btn1_idle.png' hover 'gui/quickbutton/btn1_hover.png' action ShowMenu("text_history") xalign 0.5 yalign 0.5
                    imagebutton idle 'gui/quickbutton/btn2_idle.png' hover 'gui/quickbutton/btn2_hover.png' action renpy.curried_call_in_new_context("_hide_windows") xalign 0.5 yalign 0.5
                vbox:
                    spacing 5
                    xalign 0.0
                    yalign 0.0
                    if preferences.afm_enable == True:
                        imagebutton idle 'gui/quickbutton/btn3_hover.png' hover 'gui/quickbutton/btn3_hover.png' action Preference("auto-forward", "toggle") xalign 0.5 yalign 0.5
                    else:
                        imagebutton idle 'gui/quickbutton/btn3_idle.png' hover 'gui/quickbutton/btn3_idle.png' action Preference("auto-forward", "toggle") xalign 0.5 yalign 0.5
                    imagebutton idle 'gui/quickbutton/btn4_idle.png' hover 'gui/quickbutton/btn4_hover.png' action Skip() xalign 0.5 yalign 0.5
                vbox:
                    spacing 5
                    xalign 0.0
                    yalign 0.0
                    imagebutton idle 'gui/quickbutton/btn5_idle.png' hover 'gui/quickbutton/btn5_hover.png' action QuickSave() xalign 0.5 yalign 0.5
                    imagebutton idle 'gui/quickbutton/btn6_idle.png' hover 'gui/quickbutton/btn6_hover.png' action QuickLoad() xalign 0.5 yalign 0.5
    

        #textbutton _("Back") action Rollback()
        #textbutton _("Save") action ShowMenu('save')
        #textbutton _("Q.Save") action QuickSave()
        #textbutton _("Q.Load") action QuickLoad()
        #textbutton _("Skip") action Skip()
        #textbutton _("F.Skip") action Skip(fast=True, confirm=True)
        #textbutton _("Auto") action Preference("auto-forward", "toggle")
        #textbutton _("Prefs") action Hide('say')

init -2:
    style quick_button:
        is default
        background None
        xpadding 5

    style quick_button_text:
        is default
        size 12
        idle_color "#8888"
        hover_color "#ccc"
        selected_idle_color "#cc08"
        selected_hover_color "#cc0"
        insensitive_color "#4448"
