

init -2:
    style say_thought:
        line_spacing 8
    style say_dialogue:
        line_spacing 8
    
init -2 python:
    renpy.music.register_channel("noise","sfx",True,tight=True)


# 여기에서부터 게임이 시작합니다.
label start:
    #scene blackbg
    stop music fadeout 4.0
    with fade
    $ testmode = True
    $ mainwindow = False
    $ oldthink = False
    $ quickhide = False
    $ _skipping = True
    $ savestop = False
    jump prologue_pause
    jump selectchapter
    menu:
        "맨 처음부터 시작하기 >":
            jump prologue
        "챕터 임의 선택하기 >":
            jump selectchapter
        " ":
            return
        "{b}<  메인 화면으로 돌아가기{/b}":
            return       

label selectchapter:
    menu:
        #"그외":
        #    jump ccc1
        "프롤로그":
            jump prologue
        "1장부터 시작":
            jump chapter1
        "2장부터 시작":
            jump chapter2
        "3장부터 시작":
            jump chapter3
        "4장부터 시작":
            jump chapter4
        "5장부터 시작 (병원 직전까지 끝)":
            jump chapter5
        "5장부터 시작 (병원부터)":
            jump chapter5_2
        "6장부터 시작":
            jump chapter6
        "7장부터 시작(마지막 소원 컷신 이전)":
            jump chapter7
        "마지막 소원 컷신":
            jump chapter7_lastwish_return
        "7장부터 시작 (마지막 소원 컷신 이후)":
            jump chapter7_1
        "7장부터 시작 (과거)":
            jump chapter7_2
        "7장부터 시작 (다시 현재)":
            jump chapter7_3
        #" ":
        #    return
        "{b}<  메인 화면으로 돌아가기{/b}":
            return
        #"{b}테스트용{/b}":
        #    jump ccc1

label ecg_scenemove_label:
    with fade
    scene blackbg
    stop music fadeout 2.0
    $ testmode = True
    $ mainwindow = False
    $ oldthink = False
    $ quickhide = False
    $ _skipping = True
    $ savestop = False
    $ renpy.pause(2, hard=True)
    jump expression ecg_scenemove_scene

label ccc1:
    


    #scene new-york-748595_1920
    #show bg1
    #show black behind lamp_1
    #show lamp_1 at lampef1
    #show pastelgr behind pastelblurfreffect
    #show pastelblurfreffect
    #show yumibodytest at ch3 behind yumifacetest
    #show yumifacetest at ch3f
    $ testmode = False
    #play music "sounds/demobgm.ogg" fadein 1.0
    #show cef160
    jump hi
    menu:
        "3차원":
            jump hi
        "4차원":
            jump hi
        "5차원":
            jump hi

label hi:
    #show cefecg behind cef93
    #show cef93
    #$ renpy.pause(4, hard=True)
    #hide cef93 #유미 "{w=1.0}동해물과 백두산이" {font=fonts/arial.ttf}
    #show conmove6 at conmove6ef
    #show whiteball at Shake((0.5, 1.0, 0.5, 1.0), 999.0, dist=5)   
    
    #play music "sounds/bgm10.ogg" fadein 1.0
    #show bellgrey behind bell_
    #show bell_ at bellef behind lbox4
    #show lbox4
    #show bg48
    #나o "동해물과 백두산이 마르고 닳도록 동해물과 백두산이 마르고 닳도록 동해물과 백두산이 마르고 닳도록 동해물과 백두산이 마르고 닳도록 동해물과 백두산이 마르고 닳도록 동해물과 백두산이 마르고 닳도록"
    #voice "voices/test1.ogg"

    #show bg52
    #show yu7dark at ch6
    #show white
    #show hy_dark 8 at ch3 with chdissolve
    #show bg59
    #show yu_dark_ 7 at ch6
    #show lastwish_ecg
    #소녀 "“좌타자들은 그 공 몸쪽에 붙이니까 꼼짝도 못 하던데, 제구*만 잘 되면 앞으로도 잘 써먹을 수 있겠다.”\n{size=15}제구 - 투수가 원하는 곳에 공을 정확하게 던지는 능력{/size}" 
    #voice "voices/g157.ogg"
    #show fefecg3_1 with dissolve
    #show lbox1
    #show yu_dawn_ 1 at ch6 behind lbox1
    #show bg62 behind yu_dawn_
    #with dissolve
    #show bg1
    

    #show bg1
    #show gi 6 at cho
    
    #show lastwish_movie
    #play music "sounds/lastwish.ogg"
    #show lboxo
    #show orangetest at ch3
    #show white behind orangetest
    
    #$ oldthink = True

    #show lefecg3_2
    
    show smallworldef with slowdissolve1
    "나는 이제에서야, 알 수 있었다.1 ๑⁺{font=fonts/GothicA1-Regular.ttf}ﾟ{/arial}"
    
    "나는 이제에서야, 알 수 있었다.3 "
    "내가 갇힌 곳은 비품창고였다. "
    show lef8 with dissolve
    
    "동급생들의 앙심을 품은 장난에 비품창고에 갇힌 채. "
    "나는 그곳에서, 공포에 휩싸여 죽어갔던 것이다. "
    #voice "voices/gb32.ogg"
    소녀 "“아, 참. 동아리 활동은 잘 돼 가?1”"
    
    #voice "voices/y90.ogg"
    
    나 "“아, 참. 동아리 활동은 잘 돼 가?3”"
    나 "“아, 참. 동아리 활동은 잘 돼 가?4”"
    나 "“아, 참. 동아리 활동은 잘 돼 가?5”"
    나 "“아, 참. 동아리 활동은 잘 돼 가?6”"
    
    나 "“아, 참. 동아리 활동은 잘 돼 가? 아, 참. 동아리 활동은 잘 돼 가? 아, 참. 동아리 활동은 잘 돼 가? 아, 참. 동아리 활동은 잘 돼 가?”"
    가연 "“아, 참. 동아리 활동은 잘 돼 가?”"

    naro "그건, ‘가연’이라는 이름의 여학생을 데려왔다는 이야기였다. "
    naro "그날 있었던 화재는 그녀의 모든 것을 앗아간 모양이었다. "
    naro "가족도, 집도…… 내가 그녀의 모든 것을 알 리는 없지만. "
    naro "고아원으로 보내지려던 그녀를 맡아주겠다고 나선 것이 바로 우리 부모님인 듯했다. "
    naro "여러 이야기를 들었다. "
    naro "공부방으로 쓰던 방 하나를 저 아이의 방으로 써야겠다는 이야기. "
    naro "충격을 많이 받았을 테니 친절하게 대해 달라는 이야기. "
    naro "바로 옆집에 살았던 동갑내기 친구이니 앞으로 친하게 지내라는 이야기. "
    naro "그런 이야기들이었다. "


    naro "나는 이제에서야, 알 수 있었다. "
    naro "내가 갇힌 곳은 비품창고였다. "
    
    naro "동급생들의 앙심을 품은 장난에 비품창고에 갇힌 채. "
    naro "나는 그곳에서, 공포에 휩싸여 죽어갔던 것이다. "
    #voice "voices/gb32.ogg"
    소녀o "“아, 참. 동아리 활동은 잘 돼 가?1”"
    
    #voice "voices/y90.ogg"
    
    나o "“아, 참. 동아리 활동은 잘 돼 가?3”"
    나o "“아, 참. 동아리 활동은 잘 돼 가?4”"
    나o "“아, 참. 동아리 활동은 잘 돼 가?5”"
    나o "“아, 참. 동아리 활동은 잘 돼 가?6”"
    show white
    $ renpy.transition(trans10)
    $ renpy.pause(1.7, hard=True)
    show typ_1 at typotrans
    $ renpy.pause(4.5, hard=True)
    hide typ_1 at typotrans
    show typ_2 at typotrans
    $ renpy.pause(4.5, hard=True)
    hide typ_2 at typotrans
    $ renpy.pause(1.0, hard=True)
    hide white
    $ renpy.transition(trans10)
    $ renpy.pause(1.7, hard=True)
    "나는 이제에서야, 알 수 있었다.2 "
    나o "“아, 참. 동아리 활동은 잘 돼 가? 아, 참. 동아리 활동은 잘 돼 가? 아, 참. 동아리 활동은 잘 돼 가? 아, 참. 동아리 활동은 잘 돼 가?”"
    가연o "“아, 참. 동아리 활동은 잘 돼 가?”"

    
    return

    
label hiq:
    if renpy.is_skipping() == True:
        jump hi2
    else:
        $ preferences.afm_after_click = True
        $ addlog_afm_time = preferences.afm_time
        $ addlog_text_cps = preferences.text_cps
        $ addlog_afm_enable = preferences.afm_enable
        $ preferences.afm_time = 0.1
        $ preferences.text_cps = 0
        $ preferences.afm_enable = True
        $ quickhide = True

    나l "“…… 어떻게 된 일이야?”" 
    유미l "“보다시피. 불꽃놀이잖아.”" 
    나l "“폭죽은 어디서 난 거고?”" 
    유미l "“글쎄~ 어디서 난 폭죽일까?”" 
    나l "“…… 학예제 때 쓰려고 했던 폭죽들 맞지?”" 
    유미l "“으응, 맞아. 몇 개 챙겨 온 거야.”" 
    나l "“몇 개가 아닌 거 같은데…….”" 

    narl "소리 내어 만족스럽게 웃어 보이는 유미. "
    narl "유미는 그 여느 때 보다 뿌듯한 얼굴로 밤하늘의 불꽃들을 응시하고 있었다. "

    나l "“행복했으면 좋겠다.”" 
    유미l "“응. 행복할 거야.”" 

    narl "난데없는 나의 말에도, 유미는 씩씩한 목소리로 대답했다. "

    유미l "“여태껏 놓쳤던 것까지 전부, 앞으로는 붙잡을 수 있도록.”" 

    narl "눈앞에서 쏘아 올려진 불꽃들은 생각보다 더 크고, 환했다. "
    narl "소녀도, 나도, 그리고 유미와 현지도 밤하늘에 수놓이는 형형색색의 불꽃들을 멍하니 바라보았다. "
    narl "나는 필사적으로 이 순간의 모든 것들을 오감을 동원해 붙잡으려 애썼다. "
    narl "하늘을 가득 수놓는 가늠하기 힘든 불꽃의 크기, 선명한 색상의 흩어지는 꽃불들, 귀청을 울리는 거대한 굉음, 꽃가루가 흩날리듯 매캐하게 맴도는 화약 냄새, 그리고 그것을 지켜보는 모두의 표정. "
    narl "그 모든 것이 자아내는 아름다움을, 머릿속에 새기려 안간힘을 썼다. "

    소녀l "“예뻐요.”" 

    narl "어렴풋이 들려오는 소녀의 목소리까지. "
    narl "나는 그 모든 것이 자아내는 아름다움을 마지막 순간에 모두와 함께 바라볼 수 있었다는 것에 감사를 표했다. "

    나l "“결국 마지막에 소원을 이루게 됐네.”" 
    소녀l "“그러게요. 이런 아름다운 광경을, 제가 좋아하는 누군가와 바라볼 수 있게 되었으니 말이에요.”" 

    narl "어느새 곁으로 다가온 소녀가, 나의 왼손을 슬쩍 붙잡았다. "

    소녀l "“실은, 절대 이루어지지 못할 소원일 거라고만 생각했어요. 제 눈에 아름다운 것이 보일 거라고는 생각도 안 했고, 저를 좋아해 주는 사람이 생길 거라고는 더더욱 생각한 적 없었으니까요.”" 
    나l "“그렇지만, 이렇게 둘 다 생겼잖아.”" 
    소녀l "“그렇네요.”" 

    narl "피어나는 불꽃들은 점점 절정을 향해 달려가고 있었다. "
    narl "여름의 끝에 피어난 수십 발의 꽃들. "
    narl "단지 그 짤막한 순간을 위해 순식간에 피어났다 져버리는 수많은 꽃잎."
    narl "그 꽃잎들이 여름의 끝을, 그리고 만남의 끝을 위로하듯 발현과 소멸을 반복한다. "
    narl "마치 짤막한 만남과 이별의 아름다움을 강조하려는 것처럼. "

    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False
label hi2:
    naro "“아, 참. 동아리 활동은 잘 돼 가?1”"
    naro "“아, 참. 동아리 활동은 잘 돼 가?2”"
    나o "“아, 참. 동아리 활동은 잘 돼 가?3”"
    나o "“아, 참. 동아리 활동은 잘 돼 가?4”"
    나o "“아, 참. 동아리 활동은 잘 돼 가?5”"
    나o "“아, 참. 동아리 활동은 잘 돼 가?6”"
    나o "“아, 참. 동아리 활동은 잘 돼 가.?7”"
    $ oldthink = False
    #voice "voices/g108.ogg"
    유미 "“아, 참. 동아리 활동은 잘 돼 가?8”"
    #voice "voices/g213.ogg"
    유미 "“아, 참. 동아리 활동은 잘 돼 가?9”"
    #voice "voices/y88.ogg"
    유미 "“아, 참. 동아리 활동은 잘 돼 가?10”"
    #voice "voices/y92.ogg"
    유미 "“아, 참. 동아리 활동은 잘 돼 가?11”"
    #voice "voices/y97.ogg"
    유미 "“아, 참. 동아리 활동은 잘 돼 가?12”"
    유미 "“아, 참. 동아리 활동은 잘 돼 가?13”"
    유미 "“아, 참. 동아리 활동은 잘 돼 가?14”"
    유미 "“아, 참. 동아리 활동은 잘 돼 가?15”"
    유미 "“아, 참. 동아리 활동은 잘 돼 가?16”"
    return
