init:
    transform typotrans:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos -40
            size (1280, 720)
            alpha 0.0
            easein_cubic 1.0 ypos 0 alpha 1.0
        on hide:
            easein_cubic 1.0 ypos 40 alpha 0.0

    transform otkcloudef:
        xalign 0.0
        yalign 0.0
        xpos 486
        ypos 11
        linear 40.0 xpos -797

    transform bokef_:
        xalign 0.5
        yalign 0.5
        xpos 756
        ypos 191
        zoom 1.2
        alpha 0.0
        easein_quad 0.1 zoom 1.0 alpha 1.0

    transform bokef__:
        xalign 0.5
        yalign 0.5
        xpos 393
        ypos 22
        zoom 1.2
        alpha 0.0
        pause 0.2
        easein_quad 0.1 zoom 1.0 alpha 1.0

    transform bokef___:
        xalign 0.5
        yalign 0.5
        xpos 322
        ypos 98
        zoom 1.2
        alpha 0.0
        pause 0.1
        easein_quad 0.1 zoom 1.0 alpha 1.0

    transform redskyef:
        xalign 1.0
        yalign 0.0
        xpos 2807
        ypos 0
        linear 60.0 xpos 1280 ypos 0
        repeat

    transform rotate180:
        xalign 0.5
        yalign 0.5
        rotate 180

    transform hba3ef:
        xalign 0.0
        yalign 0.0
        xpos 0
        ypos 0
        linear 90 xpos -1000

    transform ief25ef:
        xalign 0.0
        yalign 1.0
        xpos 0
        ypos 1000
        linear 30 ypos 720

    transform coffeecupbrokenef:
        xalign 0.5
        yalign 0.5
        xpos 640
        ypos 360
        zoom 0.0
        ease_cubic 0.8 zoom 1.0
        #repeat

    transform coffeecupef:
        xalign 0.5
        yalign 0.5
        xpos 640
        ypos 360
        rotate 0
        linear 3.0 rotate 360
        repeat

    transform blackwindef2:
        on show:
            xalign 0.5
            yalign 0.5
            xpos -580
            ypos 1173
            zoom 1.01
            #linear 10 xpos -3046 ypos -531 zoom 1.1

    transform blackwindef:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 640
            ypos 430
            zoom 0.26
            linear 10 xpos -580 ypos 1173 zoom 1.01

    transform oldforyouupef:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos -50
            linear 60 ypos 200

    transform whitelinemove:
        xalign 0.0
        yalign 0.0
        xpos -1280
        ypos 0
        linear 4.5 xpos 0 ypos 0

    transform chainlongef1:
        xalign 0.0
        yalign 0.0
        xpos 468
        ypos -30
        linear 15.0 xpos -2154 ypos -2656
        repeat

    transform chainlongef2:
        xalign 0.0
        yalign 0.0
        xpos -3546
        ypos -83
        linear 15.0 xpos -27 ypos -865
        repeat

    transform chainlongef3:
        xalign 0.0
        yalign 0.0
        xpos -3052
        ypos -1468
        linear 15.0 xpos -205 ypos -49
        repeat


    transform pp2:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 0.3
            ypos 0.57
            zoom 1.0
            linear 0.7 xpos 1.3 ypos -0.1 zoom 0.0

    transform pp3:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 0.3
            ypos 0.57
            zoom 0.7
            linear 40 xpos 1.3 ypos -0.1

    transform crmove:
        on show:
            xalign 0.0
            yalign 1.0
            xpos 0
            ypos 720
            linear 20 ypos 1000

    transform dissolve_f_fast:
        on show:
            alpha 0.0
            pause 0.067
            alpha 0.33
            pause 0.067
            alpha 0.66
            pause 0.067
            alpha 1.0
        on hide:
            alpha 1.0
            pause 0.067
            alpha 0.66
            pause 0.067
            alpha 0.33
            pause 0.067
            alpha 0.0

    transform dissolve_f:
        on show:
            alpha 0.0
            pause 0.067
            alpha 0.2
            pause 0.067
            alpha 0.4
            pause 0.067
            alpha 0.6
            pause 0.067
            alpha 0.8
            pause 0.067
            alpha 1.0
        on hide:
            alpha 1.0
            pause 0.067
            alpha 0.8
            pause 0.067
            alpha 0.6
            pause 0.067
            alpha 0.4
            pause 0.067
            alpha 0.2
            pause 0.067
            alpha 0.0

    transform dissolve_f_ch_3:
        on show:
            xalign 0.5
            yalign 1.0
            xpos 0.5
            ypos 1.0
            zoom 0.6
            alpha 0.0
            pause 0.067
            alpha 0.25
            pause 0.067
            alpha 0.5
            pause 0.067
            alpha 0.75
            pause 0.067
            alpha 1.0
        on hide:
            xalign 0.5
            yalign 1.0
            xpos 0.5
            ypos 1.0
            zoom 0.6
            alpha 1.0
            pause 0.067
            alpha 0.75
            pause 0.067
            alpha 0.5
            pause 0.067
            alpha 0.25
            pause 0.067
            alpha 0.0
    transform ecgmove1:
        on show:
            xalign 0.5
            yalign 0.5
            zoom 2.534
            xpos 1600
            ypos 590
            linear 20 ypos 100

    transform yageffect:
        on show:
            xalign 0.0
            yalign 1.0
            xpos 0
            ypos 1639
            linear 30 ypos 720
    transform nightmove2:
        on show:
            xalign 1.0
            yalign 0.0
            xpos 2505
            ypos 0
            linear 30 xpos 1280
    transform nightmove3:
        on show:
            xalign 0.0
            yalign 1.0
            xpos 0
            ypos 720
            linear 30 ypos 2104
    transform nightmove3_:
        on show:
            xalign 0.0
            yalign 1.0
            xpos 0
            ypos 720
            ease_cubic 1 ypos 2104

    transform nightlongmove:
        on show:
            xalign 0.0
            yalign 1.0
            xpos 0
            ypos 720
            linear 20 ypos 1599

    transform nightlongmove2:
        on show:
            xalign 0.0
            yalign 1.0
            xpos 0
            ypos 720
            linear 40 ypos 1599

    transform yutopbackmove:
        on show:
            xalign 1.0
            yalign 0.0
            xpos 1882
            ypos 0
            linear 23 xpos 1280

    transform starlongef:
        on show:
            xalign 1.0
            yalign 0.0
            xpos 2300
            ypos 0
            linear 40 xpos 800

    transform pmef:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 0.5
            ypos 0.5
            linear 18 xpos 0.7
    
    transform dollef:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 149
            ypos 414
            zoom 0.2
            linear 15 zoom 1.0

    transform ch1f:
        reset
        xalign 0.5 yalign 1.0 xpos 0.2 ypos 144 zoom 0.6
    transform ch2f:
        reset
        xalign 0.5 yalign 1.0 xpos 0.3 ypos 144 zoom 0.6
    transform ch3f:
        reset
        xalign 0.5 yalign 1.0 xpos 0.5 ypos 240 zoom 0.6
    transform ch4f:
        reset
        xalign 0.5 yalign 1.0 xpos 0.7 ypos 144 zoom 0.6
    transform ch5f:
        reset
        xalign 0.5 yalign 1.0 xpos 0.8 ypos 144 zoom 0.6
    transform ch6f:
        reset
        xalign 0.5 yalign 1.0 xpos 0.5 ypos 1.677 zoom 1.0

    transform bl1:
        xalign 0.5 yalign 0.5 xpos 330 ypos 360
    transform bl2:
        xalign 0.5 yalign 0.5 xpos 950 ypos 360
    
    transform blef1:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 330
            ypos 360
            easein_expo 1.0 xpos 640
    transform blef2:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 950
            ypos 360
            easein_expo 1.0 xpos 640
    transform startimgtrans1:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            alpha 0.0
            linear 0.38 alpha 1.0
        on hide:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            alpha 1.0
            pause 0.6
            linear 0.38 alpha 0.0
    transform startimgtrans2:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 640
            ypos 360
            alpha 0.0
            size (640,360)
            pause 0.7
            easein_expo 0.8 alpha 1.0 zoom 2.0

    transform startimgtrans2_1:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 300
            alpha 0.0
            pause 0.5
            easein_expo 0.8 alpha 1.0 ypos 0
        on hide:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            alpha 1.0
            pause 0.1
            easeout_expo 0.8 alpha 0.0 ypos 300

    transform startimgtrans2_2:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 300
            alpha 0.0
            pause 0.6
            easein_expo 0.8 alpha 1.0 ypos 0
        on hide:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            alpha 1.0
            pause 0.0
            easeout_expo 0.8 alpha 0.0 ypos 300
    #transform startimgtrans3:
    #    on show:
    #        xalign 0.5
    #        yalign 0.5
    #        xpos -640
    #        ypos 360
    #        alpha 0.0
    #        pause 2.9
    #        easein_expo 0.8 xpos 640 ypos 360 alpha 1.0
    transform startimgtrans3:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 640
            ypos 360
            alpha 0.0
            pause 2.9
            linear 0.8 alpha 1.0
    transform strawimgtrans:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 720

            easein_expo 2.0 ypos 0
    transform bgeffect1:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 360
            ypos 360
            size (1920,1080)
            linear 30.0 xpos 920
    transform bigpastef:
        on show:
            xalign 0.5
            yalign 0.5
            linear 40 zoom 1.5
    transform policelineef:
        on show:
            xalign 1.0
            yalign 0.5
            xpos 12800
            ypos 360
            linear 90.0 xpos 1280
    transform bwefef:
        on show:
            xalign 1.0
            yalign 0.5
            xpos 2560
            ypos 360
            linear 20.0 xpos 1280

    transform underblack:
        on show:
            xalign 0.0
            yalign 1.0
            xpos 0
            ypos 0
            alpha 0.0
            easein_expo 1.5 alpha 1.0 ypos 720
    transform underblack_:
        on show:
            xalign 0.0
            yalign 1.0
            xpos 0
            ypos 720
            alpha 0.0
            easein_expo 1.5 alpha 1.0 ypos 0
    transform eyecl1:
        on show:
            xalign 0.0
            yalign 1.0
            xpos 0
            ypos 0
            alpha 0.0
            easein_expo 1.5 alpha 1.0 ypos 361
    transform eyecl2:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 720
            alpha 0.0
            easein_expo 1.5 alpha 1.0 ypos 360
    transform chaireffect:
        on show:
            xalign 0.0
            yalign 1.0
            xpos 0
            ypos 720
            linear 10.0 ypos 1440
    transform po1:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 400
            ypos -160
            easein_back 1.0 ypos 360
    transform tic:
        on show:
            xalign 0.0
            yalign 1.0
            xpos 0
            ypos 0
            linear 0.3 ypos 720

    transform zoomblack1:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 640
            ypos 0
            linear 7.0 ypos -360

    transform zoomblack2:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 640
            ypos 720
            linear 7.0 ypos 1080

    transform zoomblack3:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 0
            ypos 360
            linear 7.0 xpos -640

    transform zoomblack4:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 1280
            ypos 360
            linear 7.0 xpos 1920

    transform po2:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 640
            ypos -160
            pause 0.2
            easein_back 1.0 ypos 360
    
    transform po3:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 880
            ypos -160
            pause 0.4
            easein_back 1.0 ypos 360
    
    transform bookyspin:
        xalign 0.5
        yalign 0.5
        xpos 600
        ypos -124
        rotate 139
        linear 7 xpos 674 ypos 906 rotate 313
        #repeat

    transform wheelspin:
        xalign 0.5
        yalign 0.5
        xpos 1228
        ypos 48
        zoom 1.2
        rotate 0
        linear 1.0 rotate 360
        repeat

    transform dfef1:
         xalign 0
         yalign 0
         xpos 0
         ypos 0
         linear 35.0 ypos 500

    transform dfef2:
        xalign 0
        yalign 0
        xpos 0
        ypos 0
        linear 30.0 ypos 500

    transform dfef3:
        xalign 0
        yalign 0
        xpos 0
        ypos 0
        linear 25.0 ypos 500

    transform clspin:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 640
            ypos 360
            linear 120.0 rotate 1080
    transform bgeffect2:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 920
            ypos 360
            size (1920,1080)
            linear 30.0 xpos 360

    transform ief26ef:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 920
            ypos 360
            zoom 1.5
            linear 30.0 xpos 360

    transform bgeffect3:
        on show:
            xalign 0.5
            yalign 0.0
            xpos 640
            ypos 0
            size (1920,1080)
            linear 20.0 ypos -360
    transform bgeffect4:
        on show:
            xalign 0.5
            yalign 1.0
            xpos 640
            ypos 720
            size (1920,1080)
            linear 20.0 ypos 1080

    transform bgeffecto:
        on show:
            xalign 0.5
            yalign 1.0
            xpos 1380
            ypos 720
            size (1920,1080)
            linear 20.0 ypos 1080
    transform walkingeffect:
        on show:
            xalign 1.0
            yalign 1.0
            xpos 1280
            ypos 720
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 30.0 xpos 1280 ypos 7000

    transform walkingeffect2:
        on show:
            xalign 1.0
            yalign 1.0
            xpos 1280
            ypos 720
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 15.0 xpos 1280 ypos 7000

    transform pastelongef:
        on show:
            xalign 1.0
            yalign 0.0
            xpos 1780
            ypos 0
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 10.0 xpos 1280

    transform bellef:
        xalign 0.5
        yalign 0.5
        xpos 228
        ypos 0
        ease_cubic 2.0 rotate 40
        ease_cubic 2.0 rotate -40
        repeat

    transform bellef2:
        xalign 0.5
        yalign 0.5
        xpos 640
        ypos 0
        ease_cubic 2.0 rotate 40
        ease_cubic 2.0 rotate -40
        repeat

    transform bellpos:
        xalign 0.5
        yalign 0.5
        xpos 228
        ypos 0

    transform flowerspincircle:
        xalign 0.5
        yalign 0.5
        xpos 640
        ypos 360
        rotate 0
        linear 8.0 rotate 360
        repeat

    transform flowerspincircle1:
        xalign 0.5
        yalign 0.5
        xpos 430
        ypos 360
        zoom 0.57
        rotate 0
        linear 7.0 rotate 360
        repeat
    
    transform flowerspincircle2:
        xalign 0.5
        yalign 0.5
        xpos 850
        ypos 360
        zoom 0.57
        rotate 0
        linear 7.0 rotate -360
        repeat

    transform mungecircle:
        xalign 0.5
        yalign 0.5
        xpos 640
        ypos 360
        rotate 0
        linear 3.0 rotate 360
        repeat

    transform clovercircle:
        xalign 0.5
        yalign 0.5
        xpos 640
        ypos 360
        rotate 0
        linear 4.0 rotate 360
        repeat

    transform baseballcircle:
        xalign 0.5
        yalign 0.5
        xpos 640
        ypos 360
        rotate 0
        linear 12.0 rotate 360
        repeat
    transform baseballcircle_:
        xalign 0.5
        yalign 0.5
        xpos 640
        ypos 500
        rotate 0
        easein_cubic 1.5 ypos 200 rotate 400

    transform nskybigef:
        xalign 0.5
        yalign 0.5
        xpos 640
        ypos 360
        rotate 0
        linear 40.0 rotate 360
        repeat
    transform pos_center:
        xalign 0.5
        yalign 0.5
        xpos 640
        ypos 360

    transform ballef1:
        on show:
            xalign 1.0
            yalign 1.0
            xpos 1280
            ypos 720
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 18.0 xpos 1280 ypos 2000

    transform ballef2:
        on show:
            xalign 1.0
            yalign 1.0
            xpos 1280
            ypos 720
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 18.0 xpos 1280 ypos 1400

    transform ballef1_:
        on show:
            xalign 1.0
            yalign 1.0
            xpos 1280
            ypos 2000
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 18.0 xpos 1280 ypos 720

    transform ballef2_:
        on show:
            xalign 1.0
            yalign 1.0
            xpos 1280
            ypos 1400
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 18.0 xpos 1280 ypos 720

    transform yumifloweref:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 500
            ypos 360
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 25.0 xpos 700 ypos 360

    transform skylongef:
        on show:
            xalign 1.0
            yalign 1.0
            xpos 1280
            ypos 1918
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 18.0 xpos 1280 ypos 720

    transform cafeef1:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 640
            ypos 250
            #alpha 0.0
            #size (640,360)
            zoom 1.3
            #pause 2.9
            linear 30.0 xpos 640 ypos 460
    
    transform cafeef1_:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 640
            ypos 460
            #alpha 0.0
            #size (640,360)
            zoom 1.3
            #pause 2.9
            linear 30.0 xpos 640 ypos 250

    transform sg1:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 20.0 xpos -40 ypos 0
    transform sg2:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 20.0 xpos -265 ypos 0
    transform sg3:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 20.0 xpos -490 ypos 0
    transform sg4:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 20.0 xpos -715 ypos 0
    transform sg5:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 20.0 xpos -940 ypos 0
    transform cross_moveef:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 20.0 xpos -720
    transform fencingtr:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 20.0 ypos -560

    transform lampef1:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            #alpha 0.0
            #size (640,360)
            #pause 2.9
            linear 60.0 xpos -4720 ypos 0
    transform cafeef2:
        on show:
            xalign 0.5
            yalign 1.0
            xpos 640
            ypos 360
            #alpha 0.0
            #size (640,360)W
            #pause 2.9
            linear 7.0 xpos 640 ypos 80
    transform cafeef3:
        on show:
            xalign 0.5
            yalign 0.0
            xpos 640
            ypos 360
            #alpha 0.0
            #size (640,360)W
            #pause 2.9
            linear 7.0 xpos 640 ypos 640
    transform cafeef2_:
        on show:
            xalign 0.5
            yalign 1.0
            xpos 640
            ypos 80
            #alpha 0.0
            #size (640,360)W
            #pause 2.9
            linear 7.0 xpos 640 ypos 360
    transform cafeef3_:
        on show:
            xalign 0.5
            yalign 0.0
            xpos 640
            ypos 640
            #alpha 0.0
            #size (640,360)W
            #pause 2.9
            linear 7.0 xpos 640 ypos 360
    transform cafeef2__:
        on show:
            xalign 0.5
            yalign 1.0
            xpos 640
            ypos 80
    transform cafeef3__:
        on show:
            xalign 0.5
            yalign 0.0
            xpos 640
            ypos 640

    transform gameef1:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 640
            ypos 300
            #alpha 0.0
            #size (640,360)W
            #pause 2.9
            linear 10.0 xpos 640 ypos 420
    transform gameef2:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 640
            ypos 310
            #alpha 0.0
            #size (640,360)W
            #pause 2.9
            linear 10.0 xpos 640 ypos 340
    transform gameef3:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 640
            ypos 360
            #alpha 0.0
            #size (640,360)W
            #pause 2.9
            linear 10.0 xpos 640 ypos 380
    transform slideef:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            zoom 2.1
            #alpha 0.0
            #size (640,360)W
            #pause 2.9
            linear 60.0 xpos -2000 ypos 0
    transform wateref1:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 910
            ypos 285
            zoom 0.0
            #alpha 0.0
            #size (640,360)W
            #pause 2.9
            linear 1.1 zoom 5.0
    transform wateref2:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 340
            ypos 440
            zoom 0.0
            #alpha 0.0
            #size (640,360)W
            #pause 2.9
            linear 1.1 zoom 5.0

    transform waterrepeat:
        on show:
            xalign 0.5
            yalign 0.5
            xpos 9
            ypos 285
            zoom 0.0
            #alpha 0.0
            #size (640,360)W
            #pause 2.9
            linear 1.1 zoom 5.0
            pause 0.1
            repeat
    
    transform conmove1ef:
        xalign 0.0
        yalign 0.0
        xpos 0
        ypos 0
        linear 3.5 xpos -1280
        repeat

    transform conmove2ef:
        xalign 0.0
        yalign 0.0
        xpos -1280
        ypos 139
        linear 3.5 xpos 0
        repeat

    transform conmove3ef:
        xalign 0.0
        yalign 0.0
        xpos 0
        ypos 278
        linear 3.5 xpos -1280
        repeat

    transform conmove4ef:
        xalign 0.0
        yalign 0.0
        xpos -1280
        ypos 417
        linear 3.5 xpos 0
        repeat

    transform conmove5ef:
        xalign 0.0
        yalign 0.0
        xpos 0
        ypos 556
        linear 3.5 xpos -1280
        repeat


   
    
    #image watertestimg:
    #    'images/effects/water.png' at watertest
    #    pause 0.2
    #    repeat

    transform watering:
        on show:
            xalign 0.0
            yalign 0.0
            xpos 0
            ypos 0
            #alpha 0.0
            #size (640,360)W
            #pause 2.9
            linear 30.0 xpos 0 ypos 420


init:
    python:
    
        import math

        class Shaker(object):
        
            anchors = {
                'top' : 0.0,
                'center' : 0.5,
                'bottom' : 1.0,
                'left' : 0.0,
                'right' : 1.0,
                }
        
            def __init__(self, start, child, dist):
                if start is None:
                    start = child.get_placement()
                #
                self.start = [ self.anchors.get(i, i) for i in start ]  # central position
                self.dist = dist    # maximum distance, in pixels, from the starting point
                self.child = child
                
            def __call__(self, t, sizes):
                # Float to integer... turns floating point numbers to
                # integers.                
                def fti(x, r):
                    if x is None:
                        x = 0
                    if isinstance(x, float):
                        return int(x * r)
                    else:
                        return x

                xpos, ypos, xanchor, yanchor = [ fti(a, b) for a, b in zip(self.start, sizes) ]

                xpos = xpos - xanchor
                ypos = ypos - yanchor
                
                nx = xpos + (1.0-t) * self.dist * (renpy.random.random()*2-1)
                ny = ypos + (1.0-t) * self.dist * (renpy.random.random()*2-1)

                return (int(nx), int(ny), 0, 0)
        
        def _Shake(start, time, child=None, dist=100.0, **properties):

            move = Shaker(start, child, dist=dist)
        
            return renpy.display.layout.Motion(move,
                          time,
                          child,
                          add_sizes=True,
                          **properties)

        Shake = renpy.curry(_Shake)
    
    $ sshake = Shake((0, 0, 0, 0), 1.0, dist=15)