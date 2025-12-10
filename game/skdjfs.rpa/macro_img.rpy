init:
    if renpy.ios == True:
        transform setposition:
            on show:
                xalign .5
                yalign .5
                xpos 640
                ypos 360
                zoom 1.001
    else:
        transform setposition:
            on show:
                xalign .5
                yalign .5
                xpos 640
                ypos 360




init:
    

    image tadaef:
        'images/effects/tada0.png' with fastdissolve2
        pause 0.5
        'images/black.png' with fastdissolve2
        pause 0.5
        repeat

    image hatcheffect:
        'images/effects/hatch1.png' with fastdissolve2
        pause 0.18
        'images/effects/hatch2.png' with fastdissolve2
        pause 0.18
        'images/effects/hatch3.png' with fastdissolve2
        pause 0.18
        repeat

    image hatcheffect_:
        'images/effects/hatch1_.png' with fastdissolve2
        pause 0.18
        'images/effects/hatch2_.png' with fastdissolve2
        pause 0.18
        'images/effects/hatch3_.png' with fastdissolve2
        pause 0.18
        repeat

    image mongleeffect:
        'images/effects/mongle/m1.png' with fastdissolve1
        pause 0.13
        'images/effects/mongle/m2.png' with fastdissolve1
        pause 0.13
        'images/effects/mongle/m3.png' with fastdissolve1
        pause 0.13
        repeat
    
    image fastmongleeffect:
        'images/effects/fastm/fastm1.jpg' with fastdissolve1
        pause 0.13
        'images/effects/fastm/fastm2.jpg' with fastdissolve1
        pause 0.13
        'images/effects/fastm/fastm3.jpg' with fastdissolve1
        pause 0.13
        repeat
    

    image thinknoiseeffect:
        'images/effects/thinknoise/tn1.png' with fastdissolve2
        pause 0.14
        'images/effects/thinknoise/tn2.png' with fastdissolve2
        pause 0.14
        'images/effects/thinknoise/tn3.png' with fastdissolve2
        pause 0.14
        repeat

    image thinknoiseeffect_:
        'images/effects/thinknoise/tn1_.png' with fastdissolve2
        pause 0.14
        'images/effects/thinknoise/tn2_.png' with fastdissolve2
        pause 0.14
        'images/effects/thinknoise/tn3_.png' with fastdissolve2
        pause 0.14
        repeat

    image monglenoiseeffect:
        'images/effects/monglenoise/ln1.png' with fastdissolve2
        pause 0.2
        'images/effects/monglenoise/ln2.png' with fastdissolve2
        pause 0.2
        'images/effects/monglenoise/ln3.png' with fastdissolve2
        pause 0.2
        repeat

    image monglenoiseeffect_:
        'images/effects/monglenoise/ln1_.png' with fastdissolve2
        pause 0.2
        'images/effects/monglenoise/ln2_.png' with fastdissolve2
        pause 0.2
        'images/effects/monglenoise/ln3_.png' with fastdissolve2
        pause 0.2
        repeat

    image fpeffect:
        'images/effects/furpastel/fp1.png' with fastdissolve2
        pause 0.3
        'images/effects/furpastel/fp2.png' with fastdissolve2
        pause 0.3
        'images/effects/furpastel/fp3.png' with fastdissolve2
        pause 0.3
        repeat

    image fpeffect_:
        'images/effects/furpastel/fp1_.png' with fastdissolve2
        pause 0.3
        'images/effects/furpastel/fp2_.png' with fastdissolve2
        pause 0.3
        'images/effects/furpastel/fp3_.png' with fastdissolve2
        pause 0.3
        repeat
    
    image fpeffect__:
        'images/effects/furpastel/fp1__.png' with fastdissolve2
        pause 0.3
        'images/effects/furpastel/fp2__.png' with fastdissolve2
        pause 0.3
        'images/effects/furpastel/fp3__.png' with fastdissolve2
        pause 0.3
        repeat

    image fpeffect___:
        'images/effects/furpastel/fp1___.png' with fastdissolve2
        pause 0.3
        'images/effects/furpastel/fp2___.png' with fastdissolve2
        pause 0.3
        'images/effects/furpastel/fp3___.png' with fastdissolve2
        pause 0.3
        repeat
    image cloudeffect:
        'images/effects/cloud/c1.png' with fastdissolve1
        pause 0.13
        'images/effects/cloud/c2.png' with fastdissolve1
        pause 0.13
        'images/effects/cloud/c3.png' with fastdissolve1
        pause 0.13
        repeat
    image papereffect:
        'images/effects/paper/paper1.png' with fastdissolve1
        pause 0.2
        'images/effects/paper/paper2.png' with fastdissolve1
        pause 0.2
        'images/effects/paper/paper3.png' with fastdissolve1
        pause 0.2
        repeat

    image lineeffect:
        'images/effects/line/line1.png' with fastdissolve1
        pause 0.2
        'images/effects/line/line2.png' with fastdissolve1
        pause 0.2
        'images/effects/line/line3.png' with fastdissolve1
        pause 0.2
        repeat
    image staireffect:
        'images/effects/stair/st1.png' with fastdissolve1
        pause 0.2
        'images/effects/stair/st2.png' with fastdissolve1
        pause 0.2
        'images/effects/stair/st3.png' with fastdissolve1
        pause 0.2
        repeat

    image linexeffect:
        'images/effects/line/linex1.png' with fastdissolve1
        pause 0.1
        'images/effects/line/linex2.png' with fastdissolve1
        pause 0.1
        'images/effects/line/linex3.png' with fastdissolve1
        pause 0.1
    
    image chaineffect:
        'images/effects/chainef/cani1.png' with fastdissolve1
        pause 0.1
        'images/effects/chainef/cani2.png' with fastdissolve1
        pause 0.1
        'images/effects/chainef/cani3.png' with fastdissolve1
        pause 0.1
        repeat


    image slideeffect:
        'images/effects/slide/slide1.png' with fastdissolve1
        pause 0.5
        'images/effects/slide/slide2.png' with fastdissolve1
        pause 0.5
        'images/effects/slide/slide3.png' with fastdissolve1
        pause 0.5
        'images/effects/slide/slide4.png' with fastdissolve1
        pause 0.5
        'images/effects/slide/slide5.png' with fastdissolve1
        pause 0.5
        'images/effects/slide/slide6.png' with fastdissolve1
        pause 0.5
        repeat

    image bchain:
        'images/effects/bchain1.png' with slowdissolve1
        pause 0.5
        'images/effects/bchain2.png' with slowdissolve1
        pause 0.5
        'images/effects/bchain3.png' with slowdissolve1
        pause 0.5
        repeat

    image handeffect:
        'images/effects/hand1.png' with fastdissolve1
        pause 0.1
        'images/effects/hand2.png' with fastdissolve1
        pause 0.1
        'images/effects/hand3.png' with fastdissolve1
        pause 0.1
        repeat

    image handeffect_:
        'images/effects/hand1_.png' with fastdissolve1
        pause 0.1
        'images/effects/hand2_.png' with fastdissolve1
        pause 0.1
        'images/effects/hand3_.png' with fastdissolve1
        pause 0.1
        repeat
    image fireeffect:
        'images/effects/fire/f1.png' #with fastdissolve1
        pause 0.05
        'images/effects/fire/f2.png' #with fastdissolve1
        pause 0.05
        'images/effects/fire/f3.png' #with fastdissolve1
        pause 0.05
        'images/effects/fire/f4.png' #with fastdissolve1
        pause 0.05
        'images/effects/fire/f5.png' #with fastdissolve1
        pause 0.05
        'images/effects/fire/f6.png' #with fastdissolve1
        pause 0.05
        repeat
    image showereffect:
        'images/effects/shower/sh1.png' #with fastdissolve1
        pause 0.05
        'images/effects/shower/sh2.png' #with fastdissolve1
        pause 0.05
        'images/effects/shower/sh3.png' #with fastdissolve1
        pause 0.05
        'images/effects/shower/sh4.png' #with fastdissolve1
        pause 0.05
        'images/effects/shower/sh5.png' #with fastdissolve1
        pause 0.05
        'images/effects/shower/sh6.png' #with fastdissolve1
        pause 0.05
        'images/effects/shower/sh7.png' #with fastdissolve1
        pause 0.05
        repeat
    image showereffect_:
        'images/effects/shower/sh1_.png' #with fastdissolve1
        pause 0.05
        'images/effects/shower/sh2_.png' #with fastdissolve1
        pause 0.05
        'images/effects/shower/sh3_.png' #with fastdissolve1
        pause 0.05
        'images/effects/shower/sh4_.png' #with fastdissolve1
        pause 0.05
        'images/effects/shower/sh5_.png' #with fastdissolve1
        pause 0.05
        'images/effects/shower/sh6_.png' #with fastdissolve1
        pause 0.05
        'images/effects/shower/sh7_.png' #with fastdissolve1
        pause 0.05
        repeat

    image pastelblureffect:
        'images/effects/pastelblur/pb1.png' with pastd
        pause 0.23
        'images/effects/pastelblur/pb2.png' with pastd
        pause 0.23
        'images/effects/pastelblur/pb3.png' with pastd
        pause 0.23
        repeat
    

    image pastelblurfeffect:
        'images/effects/pastelblur/pbf1.png' with pastd
        pause 0.23
        'images/effects/pastelblur/pbf2.png' with pastd
        pause 0.23
        'images/effects/pastelblur/pbf3.png' with pastd
        pause 0.23
        repeat

    image pastelblurfreffect:
        'images/effects/pastelblur/pbfr1.png' with pastd
        pause 0.23
        'images/effects/pastelblur/pbfr2.png' with pastd
        pause 0.23
        'images/effects/pastelblur/pbfr3.png' with pastd
        pause 0.23
        repeat

    image rockwalkeffect:
        'images/effects/rockwalk/1.png' with fastdissolve1
        pause 0.13
        'images/effects/rockwalk/2.png' with fastdissolve1
        pause 0.13
        'images/effects/rockwalk/3.png' with fastdissolve1
        pause 0.13
        'images/effects/rockwalk/4.png' with fastdissolve1
        pause 0.13
        'images/effects/rockwalk/5.png' with fastdissolve1
        pause 0.13
        repeat

    image bookyeffect:
        'images/effects/booky1.png' with slowdissolve1
        pause 0.66
        'images/effects/booky2.png' with slowdissolve1
        pause 0.66
        'images/effects/booky3.png' with slowdissolve1
        pause 0.66
        'images/effects/booky4.png' with slowdissolve1
        pause 0.66
        'images/effects/booky5.png' with slowdissolve1
        pause 0.66
        'images/effects/booky6.png' with slowdissolve1
        pause 0.66
        'images/effects/booky7.png' with slowdissolve1
        pause 0.66
        'images/effects/booky8.png' with slowdissolve1
        pause 0.66

    image otkeffect1:
        'images/effects/otk/otk2.png'
        pause 0.66
        'images/effects/otk/otk3.png' with slowdissolve1
        pause 0.66
        'images/effects/otk/otk4.png' with slowdissolve1
        pause 0.66
        'images/effects/otk/otk5.png' with slowdissolve1
        pause 0.66
        'images/effects/otk/otk6.png' with slowdissolve1
        pause 0.66
        'images/effects/otk/otk7.png' with slowdissolve1
        pause 0.66
        'images/effects/otk/otk8.png' with slowdissolve1
        pause 0.66
        'images/effects/otk/otk9.png' with slowdissolve1
        pause 0.66
        'images/effects/otk/otk10.png' with slowdissolve1
        pause 0.66
        'images/effects/otk/otk11.png' with slowdissolve1
        pause 0.66
        'images/effects/otk/otk12.png' with slowdissolve1
        pause 0.66
        'images/effects/otk/otk13.png' with slowdissolve1
        pause 0.66
        linear 0.6 alpha 0.0

    image otkeffect2:
        'images/effects/otk/otk14.png' with slowdissolve1
        pause 8.58
        'images/effects/otk/otk15.png' with slowdissolve1
        pause 0.66
        'images/effects/otk/otk16.png' with slowdissolve1
        pause 0.66
        'images/black.png' with slowdissolve1

    image smallworldef:
        'images/effects/smallworld/1.png'
        pause 1.1
        'images/effects/smallworld/2.png' with slowdissolve1
        pause 1.1
        'images/effects/smallworld/3.png' with slowdissolve1
        pause 1.1
        'images/effects/smallworld/4.png' with slowdissolve1
        pause 1.1
        'images/effects/smallworld/5.png' with slowdissolve1
        pause 1.1
        'images/effects/smallworld/6.png' with slowdissolve1
        pause 1.1
        'images/effects/smallworld/7.png' with slowdissolve1
        pause 1.1
        'images/effects/smallworld/8.png' with slowdissolve1
        pause 1.1

    image nwhite:
        pause 1.8
        'images/white.png' with fastdissolve1
    
    image conmove1:
        'images/effects/conmove.png'

    image conmove2:
        'images/effects/conmove.png'

    image conmove3:
        'images/effects/conmove.png'

    image conmove4:
        'images/effects/conmove.png'

    image conmove5:
        'images/effects/conmove.png'

    image flowerspin1:
        'images/effects/flowerspin.png'

    image flowerspin2:
        'images/effects/flowerspin.png'

    image oldforyou:
        'images/effects/oldforyou1.png' with fastdissolve2
        pause 0.4
        'images/effects/oldforyou2.png' with fastdissolve2
        pause 0.4
        'images/effects/oldforyou3.png' with fastdissolve2
        pause 0.4
        repeat

    image ball1:
        'images/effects/ball.png'

    image ball2:
        'images/effects/ball.png'

    image yumipinkeffect:
        'images/effects/yumipink/yumipink1.png' with fastdissolve1
        pause 0.4
        'images/effects/yumipink/yumipink2.png' with fastdissolve1
        pause 0.4
        repeat



    image bgrepeat:
        Movie(play="video/bg/bg2.webm", pos=(0, 0), anchor=(0, 0), size=(1280,720)) with fastdissolve1
        pause 0.7
        Movie(play="video/bg/bg4.webm", pos=(0, 0), anchor=(0, 0), size=(1280,720)) with fastdissolve1
        pause 0.7
        Movie(play="video/bg/bg1.webm", pos=(0, 0), anchor=(0, 0), size=(1280,720)) with fastdissolve1
        pause 0.7
        repeat

    image oldrepeat:
        Movie(play="video/effects/cef18.webm", pos=(0, 0), anchor=(0, 0), size=(1280,720))
        pause 0.2
        Movie(play="video/effects/cef20.webm", pos=(0, 0), anchor=(0, 0), size=(1280,720))
        pause 0.2
        Movie(play="video/effects/cef26.webm", pos=(0, 0), anchor=(0, 0), size=(1280,720))
        pause 0.2
        Movie(play="video/effects/cef32.webm", pos=(0, 0), anchor=(0, 0), size=(1280,720))
        pause 0.2
        repeat
    
    image fastrepeat:
        Movie(play="video/bg/bg36.webm", pos=(0, 0), anchor=(0, 0), size=(1280,720))
        pause 0.12
        Movie(play="video/bg/bg35.webm", pos=(0, 0), anchor=(0, 0), size=(1280,720))
        pause 0.12
        Movie(play="video/bg/bg33.webm", pos=(0, 0), anchor=(0, 0), size=(1280,720))
        pause 0.12
        'images/bg/bg23_1.jpg'
        pause 0.12
        'images/bg/bg22_2.jpg'
        pause 0.12
        repeat

    image yumibodytest = Movie(play="ch/yumibody.webm", mask="ch/yumibody_mask.webm")
    image yumifacetest = Movie(play="ch/yumiface.webm", mask="ch/yumiface_mask.webm")

    image signalrepeat:
        'images/effects/signal1.png' with fastdissolve1
        pause 0.6
        'images/effects/signal2.png' with fastdissolve1
        pause 0.6
        repeat

    image humrepeat:
        'images/effects/hum1.png' with fastdissolve1
        pause 0.6
        'images/effects/hum2.png' with fastdissolve1
        pause 0.6
        repeat

    image humrepeat_:
        'images/effects/hum1_.png' with fastdissolve1
        pause 0.6
        'images/effects/hum2_.png' with fastdissolve1
        pause 0.6
        repeat

    image lightonoff:
        'images/effects/lighton.png' with fastdissolve1
        pause 0.6
        'images/effects/lightoff.png' with fastdissolve1
        pause 0.6
        repeat
    
    image potonoff:
        'images/effects/pot.png' with fastdissolve1
        pause 0.6
        'images/black.png' with fastdissolve1
        pause 0.6
        repeat

    image pipeonoff:
        'images/effects/pipe/pipeon.png' with fastdissolve1
        pause 0.6
        'images/effects/pipe/pipeoff.png' with fastdissolve1
        pause 0.6
        repeat

    image blurrepeat:
        'images/effects/blur4.jpg' with fastdissolve1
        pause 0.7
        'images/effects/blur5.jpg' with fastdissolve1
        pause 0.7
        'images/effects/blur6.jpg' with fastdissolve1
        pause 0.7
        repeat

    image hlightonoff:
        'images/effects/hyunjicall/callfirst.png' with fastdissolve1
        pause 0.6
        'images/black.png' with fastdissolve1
        pause 0.6
        repeat

    image water_1:
        'images/effects/water.png'
    image water_2:
        'images/effects/water.png'
    image pong1:
        'images/effects/pong.png'
    image pong2:
        'images/effects/pong.png'

    image pong3:
        'images/effects/pong.png'
    image blackbg:
        'images/black.png'
    image blackcover1:
        'images/black.png'
    image blackcover2:
        'images/black.png'
    image whitecover1:
        'images/white.png'
    image whitecover2:
        'images/white.png'
    image eyec1:
        'images/black.png'
    image eyec2:
        'images/black.png'
    image sign1:
        'images/effects/sign.png'
    image sign2:
        'images/effects/sign.png'
    image sign3:
        'images/effects/sign.png'
    image sign4:
        'images/effects/sign.png'
    image sign5:
        'images/effects/sign.png'
    
    image eye1_:
        'images/effects/hyeye/eye1.png' with fastdissolve1
        pause 0.2
        'images/effects/hyeye/eye2.png' with fastdissolve1
        pause 0.2
        'images/effects/hyeye/eye3.png' with fastdissolve1
        pause 0.2
        repeat

    image eye_:
        'images/effects/hyeye/eye1_.png' with fastdissolve1
        pause 0.2
        'images/effects/hyeye/eye2_.png' with fastdissolve1
        pause 0.2
        'images/effects/hyeye/eye3_.png' with fastdissolve1
        pause 0.2
        repeat

    

    image eye__:
        'images/effects/hyeye/eye1__.png' with fastdissolve1
        pause 0.2
        'images/effects/hyeye/eye2__.png' with fastdissolve1
        pause 0.2
        'images/effects/hyeye/eye3__.png' with fastdissolve1
        pause 0.2
        repeat
   
    image eye2_:
        'images/effects/hyeye/eye4.png' with fastdissolve1
        pause 0.1
        'images/effects/hyeye/eye5.png' with fastdissolve1
        pause 0.1
        'images/effects/hyeye/eye6.png' with fastdissolve1
        pause 0.1

    image eye3_:
        'images/effects/hyeye/eye7.png' with fastdissolve1
        pause 0.2
        'images/effects/hyeye/eye8.png' with fastdissolve1
        pause 0.2
        'images/effects/hyeye/eye9.png' with fastdissolve1
        pause 0.2
        repeat

    image info1:
        'images/effects/noising/ns1.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns2.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns3.png' with fastdissolve1
        pause 0.2
        repeat

    image info2:
        'images/effects/noising/ns4.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns5.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns6.png' with fastdissolve1
        pause 0.2
        repeat

    image info3_:
        'images/effects/noising/ns7.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns8.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns9.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns10.png' with fastdissolve1
    
    image info3:
        'images/effects/noising/ns10.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns11.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns12.png' with fastdissolve1
        pause 0.2
        repeat

    image info4_:
        'images/effects/noising/ns13.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns14.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns15.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns16.png' with fastdissolve1

    image info4:
        'images/effects/noising/ns16.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns17.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns18.png' with fastdissolve1
        pause 0.2
        repeat

    image info5_:
        'images/effects/noising/ns19.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns20.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns21.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns22.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns23.png' with fastdissolve1
    

    image info5:
        'images/effects/noising/ns23.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns24.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns25.png' with fastdissolve1
        pause 0.2
        repeat
    
    image info6_:
        'images/effects/noising/ns19.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns20.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns21.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns22.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns23.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns26.png' with fastdissolve1

    image info6:
        'images/effects/noising/ns26.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns27.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns28.png' with fastdissolve1
        pause 0.2
        repeat

    image info7:
        'images/effects/noising/ns29.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns30.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns31.png' with fastdissolve1
        pause 0.2
        repeat

    image info8:
        'images/effects/noising/ns32.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns33.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns34.png' with fastdissolve1
        pause 0.2
        repeat

    image info9:
        'images/effects/noising/ns35.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns36.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns37.png' with fastdissolve1
        pause 0.2
        repeat

    image info10:
        'images/effects/noising/ns38.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns39.png' with fastdissolve1
        pause 0.2
        'images/effects/noising/ns40.png' with fastdissolve1
        pause 0.2
        repeat

    image silenteffect:
        'images/effects/silent/sil1.png' with fastdissolve1
        pause 0.2
        'images/effects/silent/sil2.png' with fastdissolve1
        pause 0.2
        'images/effects/silent/sil3.png' with fastdissolve1
        pause 0.2
        repeat
    
    image dangeffect:
        'images/effects/dang1.png' with fastdissolve1
        pause 0.2
        'images/effects/dang2.png' with fastdissolve1
        pause 0.2
        'images/effects/dang3.png' with fastdissolve1
        pause 0.2
        repeat
    
    image lettereffect:
        'images/effects/letter/let1.png' with fastdissolve1
        pause 0.2
        'images/effects/letter/let2.png' with fastdissolve1
        pause 0.2
        'images/effects/letter/let3.png' with fastdissolve1
        pause 0.2
        repeat
    

    image eyeq:
        'images/effects/eyeq1.png' with fastdissolve1
        pause 0.13
        'images/effects/eyeq2.png' with fastdissolve1
        pause 0.13
        'images/effects/eyeq3.png' with fastdissolve1
        pause 0.13
        repeat

    image eyeq_:
        'images/effects/eyeq1_.png' with fastdissolve1
        pause 0.13
        'images/effects/eyeq2_.png' with fastdissolve1
        pause 0.13
        'images/effects/eyeq3_.png' with fastdissolve1
        pause 0.13
        repeat

    image eyeq__:
        'images/effects/eyeq1__.png' with fastdissolve1
        pause 0.13
        'images/effects/eyeq2__.png' with fastdissolve1
        pause 0.13
        'images/effects/eyeq3__.png' with fastdissolve1
        pause 0.13
        repeat
    image ribboneffect:
        'images/effects/ribbon/ribbon1.png' with fastdissolve1
        pause 0.2
        'images/effects/ribbon/ribbon2.png' with fastdissolve1
        pause 0.2
        'images/effects/ribbon/ribbon3.png' with fastdissolve1
        pause 0.2
        repeat

    image ribboneffect_:
        'images/effects/ribbon/ribbon1_.png' with fastdissolve1
        pause 0.2
        'images/effects/ribbon/ribbon2_.png' with fastdissolve1
        pause 0.2
        'images/effects/ribbon/ribbon3_.png' with fastdissolve1
        pause 0.2
        repeat

    image timingeffect:
        'images/effects/timing1.png' with fastdissolve1
        pause 0.4
        'images/effects/timing2.png' with fastdissolve1
        pause 0.4
        repeat


    image peske1:
        'images/effects/peske/peske1.png' with fastdissolve1
        pause 0.2
        'images/effects/peske/peske2.png' with fastdissolve1
        pause 0.2
        'images/effects/peske/peske3.png' with fastdissolve1
        pause 0.2
        repeat
    image peske2:
        'images/effects/peske/peske4.png' with fastdissolve1
        pause 0.2
        'images/effects/peske/peske5.png' with fastdissolve1
        pause 0.2
        'images/effects/peske/peske6.png' with fastdissolve1
        pause 0.2
        repeat