

label chapter5:
    scene blackbg
    play music "sounds/bgm1.ogg" fadein 1.0
    "좁은 골목길을 얼마 정도 걸어 들어가자, 발걸음을 멈춰 세운 소녀의 뒷모습이 보였다. "
    show cef183 with dissolve
    나 "“고양이는 어떻게 됐어?”"
    voice "voices/ge1.ogg"
    소녀 "“아마 여길 넘어간 것 같아요.”" 
    hide cef183
    show lbox4 at setposition
    show ef10 behind lbox4
    with dissolve
    voice ""
    "소녀가 서 있는 곳 너머로는 긴 철조망이 보였다. "
    "철조망이 가지는 본래의 의미대로라면 이곳으로 들어가서는 안 되는 것이겠지만, 철조망에는 사람 한 명이 간신히 들어갈 수 있을 정도 되는 크기의 구멍이 뚫려 있었다. "
    "고양이도 아마 이 구멍을 통해 철조망을 통과한 모양이었다. "
    "소녀는 철조망 너머를 아쉬운 듯 바라보고 있었다. "
    "주변을 살펴보던 나는, 이 철조망이 E구역 경계선을 가로지르고 있다는 것을 알아챌 수 있었다. "
    hide lbox4
    hide ef10
    show cef183
    with dissolve
    나 "“들어가 볼래?”"
    voice "voices/ge2.ogg"
    소녀 "“그래도 괜찮은 건가요?”"
    voice ""
    나 "“아마도.”" 
    hide cef183 with dissolve
    voice "voices/ge3.ogg"
    소녀 "“위험하지 않을까요? 이렇게 철조망도 쳐져 있잖아요.”"
    voice ""
    나 "“괜찮을 거야. 아마 안에는 아무도 없을 테니까.”"
    voice "voices/ge4.ogg"
    소녀 "“정말요?”" 
    voice ""
    나 "“으응, 여기로 들어가면 E구역이 나오지 않을까 싶은데.”" 

    "E구역이라는 말에, 소녀는 잠시 고민을 하는 눈치였다. "
    "결정을 내리기까지는 그리 오랜 시간이 걸리지 않았다. "
    "소녀는 철조망 쪽으로 한 발짝 다가섰다. "

    $ renpy.pause(2.5, hard=True)
    show cef118 with dissolve
    "철조망을 통과해 몇 걸음을 내딛자, 인기척이라고는 전혀 느껴지지 않는 텅 빈 동네가 모습을 드러냈다. "
    "구름이 흘러가지 않았다면 시간이 멈추었다고 해도 믿을 정도의 풍경이었다. "
    hide cef118
    show white at setposition
    with dissolve
    voice "voices/ge5.ogg"
    소녀 "“조용하네요.”" 
    voice ""
    나 "“그러게.”" 
    show cef87
    hide white
    with dissolve
    "불이 들어오지 않는 신호등. "
    show cef162 with dissolve
    "의미가 사라진 정류장의 배차 시간표. "
    hide cef87
    show cef156
    with dissolve
    "맥없이 점멸하는 네온 간판. "

    "정적 속에서 바라보는 모든 것들이 미묘한 분위기를 자아내고 있었다. "
    show cef155 with dissolve
    hide cef162
    hide cef156
    "차선과 도보의 경계 역시 의미를 잃어, 나와 소녀는 차로를 가로지르며 주변을 둘러보기 시작했다. "
    "마치 종말을 맞이한 세계에 불시착한 것만 같은 느낌이었다. "
    hide cef155 with dissolve
    show bg34
    show gi 9 at ch3
    with dissolve
    voice "voices/ge6.ogg"
    소녀 "“꼭 영화 세트장을 둘러보고 있는 것 같아요.”" 
    voice ""
    "며칠 전에 같이 봤던 포스트 아포칼립스 영화가 떠올랐는지, 소녀는 나와 비슷한 감상을 말했다. "
    show black at setposition with dissolve
    나 "“내일 곧장 세계가 멸망한다면 이런 모습이려나.”" 
    hide black
    show gi 6 at ch3
    with dissolve
    voice "voices/ge7.ogg"
    소녀 "“그럴지도요. 어쩌면 머나먼 미래의 모습일지도 모르고요.”" 
    voice ""
    "그렇게 이야기하며, 소녀는 가볍게 웃었다. "
    show black at setposition with fastdissolve1
    voice "voices/ge8.ogg"
    소녀 "“만약 이런 곳에 혼자 들어왔다면 견디지 못했을 거예요.”" 
    voice ""
    나 "“그건 왜?”" 
    show white at setposition with slowdissolve1
    $ renpy.pause(2.5, hard=True)
    voice "voices/ge9.ogg"
    소녀 "“왠지 예행연습이 되어버리는 것 같잖아요.”"
    voice ""
    나 "“…….”" 
    hide white
    hide black
    hide gi
    hide bg34
    hide cef118
    hide cef119
    with fastdissolve1
    "소녀의 웃음에서는 쓴맛이 묻어났다. "

    $ renpy.pause(2.5, hard=True)
    show bef1 with dissolve
    "셔터가 내려져 있는 약국을 지나다 말고, 길을 걷던 소녀가 내게 말을 건넸다. "
    hide bef1
    show bg34
    show gayeonpastelalpha at setposition behind gi
    show gi 12 at ch6 behind lbox5
    show lbox5 at setposition
    with dissolve
    voice "voices/ge10.ogg"
    소녀 "“아까 나머지 사건 두 개는 여기서 일어난 거라고 했잖아요.”" 
    voice ""
    나 "“그랬었지.”" 
    show gi 9 at ch6 behind lbox5 with chdissolve
    voice "voices/ge11.ogg"
    소녀 "“어떤 사건들이었나요?”" 
    voice ""
    나 "“둘 다 살인 사건이었어. 연쇄 살인 사건.”" 
    show gi 12 at ch6 behind lbox5 with chdissolve
    voice "voices/ge12.ogg"
    소녀 "“아, 맞다. 그때 어렴풋이 봤던 기억이 나요. 범인은 아직 수배중이라고 했던가요.”" 

    "소녀는 처음 내 집에 들어왔던 날, 나와 함께 훑어보았던 자료를 기억해낸 듯했다. "
    "나는 부연 설명을 덧붙였다. "

    나 "“으응. 범행 현장을 태워 버리는 바람에 흔적도 거의 안 남아서, 신원도 제대로 안 밝혀졌나 봐.”" 
    voice "voices/ge13.ogg"
    소녀 "“그래도 어쨌거나 이젠 그 범행 현장을 둘러볼 수 있게 된 거네요.”" 
    voice ""
    나 "“뭐…… 그렇긴 한데, 정말 확인 해보려고?”" 
    show gi 1 at ch6 behind lbox5 with chdissolve
    voice "voices/ge14.ogg"
    소녀 "“그래야만 하는 거니까요.”" 
    voice ""
    "선택의 여지가 없다는 것을, 소녀는 말하고 싶었던 거라 생각한다. "
    hide gi
    hide gayeonpastelalpha
    hide lbox5
    hide bg34
    with dissolve
    #$ renpy.free_memory()
    $ renpy.pause(2.5, hard=True)
    show signalrepeat with fastdissolve1
    "태블릿을 켜 확인할 수 있었던 건 이곳이 역외권이라는 사실 정도였다. "
    hide signalrepeat
    show cef186
    with dissolve
    "이야기했던 두 곳을 확인하는 것은 뒤로 제쳐두고, 나는 현지가 부탁했던 텔레이도스코프를 설치할 만한 장소를 찾는 중이었다. "
    hide cef186 with dissolve
    "Y자 형태의 로터리에 접어들어 주변을 살피려는데, 소녀가 돌연 나의 소매를 잡아당겼다. "
    show bg34
    show gi 9 at ch6
    with trans1
    voice "voices/ge15.ogg"
    소녀 "“저기 봐요, 아까 그 고양이예요.”" 
    voice ""
    "소녀는 Y자 로터리의 왼쪽 길목을 가리켰다. "
    play sound "soundeffects/pop.ogg"
    show cat with fastdissolve1
    나 "“어디? 어라, 정말이네.”" 
    hide cat
    show rockwalkeffect
    show black at setposition behind rockwalkeffect
    with dissolve
    "그곳으로 시선을 옮기자, 소녀의 손가락이 향한 곳에는 정말 아까 보았던 검은 고양이가 꼬리를 살랑살랑 움직이며 어딘가로 향하고 있었다. "
    hide rockwalkeffect
    hide black
    with dissolve
    voice "voices/ge16.ogg"
    소녀 "“어디로 가는 걸까요?”" 
    voice ""
    나 "“글쎄. 따라가 볼래?”" 
    show footprint at setposition with dissolve
    "소녀와 나는 곧장 고양이의 뒤를 밟았다. "
    "얼마 정도를 걸었을까. "
    "어딘가에 도착한 검은 고양이는 그리 높아 보이지 않는 펜스를 훌쩍 타고 그 안으로 넘어갔다. "
    "오래전에 폐쇄된 낡은 운동 경기장 같아 보였다. "
    "그리 멀지 않은 곳에서 출입구를 발견할 수 있었다. "
    hide footprint
    show white at setposition
    with slowdissolve1

    "녹슬어 있는 손잡이를 밀자, 삐걱대는 소리와 함께 문이 열렸다. "
    voice "voices/ge17.ogg"
    소녀 "“들어가 볼 건가요?”" 
    voice ""
    나 "“응, 고양이도 안으로 들어갔잖아.”" 

    "그렇게 이야기하긴 했지만, 무언가가 나를 안쪽으로 이끄는 듯한 기분이 들었다. "
    "무엇이 나를 그곳으로 이끌었는지는 알 수 없었다. "
    "그렇다고 그 검은 고양이가 나를 이곳까지 이끌었다고 하기엔, 너무 개연성 없는 게 아닐까. "
    hide white
    hide gi
    hide bg34
    hide lbox5
    hide gayeonpastelalpha
    with dissolve
    $ renpy.pause(2.5, hard=True)
    show cef187
    show bg35 behind cef187
    $ renpy.pause(1.5, hard=True)
    hide cef187 with dissolve
    "안으로 들어서 주위를 둘러보며, 나는 이곳이 야구장이었다는 것을 알아챌 수 있었다. "
    "초저녁의 야구장에서 불어오는 바람은 아무래도 익숙한 편이라, 혹시나 이 바람이 나를 이곳으로 이끈 건 아닐까 하는 생각을 해보았다. "
    "나를 따라 그라운드를 밟은 소녀는 고양이를 찾으려는 데 여념이 없어 보였다. "
    show cef188 with dissolve
    "1루 쪽의 파울 라인을 따라 천천히 그라운드를 살폈다. "
    "꽤나 오랫동안 방치되었는지, 그라운드는 한참 색이 바래 있었다. "
    hide cef188
    show gi 9 at ch6
    with dissolve
    voice "voices/ge18.ogg"
    소녀 "“아, 저기 있어요. 고양이.”" 
    voice ""
    "작동할 거라는 생각이 전혀 들지 않는 낡은 피칭 머신 옆에서, 소녀는 고양이를 발견했다. "
    hide gi
    show black at setposition
    with dissolve
    "그쪽으로 단숨에 달려간 소녀는 이번엔 고양이를 안아 드는 대신 그 옆에 쪼그려 앉아 털을 차근차근 쓰다듬었다. "
    "자신을 쓰다듬는 보이지 않는 손길이 기분 좋았는지, 고양이는 풀어진 듯한 갸르릉대는 소리를 내뱉았다. "
    "소녀가 고양이에게 시간을 할애하는 동안, 나는 그라운드 전경을 가만히 바라보았다. "
    hide black with dissolve
    $ renpy.pause(1.8, hard=True)
    "오렌지색으로 물들어가는 그라운드 한귀퉁이에서, 나는 오랜만에 그 소리를 들을 수 있었다. "
    stop music fadeout 1.0
    hide bg35 with dissolve

    $ renpy.pause(1.8, hard=True)
    play music "sounds/talknoise.ogg" fadein 1.0
    shnvl "그 소리를―――"
    
    show cef189
    $ renpy.pause(1.8, hard=True)
    show white at setposition with dissolve

    shnvl "―――"
    hide cef189
    shnvl "……?" 
    show cef190 at setposition with dissolve
    shnvl "그리고 그 소리는, 나를 부르고 있었다. "
    shnvl "발걸음을 돌려 뒤를 바라보았지만, 그 소리는 착각처럼 나의 귓가를 맴돌았다. "
    show cef191 at setposition
    show cef192 at setposition behind cef191
    with dissolve
    $ renpy.pause(1.2, hard=True)
    hide cef191 with dissolve
    shnvl "한 걸음, 발걸음을 내딛자 흙바닥과 신발 밑창이 맞부딪히는 소리가 들려왔다. "
    hide white
    shnvl "흐릿해져 있던 기억 조각 중 하나가 빛을 되찾으려는 신호였다. "



    shnvl "―――" 
    show white at setposition 
    hide cef192
    hide cef190
    with slowdissolve1
    shnvl "누군가가 나를 애타게 부르고 있었다. "
    show cef193 at setposition with slowdissolve1
    shnvl "――――――" 
    
    shnvl "무언가 중요한 것을 잊은 건 아닐까 하는 생각이 들었다. "

    stop music fadeout 3.0
    hide cef193
    hide white
    with fastdissolve1
    $ renpy.pause(2.5, hard=True)
    show lbox2 at setposition
    show cef187 behind lbox2
    show bg35 behind cef187
    $ renpy.pause(1.5, hard=True)
    hide cef187 with dissolve
    "눈을 감고 바라본 내면의 세계는 정체를 알 수 없는 소리로 뒤덮여 있었지만, 눈을 떠서 돌아본 주변은 당연하게도 정적에 휩싸여 있었다. "
    "외야 필드를 가로지르다 말고, 나는 소녀가 있는 곳으로 발걸음을 되돌렸다. "
    "생각해보니 지금쯤 터미널로 돌아가지 않으면 막차를 놓칠 것 같다는 생각에서였다. "
    "소녀는 앉아있던 1루 쪽 덕아웃에서 조금 떨어진, 빛이 바래 경계선이 희미해질 대로 희미해진 대기 타석 부근에서 고양이와 함께 시간을 보내는 중이었다. "
    hide lbox2
    show black at setposition
    with dissolve
    $ renpy.pause(1.5, hard=True)
    hide black
    show gi 4 at ch3
    with chdissolve
    play music "sounds/bgm5.ogg" fadein 1.0
    "소녀는 내가 돌아온 것을 보더니 나에게 그쪽으로 다가오라는 손짓을 건넸다. "
    voice "voices/ge19.ogg"
    소녀 "“여기 좀 보세요. 꽃이 피어 있어요.”" 
    hide cef187
    hide gi
    show cef194
    with dissolve
    voice ""
    "소녀의 곁으로 다가가자, 그곳에는 정말 푸른빛이 감도는 꽃 한 송이가 외롭게 피어 있었다. "

    나 "“정말이네. 사람의 손이 안 닿아서 그런가.”" 
    hide cef194
    show cef195
    with dissolve
    "살랑살랑 불어오는 여름 바람에, 고양이를 쓰다듬으며 꽃송이를 바라보던 소녀의 단발이 하늘하늘 나부꼈다. "
    "새까만 머리칼 틈새로 보이는 소녀의 표정은 마치 그때 가로등에 새겨졌던 작은 무지개 조각을 보았을 때와 비슷했다. "
    voice "voices/ge20.ogg"
    소녀 "“예뻐요.”" 
    voice ""
    "이번에도 저번과 같은, 군더더기 없는 감상이었다. "
    voice "voices/ge21.ogg"
    소녀 "“한 송이밖에 안 피어 있는 게 조금 아쉽지만요.”" 
    voice ""
    "소녀는 쓰다듬던 고양이를 내려놓고선 무릎을 털고 몸을 일으켰다. "

    나 "“이제 슬슬 돌아가 봐야 할 것 같아.”" 
    hide cef195 with dissolve
    "소녀는 안 그래도 그러려 했다는 듯 고양이에게 작별 인사를 건네었다. "
    "고양이는 어느새 소녀의 손길에 익숙해져 있었는지, 허공을 바라보며 아쉬운 울음소리를 내뱉었다. "
    "막차가 도착하기까지는 두 시간 정도가 남아있었기에, 나와 소녀는 조금 서둘러 그라운드를 빠져나왔다. "
    hide bg35 with trans1
    $ renpy.pause(2.5, hard=True)
    show cef228 with trans1
    "오렌지색으로 칠해져 있던 하늘에는 아까 보았던 고양이와 꼭 닮은 색이 덧대어지고 있었다. "
    "어둠이 차츰 드리워지는 거리를 걷던 나는, 간과하고 있었던 사실 한 가지를 알아채게 된다. "
    hide cef228
    show blur1
    with dissolve
    "거리는 어둠에 잠겨가고 있었다. "
    "도로마다 세워져 있는 가로등에서 불빛이 새어 나오는 일은 없었다. "
    hide blur1
    show blur3
    with dissolve
    "인기척이라고는 전혀 느껴지지 않는 폐건물에서는 불빛은커녕 소곤거리는 말소리조차 들려오지 않았다. "
    "이정표로 삼을 만한 기준점이 모두 사라진 듯했다. "
    hide blur3
    show blur2
    with dissolve
    나 "“큰일났네.”" 
    hide blur2
    with dissolve
    "휴대용 태블릿은 이미 시계 역할을 겸한 손전등으로 전락한 지 오래였다. "
    show blurrepeat
    show sign
    with dissolve
    "설상가상으로 모퉁이를 돌아 골목길에 접어들자 묘한 기시감이 느껴졌다. "
    "같은 곳을 빙빙 돌고 있는 것만 같은 기분이 들었다. "
    "이런 말을 하긴 그렇지만, 아무래도 길을 잃은 모양이었다. "
    hide blurrepeat
    hide sign
    with fastdissolve1
    "새까만 어둠 속에서, 소녀의 목소리가 들려왔다. "
    show blur5
    show gi_night 1 at ch6 behind lbox2
    show lbox2 at setposition
    with dissolve
    voice "voices/ge22.ogg"
    소녀 "“저희, 길을 잘못 든 것 같죠?”" 
    hide gi_night
    show gi 3 at ch6 behind lbox2
    with dissolve
    voice ""
    "나는 소녀를 향해 플래시를 비췄다. "

    나 "“…… 그런 것 같네.”" 

    "불빛 속에서 나를 빤히 올려다보고 있던 소녀의 눈동자가 반짝였다. "

    나 "“어두워지니까 어디가 어디였는지 기억이 하나도 안 나.”" 
    show gi 9 at ch6 behind lbox2 with chdissolve
    voice "voices/ge23.ogg"
    소녀 "“태블릿에 있는 지도를 사용하면 되잖아요?”" 
    show signal1 with fastdissolve1
    voice ""
    나 "“보다시피. 완전 먹통이야.”" 

    "나는 소녀에게 신호가 잡히지 않는 태블릿의 상태를 보여주었다. "
    "이럴 줄 알았으면 빵조각이라도 챙겨와서 뿌리며 다녔어야 했나. "
    hide signal1
    show cef229
    show cef230 behind cef229
    with dissolve
    $ renpy.pause(1, hard=True)
    hide cef229 with dissolve
    "시각은 여덟 시를 향해가고 있었다. "
    "아무래도 지난번 터미널에서 막차를 타지 못했을 때보다 훨씬 더 난감한 상황인 것 같았다. "
    hide cef230
    show gi 3 at ch6 behind lbox2
    with dissolve
    voice "voices/ge24.ogg"
    소녀 "“으음…… 길을 잘못 든 게 아니라 잃은 거였네요. 그럼 어쩔 수――― 우앗―――”" 
    show red with dissolve
    voice ""
    "길을 걷던 소녀가 어둠 속에서 잠깐 균형을 잃는다. "
    "소녀의 무릎이 바닥에 부딪히기에 아슬아슬하게 앞서 나의 손이 소녀의 손목을 붙잡는다. "
    hide red
    show gi 17 at ch6 behind lbox2
    with dissolve
    "나의 손을 지지대 삼아 균형을 되찾은 소녀가, 내 쪽을 바라보며 머쓱한 표정을 지었다. "
    show gi 6 at ch6 behind lbox2 with chdissolve
    voice "voices/ge25.ogg"
    소녀 "“…… 여기서 더 헤맸다간 날이 밝아서도 길을 못 찾을 수 있으니 근처에서 잠을 잘 만한 곳을 찾아보죠.”"
    voice ""
    나 "“그래야겠다.”" 
    hide gi
    hide lbox2
    hide blur5
    show lbox1 at setposition
    show night at nightmove3 behind lbox1
    with dissolve
    "손목과 얽혀있던 손은 자연스레 넘어지지 않기 위함을 핑계로 서로의 손바닥을 마주하게 되었다. "
    "맞잡은 손에서 소녀의 악력이 평소보다 더 세게 느껴지는 듯한 건, 단순히 기분 탓만은 아니었을 것이다. "
    "주변에서 마땅히 하루를 넘길만한 장소를 찾기 시작한 지 십여 분 만에, 나와 소녀는 근처의 마을 회관을 발견할 수 있었다. "


    hide lbox1
    hide night
    with trans3
    $ renpy.pause(1, hard=True)
    show bg22_1 with trans3
    "마을 회관 내부에는 제법 넓으면서도 깔끔하게 정돈된 방이 한 칸 있었다. "
    "아마도 휴식을 위해 공공재로 사용되던 방인 듯 싶었다. "
    "뭐, 어차피 사람이 없으니 무슨 용도였든 상관은 없겠지만 말이다. "
    play sound "soundeffects/switch.ogg"
    hide bg22_1
    show bg22_2
    with dissolve
    "켜질 거라는 기대는 하지 않았는데, 전구에 달려있는 로프를 당기자 딸깍하는 소리와 함께 불이 들어왔다. "
    "아마도 자가 발전기를 이용하는 거라, 나는 추측했다. "
    "벽장에 들어있던 이불을 꺼내 두 사람 몫의 이부자리를 폈다. "
    hide bg22_2 with dissolve
    "소녀는 피곤했는지 곧장 이부자리 속으로 몸을 파묻었다. "
    "나는 서머 카디건을 벗어 두려다 말고 마음을 바꿔 다시 서머 카디건을 몸에 걸쳤다. "
    show cefecg2_2 with dissolve
    나 "“잠깐 좀 나갔다 올게.”" 
    voice "voices/ge26.ogg"
    소녀 "“어디 가는 거예요?”"
    voice ""
    나 "“어디 가려는 건 아니고, 그냥 근처만 둘러보려고.”" 
    hide cefecg2_2 with trans3
    "이부자리에 몸을 누여 나를 올려다보고 있던 소녀를 뒤로 한 채, 나는 바깥으로 발걸음을 옮겼다. "
    "태블릿의 플래시를 켜려 했는데, 어둠에 적응하기라도 한 건지 밤의 거리가 어렴풋이 시야에 들어왔다. "
    $ renpy.pause(1, hard=True)
    show stars_1_ with fastdissolve1
    $ renpy.pause(0.7, hard=True)
    show stars_2 with fastdissolve1
    $ renpy.pause(0.7, hard=True)
    show cef124
    show cef125 behind cef124
    with dissolve
    $ renpy.pause(2, hard=True)
    hide cef124 with dissolve
    "카디건 주머니에 태블릿을 집어넣고 바라본 밤하늘에는, 누가 흩뿌려놓기라도 한 듯 셀 수 없이 많은 별들이 반짝이고 있었다. "
    hide stars_1_
    hide stars_2
    "처음이었다. "
    "그렇게 많은 별빛이 반짝이는 밤하늘을 본 건. "
    "혼자 보기엔 아까운 장면이라는 생각이 들려는 찰나, 옆에서 소녀의 목소리가 들려왔다. "
    hide cef125
    show cef126
    with dissolve
    voice "voices/ge27.ogg"
    소녀 "“별빛이 되게 밝네요.”" 
    voice ""
    "어느새 마을 회관 밖으로 나온 소녀가 밤하늘을 바라보고 있었다. "

    나 "“그러게. 나도 처음 봐. 밤하늘에 저렇게 별이 많이 떠 있는 건.”" 
    hide cef126
    show cef127
    with dissolve
    "정확히는, 처음 알았다고 하는 것이 옳겠지만 말이다. "
    "나는 마을 회관에 들어오며 눈여겨 봐두었던 자판기 쪽으로 소녀와 함께 걸어갔다. "
    "그곳에서 음료수를 뽑아 마시며, 우리는 가만히 별빛을 감상했다. "
    hide cef127
    show cef125
    with dissolve
    "기억 속에서도, 다른 곳에서도 볼 수 없었던 특별한 장면이었다. "
    나 "“어제 비가 그쳐서 그런지, 하늘이 더 맑나 봐.”" 
    hide cef125
    show cef126
    with dissolve
    voice "voices/ge28.ogg"
    소녀 "“여기서 길을 잃지 않았다면, 이런 예쁜 풍경도 못 봤겠어요.”"
    voice ""
    나 "“그렇긴 하네.”"
    voice "voices/ge29.ogg"
    소녀 "“…… 다행이에요.”"
    voice ""
    "그렇게 중얼거리며, 소녀는 가볍게 웃음을 지어 보였다. "
    "밝은 별빛이 아니었다면 미처 눈치채지 못했을 희미한 미소였다. "
    hide cef126 with dissolve
    "빈 캔을 쓰레기통에 던져 넣고서는 별빛에 윤곽이 드러난 도로로 발걸음을 내딛으려는데, 소녀는 곧장 나의 옆을 따라붙었다. "
    show lbox2 at setposition
    show night at nightmove3 behind lbox2
    with dissolve
    voice "voices/ge30.ogg"
    소녀 "“잠깐만요, 같이 가요.”"
    voice ""
    나 "“피곤할 텐데, 굳이 안 따라와도 괜찮아.”"
    voice "voices/ge31.ogg"
    소녀 "“어둡잖아요. 혼자 걷다가 실족사하기라도 하면 어쩌려고 그러나요?”"
    voice ""
    나 "“생각보다 별빛이 밝아서 괜찮을 것 같아. 그리고 실족사라니, 그건 좀…….”"
    voice "voices/ge32.ogg"
    소녀 "“그렇지만 죽음은 생각보다 가까이에 있는걸요. 그리고…….”" 
    voice ""
    "그리고? "
    hide lbox2
    hide night
    show white at setposition
    with slowdissolve1

    "별빛 속에서, 소녀가 고개를 치켜들었다. "
    hide white with dissolve
    voice "voices/ge33.ogg"
    소녀 "“혼자 있으면 좀 그렇단 말이에요.”"
    voice ""
    나 "“…… 알겠어.”" 
    show gayeonpastel at setposition with dissolve
    "소녀는 다시 나의 손을 잡았다. "
    hide gayeonpastel with dissolve
    show walkingon at setposition
    show walking at walkingeffect behind walkingon
    with dissolve
    voice "voices/ge34.ogg"
    소녀 "“어디로 가려는 건가요?”"
    voice ""
    나 "“그냥 요 근처만 둘러보려는 거야.”"
    voice "voices/ge35.ogg"
    소녀 "“뭔가 찾고 있는 거라도 있나요?”"
    voice ""
    나 "“그렇기도 하고.”" 
    
    "그리 멀리 가지는 않을 생각이었다. "
    hide walkingon
    hide walking
    with dissolve
    "정말 말한 대로 주변만 슬쩍 둘러보려 했던 것뿐이었는데, 찾으려던 장소는 생각보다 금방 나의 눈에 띄었다. "
    show bg23 with trans3
    "마을 회관에서 고작 한 블록 정도 떨어진 곳에서, 나는 4층짜리 건물 하나를 발견할 수 있었다. "
    "이제는 사용하지 않는 폐전신국인 모양이었다. "
    hide bg23
    show bg23 at bgeffect1 behind lbox4
    show lbox4 at setposition
    with dissolve

    "나는 걸음을 멈춰 세우고서는 그 자리에서 위를 빤히 올려다보았다. "
    "얼핏 보기에는 텔레이도스코프를 설치하기에 괜찮은 장소 같았다. "
    "작동하지 않는 자동문을 손으로 밀자 덜커덩하는 소리와 함께 들어갈 틈이 생겼다. "
    hide bg23
    show lbox4 at setposition
    with dissolve
    show bg23
    show gi_night 9 at ch3
    with dissolve
    voice "voices/ge36.ogg"
    소녀 "“들어가려는 건가요?”"
    voice ""
    나 "“응. 확인할 게 있어서.”" 
    hide gi_night 9
    hide bg23
    show white at setposition
    with dissolve
    "건물 내부의 모습이 플래시에 비쳐진다. "
    "오랫동안 인적이 끊긴 것을 증명하듯 건물 내부는 황폐한 빛으로 물들어 있었다. "
    show cef197
    hide white
    with dissolve
    "공포 영화도 아니고, 한밤중에 달랑 손전등 하나만 갖고 이런 폐건물 안을 어슬렁거린다니. "
    "살짝 미묘한 분위기가 감도는 것 같기도 했다. "
    hide cef197
    show cef133
    with dissolve
    voice "voices/ge37.ogg"
    소녀 "“혹시 다른 귀신이라도 찾으려는 건가요?”"
    voice ""
    나 "“아니. 그때 네가 오컬트부실에서 봤던 상자처럼 생긴 기계, 기억나?”"
    voice "voices/ge38.ogg"
    소녀 "“네, 기억나요.”"
    voice ""
    나 "“그걸 설치할만한 장소를 찾아야 해서. 마침 이 건물 옥상이 괜찮아 보였거든.”"
    voice "voices/ge39.ogg"
    소녀 "“그랬던 건가요. 그런데 그건 어디에 쓰려는 물건인가요?”"
    voice ""
    나 "“플랜 B라고나 할까. 나도 원리는 잘 모르지만, 들은 대로라면 그 기계로 너를 소멸시킬 수 있을지도 몰라.”" 
    show cef134 with dissolve
    voice "voices/ge40.ogg"
    소녀 "“그런가요. 앗, 거기 조심해요―――”" 
    hide cef133
    show cef135
    with dissolve
    voice ""
    "소녀의 외침에 아래로 플래시를 비추자 널브러진 장비들의 잔해가 눈에 들어왔다. "
    hide cef134
    "하마터면 넘어질 뻔했다. "
    "발걸음에 조금 더 신중을 기해야겠다고 생각하며, 나는 옥상으로 향하는 계단을 찾기 시작했다. "
    hide cef135 with dissolve
    voice "voices/ge41.ogg"
    소녀 "“꼭 귀신이라도 튀어나올 것 같은 분위기네요.”"
    voice ""
    나 "“네가 그런 말 하니까 뭔가 이상한데.”" 
    hide cef135
    show staireffect
    show cef198 behind staireffect
    with dissolve
    "모퉁이를 돌아 위층으로 향하는 계단을 찾은 나는 소녀와 함께 조심조심 계단을 올랐다. "
    "걸음을 내디딜 때마다 계단에서 일어나는 퀘퀘한 먼지 냄새가 코끝을 간질였다. "
    "옥상 문이 닫혀있으면 어쩌나 하는 걱정을 잠깐 했지만, 다행히도 옥상 문은 열려 있는 채였다. "
    hide staireffect
    hide cef198
    show white at setposition
    with slowdissolve1
    "손잡이를 당기자 이번에도 삐그덕대는 소리와 함께 문이 열렸다. "
    "미적지근한 여름 바람이 불어오고 밤하늘이 내려앉는 곳. "
    stop music fadeout 3.0
    "옥상이란 그런 장소라는 것을 다시 한번 느꼈다. "
    hide white with dissolve
    $ renpy.pause(2, hard=True)
    
    play music "sounds/bgm6.ogg" fadein 1.0
    "소녀가 밤하늘을 둘러보는 사이, 나는 폐전신국 옥상의 구조와 안테나의 상태를 사진으로 찍어두었다. "
    "좀 더 많은 양의 전파를 송수신할 수 있는, 텔레이도스코프를 설치할 만한 장소. "
    "그런 장소를 어떻게 찾나 했는데, 신기하리만치 일이 잘 풀린 것 같다는 생각이 들었다. "
    "소녀 덕분이라고 해야 하는 걸까. "
    show cef231 with dissolve
    "발걸음을 돌려 바라본 곳에서, 소녀는 난간대에 기대어 어딘가를 빤히 바라보고 있었다. "
    "찍힌 사진을 확인하고선, 나는 소녀에게 다가갔다. "
    "생각에 잠겨있기라도 했는지, 소녀는 내가 바로 옆에 나타나고서야 나의 기척을 눈치 채고선 고개를 들었다. "
    voice "voices/ge42.ogg"
    소녀 "“벌써 끝난 거예요?”"
    voice ""
    나 "“으응. 사진은 다 찍었고, 애초에 금방 돌아가려 했었어.”" 

    "밤하늘을 바라보고 있을 거라는 내 생각과는 달리, 소녀의 시선은 아래를 향해 있었던 모양이었다. "
    "아래쪽을 힐긋 내려다보았지만, 옥상에서 바라본 폐도시의 조감은 그저 깜깜할 뿐이었다. "

    나 "“그치만 잠시 바람 쐬다 가는 것도 나쁘진 않겠다.”" 

    "나는 난간대 너머의 풍경으로부터 시선을 떼려는 소녀의 옆에 그대로 자리를 잡았다. "
    "소녀도 내 제안이 싫지는 않았는지, 바라보던 곳을 향해 도로 시선을 옮겼다. "
    play sound "soundeffects/wind1.ogg" fadein 1.0
    "위와 아래가 뒤바뀐 듯한 풍경이었다. "
    "가벼운 바람이 일어 소녀의 머리카락이 하늘하늘 나부꼈다. "
    "나는 살짝 고개를 틀어 그런 소녀의 모습을 바라보고 있었다. "
    stop sound fadeout 4.0
    voice "voices/ge43.ogg"
    소녀 "“저기, 하나 물어볼 게 있는데. 괜찮을까요?”" 
    voice ""
    "소녀는 여전히 시선을 정면에 고정시킨 채였다. "

    나 "“응. 뭔데?”" 

    "나 역시 여전히 그런 소녀의 모습에서 눈을 떼지 않고 있었다. "
    voice "voices/ge44.ogg"
    소녀 "“{color=#00ccff}당신은 제가 유령이라는 걸, 알고 있었던 건가요?{/color}”" 
    voice ""
    "소녀가 아까부터 생각에 빠져있었던 이유는 이런 질문을 하기 위해서였던 걸까. "
    "소녀가 고개를 돌려 내 쪽으로 시선을 옮겼다. "
    show black at setposition with fastdissolve1
    "흩날리는 소녀의 머리카락을 바라보고 있던 나는 그대로 소녀와 시선을 마주친다. "

    나 "“아니. 난 애초에 그날 너를 처음 봤는걸.”" 

    "딱히 생각할 시간이 필요한 건 아니었다. "
    "생각의 여지가 필요하다면 그건 대답에 대한 것이 아닌 소녀가 어떤 이유에서 저런 질문을 하게 되었는지에 대해서겠지. "
    hide black with fastdissolve1
    voice "voices/ge45.ogg"
    소녀 "“그렇지만 아까, 제가 부실에서 봤던 기계가 유령을 소멸시키는 데에 쓰인다고 말했잖아요. 그렇다는 건, 예전부터 이런 일이 있을 걸 알고 있었다는 거 아닌가요?”" 
    voice ""
    나 "“그건 아냐. 설명하긴 좀 복잡하지만.”" 
    voice "voices/ge46.ogg"
    소녀 "“그런가요.”" 

    "나의 부실한 대답에도 불구하고, 소녀는 금세 내 말에 수긍을 표했다. "

    나 "“어라, 생각보다 빨리 믿네.”"
    voice "voices/ge47.ogg"
    소녀 "“그쪽이 거짓말을 할 거라고는 생각하지 않는걸요.”"
    voice ""
    나 "“그런가.”" 
    show night at nightmove3 with dissolve
    "왠지 머쓱함이 느껴지는 이유였다. "
    "다시금 고개를 돌린 소녀가 폐도시의 새까만 풍경을 바라보았다. "
    "머릿속의 생각을 정리하는 데엔 별천지보다는 차분한 먹색 풍경이 도움이 되는 것 같았다. "
    voice "voices/ge48_1.ogg"
    trnvl_so "실은, 그런 생각을 했었어요. 혹시나 이 세계가 끝없이 타임 리프를 반복하고 있는 건 아닐까 하고요. "
    voice "voices/ge48_2.ogg"
    trnvl_so "당신은 이전에도 몇 번이고 저를 구원하려 했었고, 그래서 저를 만나리라는 걸 이미 알고 있었기에 제가 유령인 걸 의심조차 하지 않았던 건 아닐까. "
    voice "voices/ge48_3.ogg"
    trnvl_so "그래서 미리 그런 기계를 만들고 있던 게 아닐까. 저만 당신을 기억하지 못하는 게 아닐까……." 
    
    hide night
    show light1 at ballef1_
    show light1_1 at ballef2_
    with dissolve
    voice ""
    나 "“그럴 리가 없잖아.”"
    voice "voices/ge49.ogg"
    소녀 "“그렇겠죠?”" 

    "별빛이 너무나도 밝았기에, 나는 소녀가 희미한 웃음을 삼키는 것을 알 수 있었다. "
    voice "voices/ge50.ogg"
    소녀 "“하지만, 꼭 운명 같았으니까요. 여지껏 있었던 모든 일이요.”" 
    show black at setposition with fastdissolve1
    show unmy with slowdissolve1
    voice ""
    "운명이라. "
    "그 순간, 운명이라는 단어가 한없이 막연하게 느껴졌다. "
    hide unmy
    hide black
    hide light1
    hide light1_1
    show light1 at ballef1_
    show light1_1 at ballef2_
    with dissolve
    나 "“그러게. 왜 하필 나였을까. 너를 볼 수 있는 사람이.”"
    voice "voices/ge51.ogg"
    소녀 "“…… 제가 평범했던 일상을 깨버린 거네요.”"
    voice ""
    나 "“그럴 의도로 한 말 아니거든. 그냥, 궁금했던 거니까. 너와는 아무런 접점도 없었을 내가 왜 너를 볼 수 있는 건지 말이야. 그땐 짚이는 게 한 가지 있기는 했었는데, 다시 생각해보니까 잘 모르겠어.”" 
    voice "voices/ge52.ogg"
    소녀 "“짚이는 거요?”"
    voice ""
    나 "“응. 그런 게 있어.”" 
    hide light1
    hide light1_1
    show black at setposition
    with dissolve
    "소녀는 그 짚이는 것이 무엇인지 궁금해하는 눈치였지만, 나는 다른 곳으로 화제를 돌렸다. "
    hide black with dissolve
    나 "“그건 그렇고, 너는 어떻게 처음 보는 나를 덜컥 믿을 생각을 했어?”"
    voice "voices/ge53.ogg"
    소녀 "“글쎄요, 그때도 운명이라 생각했던 걸까요.”"
    voice ""
    나 "“그 운명 때문에 네가 이렇게 됐는데도?”"
    voice "voices/ge54.ogg"
    소녀 "“그러게요.”" 
    stop music fadeout 3.0
    hide cef231
    show sasul1
    with dissolve
    voice ""
    "나의 어깨에 슬며시 몸을 기대는 소녀. "
    hide sasul1
    show sasul2
    with trans4
    소녀 "“―――”"
    hide sasul2
    show sasul3
    with trans4
    play music "sounds/talknoise.ogg" fadein 1.0
    "분명 뭐라 소녀가 내게 말을 건넨 것 같은데. "
    hide sasul3
    show sasul4
    with trans4
    "갑자기 속이 울렁거리기 시작했다. "
    hide sasul4
    show sasul5
    with trans4
    "전에도 자주 겪었던 감각이 심장으로부터 올라왔다. "
    hide sasul5
    show sasul6
    with trans4
    "무언의 아우성이다. "
    hide sasul6
    show unmy
    with trans4
    "나를 과거의 한구석으로 불러내는 무언의 아우성. "
    hide unmy with trans4
    $ renpy.pause(2.5, hard=True)
    show sasul1 with trans4
    "나의 옆에 기댄 소녀는 그저 편안한 얼굴로 불어오는 바람을 만끽하고 있었다. "
    "심장이 시끄럽게 쿵쾅댔다. "
    "더 이상 소녀에게 기대는 것을 허락했다간 괜히 심장 박동 소리를 들킬 것 같아, 나는 소녀를 일으켜 세웠다. "
    hide sasul1
    show night at nightmove3_
    stop music fadeout 3.0
    나 "“이제 슬슬 돌아가자.”" 

    "애써 아무렇지도 않은 척 소녀에게 돌아가자는 손짓을 건넸다. "
    hide night with dissolve
    $ renpy.pause(3, hard=True)
    show cef16 with dissolve
    play music "sounds/bgm2.ogg" fadein 1.0
    "폐전신국에서 빠져나와 마을 회관으로 돌아가는 동안에도 심장 박동은 가라앉을 생각이 없어 보였다. "
    "자꾸만 들려오는 무의식의 목소리 때문이었을까. "
    "꼭 누군가가 나를 지켜보고 있는 것 같다는 착각마저 들 정도였다. "
    "요란하게 들려오는 무의식의 소리를 가라앉히기 위해 심호흡을 반복하는데, 옆에서 소녀의 목소리가 들려왔다. "
    hide cef16
    show blur5
    show gi_night 6 at ch3
    with dissolve
    voice "voices/ge55.ogg"
    소녀 "“분명 누구의 기억 속에도 남지 않기로 했었는데. 저도 모르게 그 약속을 어기게 되네요.”" 
    voice ""
    "조금 허탈하다는 투로, 소녀가 이야기했다. "
    voice "voices/ge56.ogg"
    소녀 "“그렇지만, 분명 언젠간 잊혀지게 될 테니까요.”" 


    show cef55 with dissolve
    voice ""
    "‘그렇지 않아’라는 이야기가 목끝까지 차올랐지만, 끝내 소리의 형태를 이루지 못하고 사라져버린다. "
    "‘절대 잊지 않아’같은 이야기는 할 수 없다. "
    show mymy with dissolve
    "나는 분명 이름조차 알지 못하는 소녀를 언젠가는 잊게 될 것이다. "
    hide cef55
    "나를 이명처럼 맴도는, 기억의 조각으로 이루어진 무언의 아우성이 그 증거이기도 했다. "
    show cef31 with fastdissolve1
    voice "voices/ge57.ogg"
    소녀 "“그래도, 짤막한 추억 정도라면 괜찮을 거라 생각해요. 그렇겠죠?”" 
    hide mymy
    voice ""
    "소녀는 나의 눈치를 살피려는 듯, 고개를 들어 나의 눈동자를 바라보았다. "
    hide cef31
    hide blur5
    hide gi_night
    show paperplane at pos_center
    with dissolve
    나 "“그런 건 나중에 생각해도 되잖아.”" 

    "그 대답이 소녀에게 어떻게 들렸을지는, 나도 잘 모르겠다. "
    hide paperplane with dissolve
    $ renpy.pause(2.5, hard=True)

    "마을 회관에 다시 돌아온 우리는 곧장 이부자리에 누워 잠을 청했다. "
    "소녀는 몸을 몇 번 뒤척이더니 금세 잠에 빠져들었다. "

    "길었던 하루가 끝나고, 밤이 깊어가고 있었다. "
    stop music fadeout 3.0
    $ renpy.pause(2.5, hard=True)
    show cef176 with dissolve
    play music "sounds/bgm1.ogg" fadein 1.0
    "눈을 떴을 땐 아침의 기운이 주위를 감돌고 있었다. "
    "배터리가 아슬아슬하게 남아있던 태블릿을 켜 시각을 확인했다. "
    "일곱 시 삼십 분. "
    "하지만 창밖으로 보이는 인적이 사라진 거리는 마치 지금이 그보다 이른 시각처럼 느껴지기도 했다. "
    hide cef176
    show cefecg2_1
    with dissolve
    "바로 옆의 이부자리에는 소녀가 곤히 잠에 들어 있는 모습이 보였다. "
    "소녀보다 일찍 일어난 건 오래간만이라는 생각이 들었다. "
    "나는 소녀의 곁으로 다가가, 바로 옆에 쪼그려 앉았다. "
    "잠들어 있는 소녀의 모습을 보자니, 터미널에서 밤을 지새웠던 일이 문득 떠올랐다. "
    "깊은 잠에 들어 있는 소녀의 모습은 그녀와 어울리지 않는 무방비한 상태다. "
    "그리고 소녀보다 일찍 일어나 누릴 수 있는 특권 중 하나는, 그런 소녀의 모습을 마음껏 바라볼 수 있다는 것. "
    "그렇게 몇 분 정도를 소녀를 바라보고만 있었다. "
    hide cefecg2_1 with dissolve
    play sound "soundeffects/bed1.ogg"
    voice "voices/ge58.ogg"
    소녀 "“우음…….”" 
    voice ""
    "소녀가 몸을 뒤척이기 시작하자, 나는 아무 일도 없었던 척 그녀를 깨웠다. "

    소녀 "“…….”" 
    
    "부스스 눈을 뜬 소녀가 눈가를 비비며 주변을 둘러보았다. "
    show cef176 with dissolve
    "날이 밝았음을 알아챈 소녀는 이부자리를 습관처럼 정리하고선 몸을 일으켰다. "
    "돌아가는 길을 찾는 건 그리 어렵진 않았다. "
    "어제 통과했던 그 철조망을 다시 넘어 F구역으로 돌아온 우리는 열차를 타고 곧장 집으로 향했다. "
    hide cef176 with dissolve
    $ renpy.pause(2.5, hard=True)
    show plate with dissolve
    "집에 도착해서는 소녀가 만들어준 점심으로 허기를 채웠다. "
    "오랜만에 소녀는 새로운 레시피를 떠올렸는지, 색다른 음식이 식탁에 내어졌다. "
    hide plate
    show pastelgbig with dissolve
    "신기하다고나 할까, 어쩜 이렇게 매번 내 입맛에 딱 맞는 음식만 만들어 내는지. "
    "모르겠다. "
    hide pastelgbig
    show pastelgbig2
    with dissolve
    "귀신에 쓰이기라도 한 걸까. "
    hide pastelgbig2
    show white at setposition
    with dissolve
    "어쨌거나, 나중에 물어볼 레시피가 한 가지 더 생긴 것 같았다. "
    hide white with dissolve
    $ renpy.pause(2.5, hard=True)

    show bg27 with trans3
    shnvl_me "텔레이도스코프를 설치할 만한 장소를 찾은 것 같아"

    "샤워를 하고선 침대에 누워 태블릿을 만지던 나는, 현지에게 그런 내용의 문자 메시지를 보냈다. "
    "따뜻한 물에 샤워를 하고 침대에 누워 있자니, 절로 몸이 나른해지는 것 같았다. "
    "잠시 눈을 감고 침대의 포근함을 즐긴지 1분 정도가 지났을까. "
    "현지의 답장이 도착했다. "

    shnvl_hy "정말요? "
    
    "현지의 답장이 온 것을 확인한 나는 찍어 놓았던 사진을 첨부해 회신을 보냈다. "

    shnvl_me "그래서 말인데 혹시 내일 시간 있어? "
    show highpink with fastdissolve1
    $ renpy.pause(0.6, hard=True)
    hide highpink with fastdissolve1
    "답장을 기다리며 태블릿을 내려놓으려는데, 문득 위화감이 느껴졌다. "

    "무언가가 결여된 듯한, 묘한 위화감. "
    stop music fadeout 3.0
    hide bg27
    show hyunjipastel at setposition
    with fastdissolve1
    "위화감의 정체를 찾으려 태블릿을 다시 확인하려는 찰나, 이번엔 문자 대신 전화가 걸려왔다. "
    "현지의 전화였다. "
    hide hyunjipastel
    show hyunjicall_
    show callspin_ at clspin
    with dissolve
    play music "sounds/bgm3.ogg" fadein 1.0
    voice "voices/he1.ogg"
    현지 "“말도 안 돼요. 선배, 어떻게 이런 곳을 하루만에 찾은 거예요?” "
    voice ""
    "전화를 받자, 현지의 목소리가 또렷이 들려왔다. "
    "역시, 괜한 위화감이었던 거겠지. "
    hide hyunjicall_
    hide callspin_
    show water at waterrepeat
    with dissolve
    나 "“아, 그게. 어쩌다 보니 그렇게 됐어. 그보다, 여기 정도면 텔레이도스코프는 설치할 수 있을 것 같아?”"
    voice "voices/he2.ogg"
    현지 "“음, 이런 곳이라면 충분할 것 같아요.”" 
    hide water
    show hyunjicall_
    show callspin_ at clspin
    with dissolve
    voice ""
    나 "“그럼 내일 같이 가보자. 좀 먼 곳이긴 한데, 내일 시간 괜찮아?”" 
    voice "voices/he3.ogg"
    현지 "“시간은 많아요. 그런데 여기가 어디예요?”"
    voice ""
    나 "“잠깐만 기다려, 위치를 보내 줄게.”" 
    play sound "soundeffects/pop.ogg"
    hide hyunjicall_
    hide callspin_
    show gayeonpastel at setposition
    with fastdissolve1
    "현지에게 어제 확인했던 폐전신국의 위치를 전송하고 대답을 기다리는 중, 옆에서 욕실 문이 열리는 소리가 들렸다. "
    "수건을 목에 두른 소녀는 내쪽으로 다가오더니 침대에 걸터 앉아 머리를 마저 말리기 시작했다. "
    "소녀는 전화 통화를 하고 있는 나를 유심히 바라보고 있었다. "
    play sound "soundeffects/pop.ogg"
    hide gayeonpastel
    show hyunjipastel at setposition
    with fastdissolve1
    voice "voices/he4.ogg"
    현지 "“에엣, 여긴 출입 금지 구역이잖아요.”" 
    hide hyunjipastel
    show policeline at policelineef
    with dissolve
    voice ""
    "곧이어 현지의 놀란 듯한 목소리가 들려왔다. "
    "현지 치고는 제법 반응이 크다고 해야겠지. "
    hide policeline with dissolve
    나 "“그렇긴 한데…….”"
    show onslide_ at slideef with dissolve 
    voice "voices/he5.ogg"
    현지 "“그런 곳을 들어갔던 거예요?”"
    voice ""
    나 "“우연히 들어가는 길을 찾은 것뿐이야. 그리고 딱히 위험한 곳도 아니고…….”" 
    hide onslide_
    show water at waterrepeat
    with dissolve
    voice "voices/he6.ogg"
    현지 "“그렇긴 하지만…… 알겠어요. 만나는 건 몇 시 쯤이면 될까요?”"
    voice ""
    나 "“아침 열 시 쯤, 그때 터미널 앞에서 만나자.”" 
    voice "voices/he7.ogg"
    현지 "“그럼 그때 봐요~”"
    hide water with dissolve
    voice ""
    "현지와의 짤막한 전화 통화를 끝낸 나는 옆에서 머리를 말리고 있던 소녀에게 말을 건넸다. "
    show bg27 with trans3
    stop music fadeout 3.0
    나 "“그런데, 정말 괜찮겠어?”" 
    show gi 9 at ch3 with chdissolve
    play music "sounds/bgm7.ogg" fadein 1.0
    voice "voices/ge59.ogg"
    소녀 "“네? 뭐가요?”"
    voice ""
    나 "“그거야 당연히…….”" 
    show gi 12 at ch3 with chdissolve
    voice "voices/ge60.ogg"
    소녀 "“아아, 죽음의 색 때문에 그러는 거죠?”" 
    show black at setposition with dissolve
    voice ""
    "정답이었다. "
    "걱정이 안 될 수가 없잖아. "
    "어쩌면 여태껏 본 죽음의 색과는 비교조차 되지 않을지도 모른다. "
    hide black
    hide gi
    show gi 12 at ch6
    with chdissolve
    voice "voices/ge61.ogg"
    소녀 "“괜찮아요. 잠깐인걸요.”" 
    hide gi with chdissolve
    voice ""
    "소녀는 수건을 내려놓으며, 자신은 아무래도 괜찮다는 투로 대답했다. "
    "그런 이야기를 들어도 속은 가시 박힌 듯 불편하긴 매한가지였다만, 본인이 괜찮다는데 내가 뭐라 말릴 수는 없는 노릇이었다. "
    show gi 12 at ch3 with chdissolve
    voice "voices/ge62.ogg"
    소녀 "“그런데 방금 통화했던 사람은 누구인가요?”"
    voice ""
    나 "“아, 전에 봤던 그 후배 여학생이야. 내일 같이 가자고 했어.”" 
    show red with fastdissolve1
    $ renpy.pause(0.6, hard=True)
    hide red
    show gi 11 at ch3
    with chdissolve
    voice "voices/ge63.ogg"
    소녀 "“으음…… 그때 이야기했던 그 기계 때문인가요?”" 
    show highpink with dissolve
    voice ""
    "살인 사건이 일어났던 현장을 확인하겠다고 했을 때도 별다른 표정 변화가 없던 소녀였지만, 이상하게도 현지의 이야기만 나오면 소녀의 얼굴엔 긴장한 티가 역력했다. "
    hide highpink
    show black at setposition
    with dissolve
    "난감한 표정을 짓고 있던 소녀는 어쩔 수 없다는 듯 고개를 끄덕였다. "
    show eye1_
    "문득 현지와 소녀의 첫만남이 머릿속을 스쳐 지나갔다. "
    "그때는 단순히 소녀가 현지의 눈동자에서 죽음의 색을 보았기 때문이라고 생각했었는데. "
    hide eye1_
    show eye2_
    with fastdissolve1
    $ renpy.pause(0.2, hard=True)
    hide eye2_
    show eye3_
    with fastdissolve1
    "위화감이 들었다. "
    $ renpy.pause(1, hard=True)
    hide eye3_
    hide black
    hide gi
    with dissolve
    나 "“…… 같이 가기 뭣하면 내일 안 따라 와도 괜찮―――”" 
    show gi 16 at ch3 with chdissolve
    voice "voices/ge64.ogg"
    소녀 "“아, 아니에요. 문제 없어요.”" 
    hide gi
    hide bg27
    with dissolve
    show bg3 at bgeffect1 behind lbox4
    show lbox4 at setposition
    with dissolve
    voice ""
    "소녀는 손사래를 치며 나름 배려라고 이야기를 꺼내려던 나를 말렸다. "
    "소녀의 새하얀 손이 내게 묻은 위화감을 지워내려는 듯 양옆으로 흔들렸다. "
    "물론 그런다고 역력했던 위화감이 지워지는 건 아니었지만. "
    hide bg3
    hide lbox4
    with dissolve
    $ renpy.pause(2.5, hard=True)
    show bg17 at bgeffect2 behind lbox4
    show lbox4 at setposition
    with dissolve
    "다음 날 터미널에 도착할 때까지도, 지워지지 않고 어렴풋이 남은 위화감이 나의 몸을 가볍게 짓누르고 있었다. "
    "터미널 한가운데에 걸려있는 전자 시계가 열 시를 가리키려는 찰나, 먼발치에서 가방을 멘 현지가 모습을 보였다. "
    "아마 가방 속에는 텔레이도스코프가 들어있는 거겠지. "
    show eyec1 at eyecl1
    show eyec2 at eyecl2
    "주변을 두리번거리며 터미널 쪽으로 걸어오는 현지를 향해, 나는 묻어있던 위화감을 털어내기라도 하려는 듯 평소보다 조금 큰 몸짓으로 팔을 흔들었다. "
    show walkingon at setposition
    show walking at walkingeffect behind walkingon
    with dissolve
    stop music fadeout 3.0
    나 "“여기야. 여기.”"

    "손을 흔드는 나를 발견한 현지는 빠른 총총걸음으로 횡단보도를 건너 내 앞에 도착했다. "
    "정확히 열 시가 되려는 순간이었다. "
    hide eyec1
    hide eycc2
    hide walking
    hide walkingon
    hide bg17
    with dissolve

    나 "“생각보다 일찍 도착했네.”" 

    show bg17
    show hyunjipastelalpha at setposition behind hy
    show hy 17 at ch6 behind lbox5
    show lbox5 at setposition
    with dissolve
    play music "sounds/bgm3.ogg" fadein 1.0
    voice "voices/he8.ogg"
    현지 "“저 시간 딱 맞춰서 도착했거든요?”"
    voice ""
    나 "“평소에 12시나 돼서야 일어난다길래, 늦을 줄 알았지.”" 
    play sound "soundeffects/pop.ogg"
    show hyunjipastel at setposition with fastdissolve1
    voice "voices/he9.ogg"
    현지 "“그럴 줄 알았으면 조금 늦게 나와도 괜찮을 뻔했네요.”" 
    play sound "soundeffects/pop.ogg"
    show foothy1 at setposition with fastdissolve1
    $ renpy.pause(0.25, hard=True)
    play sound "soundeffects/pop.ogg"
    show foothy2 at setposition with fastdissolve1
    $ renpy.pause(0.25, hard=True)
    play sound "soundeffects/pop.ogg"
    show foothy3 at setposition with fastdissolve1
    $ renpy.pause(0.25, hard=True)
    voice ""
    "현지는 약간 토라진 기색을 내비치고선 먼저 터미널 안으로 발걸음을 옮겼다. "
    

    "뭐지, 자신이 게으른 이미지로 보였던 게 조금 못마땅했던 것일까. "
    play sound "soundeffects/pop.ogg"
    hide hyunjipastel
    hide hyunjipastelalpha
    hide foothy1
    hide foothy2
    hide foothy3
    show hyblue
    with fastdissolve1
    "나는 한 발짝 앞서 가던 현지의 뒤를 따라가서는 그녀의 뺨에 차가운 커피용기를 갖다댔다. "
    hide hyblue
    show hy 8 at ch6 behind lbox5 with chdissolve
    $ renpy.pause(0.5, hard=True)
    show hy 10 at ch6 behind lbox5 with chdissolve
    voice "voices/he10.ogg"
    현지 "“앗, 갑자기 뭐예요.”"
    voice ""
    나 "“아이스 커피. 오는 길에 산 거야. 가면서 마시라고”." 
    show hy 1 at ch6 behind lbox5 with chdissolve
    voice "voices/he11.ogg"
    현지 "“저 카라멜 마끼아또 아니면 안 마시는데…… 어라, 카라멜 마끼아또네요.”" 
    show black at setposition
    hide lbox5
    hide hyunjipastelalpha
    with dissolve
    voice ""
    "여전히 얼굴에는 토라진 기색을 띠면서도, 내게서 순순히 커피를 건네 받는 현지였다. "
    "나는 어느새 자연스럽게 현지의 옆을 걷고 있었다. "
    hide black
    show hy 5 at ch3 behind lbox5
    with chdissolve
    voice "voices/he12.ogg"
    현지 "“그나저나, 깜짝 놀랐어요. 부탁한지 하루 만에 그런 곳을 찾을 거라고는 생각도 못했다고요.”"
    voice ""
    나 "“그건 나도 그래.”" 

    "뇌물 작전이 성공한 걸까. "
    "현지의 목소리는 방금 전보단 확실히 누그러져 있었다. "
    show lbox1 at setposition
    show topbar at bgeffect4 behind lbox1
    show nightsky at bgeffect1 behind topbar
    with dissolve
    voice "voices/he13.ogg"
    현지 "“그런데 그 비밀 통로라는 곳은 어떻게 찾은 거예요?”"
    voice ""
    나 "“곧 열차 도착하니까, 일단 들어가서 이야기―――”" 
    show white at setposition with fastdissolve1
    stop music fadeout 1.0
    "옆에서 갑작스레 나를 잡아당기는 듯한 느낌이 들었다. "
    show cef123 with fastdissolve1
    play music "sounds/bgm9.ogg" fadein 1.0
    "인형을 껴안듯, 나의 팔을 붙잡은 소녀. "
    "소녀의 숨소리가 떨리고 있었다. "
    show red at setposition with trans4
    voice "voices/ge65.ogg"
    소녀 "“…… 아, 신경…… 쓰지 마세요.”" 
    hide red with trans4
    voice ""
    "소녀는 한 박자 늦게 나의 시선을 의식하고선 애써 그렇게 말하긴 했지만, 목소리의 떨림까지 감출 수는 없었다. "
    "그리고 갑자기 그렇게 팔을 붙잡아 놓고는 신경 쓰지 말라니. "
    "소녀도 자신이 한 말이 어이없었는지, 미묘한 표정을 얼굴에 띠었다. "
    hide cef123
    hide lbox1
    hide topbar
    hide nightsky
    hide white
    hide hy
    show gi 11 at ch3
    with chdissolve
    나 "“정말 괜찮겠어?”"
    voice "voices/ge66.ogg"
    소녀 "“…… 바닥만 보고 걸으면 괜찮을 거예요.”" 
    show ef12 with dissolve
    voice ""
    "도대체 소녀는 현지에게서 무엇을 보는 건지, 감이 잡히지 않았다. "
    "현지는 자신의 눈에는 허공을 향해 말을 건네는 것처럼 보였을 나를 빤히 지켜보고 있었다. "
    "고개를 갸웃거리던 현지가 나의 옆구리를 쿡쿡 찔렀다. "
    hide gi
    hide ef12
    show hy 3 at ch3
    with chdissolve
    voice "voices/he14.ogg"
    현지 "“누구랑 이야기하는 거예요?”"
    voice ""
    나 "“누구겠어, 유령이지.”" 
    play sound "soundeffects/pop.ogg"
    show hyunjipastel at setposition with fastdissolve1
    $ renpy.pause(0.3, hard=True)
    hide hyunjipastel
    show hyunjipastelalpha at setposition behind hy
    show hy 6 at ch6 behind lbox5
    show lbox5 at setposition
    with fastdissolve1
    voice "voices/he15.ogg"
    현지 "“네에? 선배, 그럼 지금 그 유령이랑 같이 있던 거였어요?”"
    voice ""
    나 "“응.”" 
    voice "voices/he16.ogg"
    현지 "“유령이랑 같이 나온다는 이야기는 없었잖아요.”"
    voice ""
    나 "“그건 굳이 이야기 안 해도 될 줄 알았지.”" 
    show hy 17 at ch6 behind lbox5 with chdissolve
    voice "voices/he17.ogg"
    현지 "“흐음…….”" 
    voice ""
    "현지의 날카로운 눈빛이 나의 반대쪽 팔을 훑었다. "
    "현지의 눈동자가 반짝였다. "
    "아마 부자연스럽게 구겨져 있는 옷깃을 발견한 모양이었다. "
    play sound "soundeffects/pop.ogg"
    show hyunjipastel at setposition  with fastdissolve1
    $ renpy.pause(0.3, hard=True)
    hide hyunjipastel
    show hy 3 at ch6 behind lbox5
    with fastdissolve1
    voice "voices/he18.ogg"
    현지 "“어쨌거나, 지금 선배의 왼팔에는 유령이 찰싹 달라붙어 있다는 거죠?”"
    voice ""
    나 "“어…… 으응. 그렇긴 하지.”" 
    show hy 17 at ch6 behind lbox5 with chdissolve
    voice "voices/he19.ogg"
    현지 "“뭐예요, 안 친해질 거라면서 벌써 그렇게까지 친해진 거였어요?”"
    voice ""
    나 "“친해졌다고 해야 하나…….”" 
    
    "처음 만났던 날부터 손을 잡아서 그런가. "
    "그래서 그런 건지는 몰라도 소녀는 이상하리만치 나를 붙잡는 데만큼은 거리낌이 없는 것 같았다. "
    hide hyunjipastelalpha
    hide lbox5
    hide hy
    hide bg17
    with dissolve
    나 "“아, 이러다 열차 출발하겠어. 빨리 들어가자.”" 
    show cef232 with dissolve
    "이번엔 내가 먼저 터미널 안으로 발걸음을 옮겼다. "
    "열차에 탄 나는 재빨리 다른 가벼운 이야기로 대화의 화제를 옮겼다. "
    "대화의 주제는 개학하고 있을 학예제에 대한 것. "
    show cef233 with dissolve
    "기대된다며 투명한 미소를 짓는 현지의 얼굴이 유리창에 흐릿하게 비쳤다. "
    hide cef232
    "유리창 너머로는 유난히 맑게 개어있는 푸른색 하늘이 펼쳐져 있었다. "
    hide cef233 with dissolve
    "날씨와 오늘의 행운 사이에는 아무런 상관관계가 없다는 걸 알고는 있지만, 그래도 좋은 일만 연달아 일어날 것만 같다는 생각이 들 정도로 맑은 날씨였다. "
    stop music fadeout 3.0
    #$ renpy.free_memory()
    $ renpy.pause(2.5, hard=True)
    play music "sounds/bgm2.ogg" fadein 1.0
    "열차를 타고 도착한 F구역에서 아치교에 다다른 우리는 그때처럼 강변에 나있는 작은 도로를 따라 걸었다. "
    "한참 전부터 현지가 매고 있던 가방을 대신 들어 주고 있긴 했다만, 현지는 벌써 지친 기색이 역력해 보였다. "
    show lbox2 at setposition
    show bwef2 behind lbox2
    with dissolve
    "지난 번에도 머물렀던 벤치에 앉아 잠시 숨을 골랐다. "
    "다리를 콩콩 두드리고 있던 현지는 더위와 피곤함에 녹초가 된 듯 헤롱헤롱한 얼굴을 하고 있었다. "
    voice "voices/he20.ogg"
    현지 "“앞으로 얼마나 남았어요?”"
    voice ""
    나 "“한 10분 정도만 더 걸으면 돼.”"
    voice "voices/he21.ogg"
    현지 "“으으, 10분씩이나요?”"
    voice ""
    나 "“어…… 그 뒤에도 걸어야 하는데.”"
    voice "voices/he22.ogg"
    현지 "“너무 가혹한데요…….”" 
    hide bwef2
    show bwef5 at bwefef behind lbox2
    with dissolve
    voice ""
    "실내형 인간인 자신에겐 지금이 너무 가혹한 시간임을 피력하고자 하는 목소리였다. "
    "기지개를 켜며 하늘을 바라보는 현지. "
    hide bwef5
    show bwef3 behind lbox2
    with dissolve
    "현지는 꽤나 오랫동안 화창한 하늘을 바라보고선 벤치에서 폴짝 몸을 일으켰다. "
    hide bwef3
    show bwef1 behind lbox2
    with dissolve
    "몇 분 정도를 더 걸어 수원지에 도착해, 좁은 길목으로 접어들었다. "
    hide bwef1 
    hide lbox2
    with dissolve
    "소녀와 함께 고양이의 뒤를 밟았던 그 길목이었다. "
    show walkingon at setposition
    show walking at walkingeffect behind walkingon
    with dissolve
    play sound "soundeffects/walk1.ogg"
    voice "voices/he23.ogg"
    현지 "“정말 비밀 통로 같은 분위기네요.”" 
    voice ""
    "이미 주변에서 인기척 같은 건 전혀 느껴지지 않았다. "
    "그런 감상을 이야기하고는 몇 걸음 정도를 더 걸어, 눈 앞에 모습을 드러낸 구멍 뚫린 철조망을 차례차례 통과했다. "
    hide walking
    hide walkingon
    with dissolve
    $ renpy.pause(2.5, hard=True)
    show cef234 with dissolve
    "고작 철조망 하나를 넘었을 뿐인데, 주변에 흐르는 정적이 마치 시간이 완전히 멈춘 것 같다는 착각을 다시금 자아낸다. "
    "그리고 구름 한 점 없는 새파란 하늘은 그런 착각을 한층 고양시키고 있었다. "
    hide cef234 with dissolve
    $ renpy.pause(2.5, hard=True)
    show bg33 with dissolve
    "시가지 쪽으로 들어서자, 현지는 사람의 발길이 끊긴 폐도시를 신기하다는 눈빛으로 둘러보기 시작했다. "
    show hy 5 at ch3 with chdissolve
    voice "voices/he24.ogg"
    현지 "“와아.”" 
    voice ""
    "별다른 감상 없이, 짤막한 감탄사가 이를 대신했다. "
    hide hy
    hide bg33
    show walkingon at setposition
    show walking at walkingeffect behind walkingon
    with dissolve
    "우선은 텔레이도스코프를 설치할 폐전신국을 찾아 걸음을 옮겼다. "
    "하룻밤 머물렀던 마을 회관을 기점으로 모퉁이를 돌자 그날 밤 보았던 폐전신국이 모습을 보였다. "
    hide walkingon
    hide walking
    show bg23_1
    with dissolve
    "분명 밤에 이곳을 찾았을 땐 귀신이라도 튀어 나올 것 같은 음침함이 건물 주변을 감돌고 있었는데. "
    "어째서인지 한낮에 폐전신국을 바라보는 감상은 그저 오래된 건물 같다는 것뿐이었다. "
    hide bg23_1 with trans1
    play sound "soundeffects/door2.ogg"
    "옥상 문을 열자 이번에도 삐걱대는 소리가 우리를 맞이했다. "
    show white at setposition with dissolve
    "밤에 왔을 땐 몰랐는데, 다시 보니 낡은 경첩은 조금 불안하게 옥상문을 지탱하고 있는 것 같기도 했다. "
    hide white
    show cef235
    show hy 5 at ch6
    with dissolve
    나 "“어때, 안테나는 괜찮아 보여?”"
    voice "voices/he25.ogg"
    현지 "“생각했던 것보다 더 괜찮아 보여요.”" 
    hide white with dissolve
    voice ""
    "주변을 둘러본 현지가 가방에서 긴 케이블과 텔레이도스코프를 꺼내 내려놓으며 말했다. "
    show pipe1 at setposition with dissolve
    voice "voices/he26.ogg"
    현지 "“아, 그전에 발전기부터 켜야 하지 않을까요.”" 
    hide pipe1
    show pipe2 at setposition
    with dissolve
    voice ""
    나 "“그러고 보니 그렇네. 전력 공급이 끊어졌었지, 참.”" 
    hide pipe2
    show pipeonoff at setposition
    with dissolve
    voice "voices/he27.ogg"
    현지 "“이런 전신국에는 만일을 대비한 자가 발전기가 있을 테니, 그걸 켜면 될 거예요.”"
    voice ""
    나 "“그건 1층에 있으려나. 내가 내려갔다 오면 돼?”"
    voice "voices/he28.ogg"
    현지 "“같이 내려가요. 어차피 안테나가 송수신할 주파수 조정도 해야 하니까 전산실도 들러야 할 거예요.”" 
    hide pipeonoff with dissolve
    voice ""
    나 "“주파수 조정? 그런 것도 해야 했어?”" 
    show cef235
    show hy 5 at ch6
    with dissolve
    voice "voices/he29.ogg"
    현지 "“당연하죠. 이거 제법 섬세한 기계거든요.”" 
    show hy 3 at ch6 with chdissolve
    voice ""
    "현지는 쪼그려 앉아 텔레이도스코프를 툭툭 두드렸다. "
    "나는 학교 옥상에서 있었던 일을 떠올리며 현지에게 질문을 건넸다. "
    
    나 "“학교 옥상에서 시범 가동 했을 때는 그런 거 필요 없지 않았어?”" 
    show hy 5 at ch6 with chdissolve
    voice "voices/he30.ogg"
    현지 "“그땐 제가 미리 안테나 주파수를 조정해둬서 그랬던 거였죠.”"
    voice ""
    나 "“미리? 어떻게?”" 
    show hy 14 at ch6 with chdissolve
    voice "voices/he31.ogg"
    현지 "“학교는 보안이 허술한 편이잖아요~”" 
    show black at setposition with dissolve
    voice ""
    "케이블을 텔레이도스코프에 연결하던 현지는 그저 천진난만할 뿐인 미소를 지어 보였다. "
    hide black with dissolve
    voice "voices/he32.ogg"
    현지 "“훔치는 것도 아니고, 잠시 빌리는 거니까 나쁜 짓은 아니라고요.”"
    voice ""
    나 "“네가 생각하는 나쁜 짓의 기준이 궁금해지네.”" 
    show hy 1 at ch6 with chdissolve
    voice "voices/he33.ogg"
    현지 "“음…… 거짓말부터는 아슬아슬하게 아웃 아닐까요?”" 
    show hy 3 at ch6 with chdissolve
    voice ""
    나 "“특이한 기준이네.”" 
    show pipe2 with dissolve
    "그래도 나름의 기준이 있다는 것을 기특하게 생각해야 하는 건지. "
    "그러는 동안 현지는 텔레이도스코프에 케이블을 모두 연결한 모양이었다. "
    hide pipe2
    show hy 12 at ch6 with chdissolve
    voice "voices/he34.ogg"
    현지 "“그럼 이제 1층으로 내려가볼까요.”" 
    voice ""
    "기지개를 켜며 몸을 일으킨 현지가 아래층으로 앞장서서 발걸음을 옮겼다. "
    hide hy
    hide cef235
    with dissolve

    $ renpy.pause(2.5, hard=True)
    show cef236 with dissolve
    "콘크리트 재질의 계단에서는 퀘퀘한 먼지 냄새가 풀풀 날렸다. "
    "발을 한 걸음 한 걸음 내딛을 때마다 먼지가 일었다 가라앉았다를 반복했다. "
    "소녀의 발걸음이 지나간 곳에도 흔적처럼 먼지가 날려 있었다. "
    hide cef236 with dissolve
    show walkingon at setposition
    show walking at walkingeffect behind walkingon
    with fastdissolve1
    $ renpy.pause(1.5, hard=True)
    show hy 3 at ch6
    hide walking
    hide walkingon
    with fastdissolve1
    나 "“주파수 조종하는 건 시간이 얼마 정도 걸릴 것 같아?”" 
    hide hy
    show walkingon at setposition
    show walking at walkingeffect behind walkingon
    with fastdissolve1
    $ renpy.pause(1.5, hard=True)
    show hy 5 at ch6
    hide walking
    hide walkingon
    with fastdissolve1
    voice "voices/he35.ogg"
    현지 "“글쎄요. 적어도 두 시간 정도는 걸리지 않을까요?”" 
    hide hy
    show lightonoff
    with fastdissolve1
    voice ""
    나 "“그럼 그때 동안만 여기 혼자 있을 수 있어?”"
    voice "voices/he36.ogg"
    현지 "“괜찮긴 하지만, 그건 왜요?”" 
    hide lightonoff with dissolve
    voice ""
    "고개를 내 쪽으로 돌린 현지가 눈을 동그랗게 떴다. "

    나 "“어디 가봐야 할 데가 있어서.”" 
    show hy 1 at ch6 with chdissolve
    voice "voices/he37.ogg"
    현지 "“그때 이야기한 그건가 보네요. 심령 스팟이라고 해야 하나, 그런 거죠?”" 
    show hy 3 at ch6 with chdissolve
    voice ""
    나 "“뭐, 그렇지.”" 

    "이걸 심령 스팟이라고 부르기엔 어딘가 미묘함이 느껴지는 네이밍 센스였지만, 그렇다고 다른 마땅한 이름이 떠오르는 것도 아니긴 했다. "
    show hy 1 at ch6 with chdissolve
    "현지는 잠깐 무언가를 생각하는 듯 입술 근처로 손가락을 갖다대더니, 이내 내게 대답을 건넸다. "
    show hy 3 at ch6 with chdissolve
    voice "voices/he38.ogg"
    현지 "“음…… 알겠어요. 다 되면 옥상에서 기다리고 있을게요.”" 
    hide hy with dissolve
    voice ""
    "자가 발전기를 찾아 1층을 둘러보는 현지를 뒤로 하고, 나는 소녀와 함께 폐전신국 밖으로 걸음을 옮겼다. "
    "두 시간이라면 그리 긴 시간은 아니겠지만, 두 곳 정도를 둘러보고 오기엔 충분한 시간일 거라 생각했다. "
    stop music fadeout 3.0
    $ renpy.pause(3, hard=True)
    play music "sounds/bgm7.ogg" fadein 1.0
    show cef237 with dissolve
    "목적한 장소로 걸어가던 중, 나는 소녀에게 슬쩍 안부를 물었다. "

    나 "“어때, 이젠 좀 괜찮아?”" 
    show red
    show cef238 behind red
    with fastdissolve1
    $ renpy.pause(0.6, hard=True)
    hide cef237
    hide red
    with fastdissolve1
    voice "voices/ge67.ogg"
    소녀 "“조금은요.”" 
    voice ""
    "여태껏 아무 말도 않은 채 나의 곁에 붙어있기만 하던 소녀가 오랜만에 입을 열었다. "
    "가라앉은 목소리가 소녀의 상태를 말해주고 있었다. "
    show red
    show eye_ behind red
    with fastdissolve1
    $ renpy.pause(0.6, hard=True)
    hide cef238
    hide red
    with fastdissolve1
    play sound "soundeffects/walk1.ogg"
    "소녀는 현지의 눈동자로부터 무엇을 봤던 걸까. "
    "정말 눈동자에서 악마라도 본 건 아닐까 하는 생각이 들 정도였다. "
    hide eye_
    show cef239
    with dissolve
    "전신국에서 30여분 정도를 걸어 E구역 한 편에 위치한 골목길로 접어들었다. "
    "골목길 초입부터 드문드문 보이는 불에 그을린 흔적이 이곳이 우리가 찾고 있던 장소가 맞다는 것을 또렷이 알려주고 있었다. "
    stop sound fadeout 1.0
    hide cef239 with dissolve
    voice "voices/ge68.ogg"
    소녀 "“여기쯤인가 보네요.”" 

    "벽에 남은 회색 흉터를 훑어보며, 소녀는 슬슬 죽음의 색을 마주할 준비를 하는 것 같았다. "
    show bg36
    show gi 12 at ch3
    with dissolve
    나 "“그나저나, 불도 엄청 크게 냈네. 연쇄 살인에, 방화에…… 완전 악질이구만.”" 
    show gayeonpastelalpha at setposition behind gi
    show gi 9 at ch6 behind lbox5_
    show lbox5_ at setposition
    with chdissolve
    voice "voices/ge69.ogg"
    소녀 "“어쩌면 범인의 얼굴 정도는 알 수 있을지도 몰라요.”"
    voice ""
    나 "“우리가 그걸 안다고 해서 소용 있을 것 같진 않은데.”" 
    hide gi
    hide lbox5_
    hide gayeonpastelalpha
    hide bg36
    show cef90
    show cef89 behind cef90
    with dissolve
    "남들이 알지 못하는 비밀을 나 혼자 아는 것은 때때론 묘한 고양감을 불러 일으키기도 하지만, 때로는 답답함을 잔뜩 선물하기도 하는 법이다. "
    "벽에 난 흉터가 점점 진해지고 있었다. "
    "몇 걸음 정도를 더 걸었을까. "
    hide cef90 with dissolve
    "걸음을 멈춘 소녀가 그 자리에서 가만히 반대편의 벽을 응시했다. "
    "무참히 불에 그을린 흔적만이 남아있는 벽이었지만, 소녀는 마치 그곳에 무언가가 그려져있기라도 한 듯 벽에서 시선을 떼지 않고 있었다. "
    "분명 그곳에 죽음의 색이 남아있던 거겠지. "
    stop music fadeout 0.1
    show cef88 with dissolve
    $ renpy.pause(0.6, hard=True)
    hide cef88
    hide cef89
    voice "voices/ge70.ogg"
    소녀 "“우읍―――”"  
    show cef91 with dissolve
    voice ""
    "갑작스레 한 손으로 입가를 움켜쥐는 소녀. "
    "소녀는 균형감각을 잃은 듯 좌우로 몸을 비틀거리더니, 다리가 풀리기라도 한 건지 그대로 바닥에 주저앉아버리고 말았다. "
    hide cef91
    show cef31
    with fastdissolve1
    나 "“괜찮아?”" 
    hide cef31
    show cef240
    with dissolve
    play music "sounds/bgm7.ogg" fadein 1.0
    "소녀는 고개를 들어 곁으로 다가온 나와 눈을 마주쳤다. "
    "생기를 잃은 소녀의 눈동자가 초점을 잡지 못하고 허공과 나 사이를 애매하게 관통하고 있는 듯했다. "
    hide cef240
    show cef241
    with fastdissolve1
    "소녀의 어깨가 지금이 한겨울이라도 된 것처럼 덜덜 떨리고 있었다. "
    "소녀는 고개를 떨구고는 몇 번이고 헛구역질을 해댔다. "
    "마치 방금 보았던 것들을 모두 토해내려는 것처럼 말이다. "
    hide cef241 with dissolve
    $ renpy.pause(2.6, hard=True)
    show cef242 with dissolve
    나 "“…….”"
    hide cef242
    show cef243
    with dissolve
    "얼마 정도가 지나, 겨우겨우 정신을 차린 소녀가 힘겹게 고개를 들었다. "
    "소녀의 눈동자가 다시금 불길에 그을린 빈 벽을 향했다. "
    "공허한 정적 위를 덧칠한 건 다름 아닌 어지러울 정도의 혼란스러움이었다. "
    hide cef243
    show cef242
    with fastdissolve1
    "처음이었다. "
    "소녀가 이런 반응을 보인 적은. "
    hide cef242
    show red
    with fastdissolve1
    voice "voices/ge71.ogg"
    소녀 "“…… 저, 다리가 풀렸나봐요. 일으켜 줄 수 있을까요.”"
    voice ""
    나 "“아, 으응.”" 
    hide red
    show cef242
    with fastdissolve1
    "소녀는 다리가 풀렸다는 이야기를 애써 태연한 척 하고 있었지만, 목소리가 떨리는 것까지는 감출 수 없었다. "
    "나의 손을 잡고서야 어렵사리 몸을 일으킨 소녀가 숨을 가다듬었다. "
    hide cef242
    show red
    with fastdissolve1
    나 "“어떻게 된 거야?”" 
    hide red
    show cef241
    with fastdissolve1
    voice "voices/ge72.ogg"
    소녀 "“고통스러운 색이었어요. 설명하기 힘들 정도로요.”" 
    voice ""
    "천천히, 눈을 두어 번 정도 깜빡인 소녀가 내게 물었다. "
    hide cef241
    show cef242
    with fastdissolve1
    voice "voices/ge73.ogg"
    소녀 "“…… 혹시 죽기 직전의 순간을 한 번이라도 상상해본 적 있나요?”"
    voice ""
    나 "“음…… 글쎄. 죽고 난 뒤라면 한 번쯤은 생각해봤을 법도 한데, 죽기 직전의 순간은…….”" 
    hide cef242
    show whitecover1 at cafeef2 behind whitecover2
    show whitecover2 at cafeef3
    with dissolve
    voice "voices/ge74.ogg"
    소녀 "“아마 인간의 뇌는 무의식적으로 그런 생각을 거부하는 걸지도 몰라요.”" 
    voice ""
    나 "“너는 잘도 그런 생각도 못할 장면을 매번 본 거네.”" 
    hide whitecover2
    hide whitecover1
    show white at setposition
    with trans2_
    "소녀는 잠깐 말이 없었다. "
    "무언가 말을 하려다 말고 혀가 꼬여 미처 말을 꺼내지 못한 것 같기도 했다. "
    "소녀는 잠시 숨을 고르고는 이야기를 이어갔다. "
    hide white
    show peske1
    with dissolve
    voice "voices/ge75_1.ogg"
    소녀 "“제가 봤던 사람들 모두 죽음 앞에선 반응이 한결같았어요.”"
    voice "voices/ge75_2.ogg"
    소녀 "“스스로 옥상에서 몸을 던졌던 사람도, 불길 속에서 타인을 구하려다 목숨을 잃은 사람도, 아무리 죽음을 각오한 사람이라도 막상 죽음이 코앞에 닥치면 죽는다는 공포에 어쩔 줄 몰라 했거든요.”" 
    voice ""
    나 "“그렇겠지.”" 
    hide peske1 with dissolve
    voice "voices/ge76.ogg"
    소녀 "“근데 신기한 건, 그 공포가 너무 압도적인 감정이라 그런지 죽음의 순간에 느껴지는 다른 감각들을 모두 상쇄해버린다는 거예요. 고통도, 분노도, 증오도, 원망도, 슬픔도.”"
    show cef244 with trans2_
    voice ""
    나 "“엄청 독한 마취제같은 건가.”" 
    voice "voices/ge77.ogg"
    소녀 "“네, 그런 거죠. 그런데 방금은 아니었어요.”" 
    voice ""
    "그런 이야기를 들어본 적이 있는 것 같았다. "
    "사람은 일정 선의 고통을 받을 때까지 살려 달라는 말을 하지만, 그 선을 넘어가게 되는 순간 죽여 달라는 말을 한다고. "
    hide cef244
    show cef241
    with dissolve
    voice "voices/ge78_1.ogg"
    소녀 "“그 여학생은 불길 속에서 죽어가는 순간에, 지금 죽을 수 있어서 다행이라고 생각했어요.”"
    voice "voices/ge78_2.ogg"
    소녀 "“그리고 공포라는 감정을 느낄 새도 없이 죽음을 받아들인 거예요. 마취도 받지 않은 채 그대로 수술을 시작하는 것처럼요.”" 
    voice ""
    나 "“그렇구나.”" 
    hide cef241
    show cef242
    with dissolve
    "완곡한 표현으로 이루어진 설명이었지만, 무슨 말을 하려는 건지는 분명히 알 수 있었다. "
    hide cef242
    show peske2
    with dissolve
    나 "“혹시 범인의 얼굴도 보였어?”"
    voice "voices/ge79_1.ogg"
    소녀 "“흐릿했지만 보이긴 했어요.”"
    voice ""
    나 "“그래…….”"
    voice "voices/ge79_2.ogg"
    소녀 "“키 큰 남자였어요. 30대 정도로 보이는. 왼쪽 눈에 흉터가 있었고요. 그리고…….”" 
    hide peske2
    show red
    with fastdissolve1
    voice ""
    "뭔가 말을 꺼내려던 소녀는 그대로 목소리를 삼켰다. "
    voice "voices/ge80.ogg"
    소녀 "“…… 나머지 한 곳은 어디죠?”"
    voice ""
    나 "“여기서 가까워. 걸어서 10분이면 갈 거야.”"
    voice "voices/ge81.ogg"
    소녀 "“어서 다음 장소로 가요.”" 
    hide red
    show cef246
    with dissolve
    voice ""
    "소녀는 평소답지 않게 나를 재촉하고 있었다. "
    "다음 장소를 소녀와 함께 가도 괜찮을지 고민할 새도 없이, 나는 소녀를 따라 걸음을 옮겼다. "
    "하지만 아까 풀려버렸던 다리가 마음대로 움직이지 않는지, 소녀는 잠깐 균형을 잃고선 몸을 휘청였다. "
    hide cef246
    show mepastel at setposition
    with fastdissolve1
    나 "“부축해 줄까?”" 
    hide mepastel
    show gayeonpastel at setposition
    with fastdissolve1
    voice "voices/ge82.ogg"
    소녀 "“…… 괜찮아요.”" 
    hide gayeonpastel with dissolve
    voice ""
    "소녀는 한 걸음 뒤떨어진 거리에서 나를 뒤따라왔다. "
    stop music fadeout 3.0
    $ renpy.pause(3, hard=True)
    play music "sounds/bgm7.ogg" fadein 1.0
    show walkingon at setposition
    show walking at walkingeffect behind walkingon
    with dissolve
    "목적지로 향하며, 나는 이따금씩 뒤를 힐긋힐긋 바라보았다. "
    "살아있었다면 식은땀을 잔뜩 흘렸을 것만 같은 표정을 한 채, 소녀는 나의 뒤를 조용히 따라오고 있었다. "
    show red behind walking with dissolve
    "입가에 손을 갖다댄 채, 입술을 불안한 듯 씹어대는 소녀. "
    hide red
    hide walking
    hide walkingon
    show cef246
    with dissolve
    "저러다 피가 나는 건 아닐까 하는 생각이 들 정도로, 소녀는 입술을 세게 깨물었다. "
    "세 블록 정도를 가로질러, 이번에도 좁다란 골목길로 접어들었다. "
    hide cef246 with dissolve
    "역시나 불길에 데인 흐릿한 상처가 음산한 기운을 풍기며 나와 소녀를 현장으로 안내했다. "
    stop music fadeout 3.0
    $ renpy.pause(3, hard=True)


    "골목길을 걸었다. "
    "포장이 벗겨진 길을 걷는 소리만이 조용히 울려 퍼졌다. "
    "내가 걸음을 멈춘 건 뒤에서 들려오던 발걸음소리가 끊어졌을 때였다. "
    $ renpy.pause(2.6, hard=True)
    show cef247 with dissolve
    "뒤를 돌아본 곳에서, 소녀가 가만히 서 있었다. "
    play music "sounds/bgm8.ogg" fadein 1.0
    hide cef247
    show red_
    with fastdissolve1
    나 "“…….”"
    hide red_
    show cef247
    with fastdissolve1

    "입술을 질끈 깨문 소녀의 얼굴에서, 나는 처음 보는 동요와 혼란을 느꼈다. "
    "소녀가 느끼는 감정 중 극히 일부분만이 내게 전이되었다 하더라도, 나의 모든 감각이 그 감정의 조각들에게 압도되는 듯했다. "
    "소녀에게 가까이 다가가는 그 순간이 너무나도 길게 느껴졌다. "
    voice "voices/ge83.ogg"
    소녀 "“…… 연쇄 살인범이라고 했었나요.”" 
    show cef246
    hide cef247
    with fastdissolve1
    voice ""
    "한 걸음. "
    show cef247
    hide cef246
    with fastdissolve1
    voice "voices/ge84.ogg"
    소녀 "“두 명을 죽였다고 했었죠.”" 

    show cef246
    hide cef247
    with fastdissolve1
    voice ""
    "그리고 두 걸음. "
    show cef247
    hide cef246
    with fastdissolve1
    voice "voices/ge85.ogg"
    소녀 "“만약 지금 눈앞에 있는 존재가 실은 사람을 죽인 살인자라고 한다면, 어떡할 건가요?”" 
    show cef246
    hide cef247
    with fastdissolve1
    voice ""
    "마지막 걸음을 내딛으려다 말고, 나는 가만히 숨을 멈췄다. "
    show cef247
    hide cef246
    with fastdissolve1
    voice "voices/ge86.ogg"
    소녀 "“기억났어요. 저, 사람을 죽인 것 같아요.”" 
    voice ""
    "잠시 호흡할 생각이 들지 않았다. "
    "생각이 멈췄다. "
    "시간이 흘러가는 것을 잊은 듯했다. "
    "비유적인 표현이 아니라, 정말 시간이 멈춘 것 같았다. "
    voice "voices/ge87.ogg"
    소녀 "“그것도 두 명, 아니, 어쩌면 세 명일지도요.”" 
    voice ""
    "갑자기 소녀는 내게 무슨 이야기를 하고 싶은 걸까? "
    "아까 전의 완곡한 이야기도 충분히 이해하고 남았던 나의 사고회로가, 이번엔 그런 직설적인 이야기를 전혀 이해하지 못하고 삐걱대고 있었다. "
    hide cef247
    show red_
    with trans2
    voice "voices/ge88.ogg"
    소녀 "“전 살인자였어요.”"
    voice ""
    나 "“갑자기 그게 무슨 소리야.”" 
    hide red_
    show cef248
    with trans2
    voice "voices/ge89.ogg"
    소녀 "“모르겠어요. 아무것도…… 그렇지만, 남아있는걸요. 누군가를 죽였다라는 감각이, 또렷하게요.”"
    voice ""
    나 "“잠깐만. 갑자기 그렇다고 해도…….”"
    voice "voices/ge90.ogg"
    소녀 "“맞아요. 그래서 이렇게 감정이 메말랐던 걸까요? 누군가가 죽어가는 모습을 보고도 아무런 내색도 하지 않았던 걸까요? 이상해요. 여태껏 있었던 모든 일들이…….”" 
    hide cef248
    show black at setposition
    with trans2
    voice ""
    "충분히 부정할 수 있었다. "
    "감정이 메말랐던 것도 아니고, 죽어가는 모습을 보고도 아무렇지 않았다는 것도 거짓말이다. "
    "하지만 소녀는 지금, 자신의 모든 기억이 오로지 누군가를 죽였다는 기억에 의해 부정당하고 있는 것이다. "
    "새하얀 물이 한 방울의 잉크에 의해 물들여지듯 말이다. "
    "다만, 그 새까만 잉크의 농도가 너무 짙어 보이는 것은, 어쩔 수 없는 것이겠지만. "
    hide black
    show cef248
    with trans2
    나 "“조금만 진정하고 생각해 보면―――”" 
    hide cef248
    show cef246
    with fastdissolve1
    voice "voices/ge91.ogg"
    소녀 "“그러면요?”" 
    hide cef246 with dissolve
    voice ""
    나 "“그러면…….”" 
    show redball with slowdissolve1
    voice "voices/ge92.ogg"
    소녀 "“저, 가끔 악몽을 꿨어요.”"
    voice "voices/ge93.ogg"
    소녀 "“붉은색으로 물든 이상한 곳에 서 있는 꿈을요.”"
    voice ""
    나 "“…….”"
    voice "voices/ge94.ogg"
    소녀 "“괴물같아 보였어요. 제 모습이요. 아니, 정말 괴물이었어요. 살의에 물든 괴물.”" 
    hide redball
    show cef250
    with dissolve
    voice ""
    "괴로운 얼굴을 하며 꾸었던 악몽이, 그런 내용이었던 거였구나. "
    voice "voices/ge95.ogg"
    소녀 "“꿈이 아니었어요. 그게 진짜 제 모습―――”" 
    hide cef250
    show cef246
    with fastdissolve1
    voice ""
    "혐오감에 가득찬 소녀의 목소리가 덜덜 떨렸다. "
    hide cef246 with slowdissolve1
    $ renpy.pause(2.6, hard=True)
    show white at setposition
    show gayeon_black at ch3
    with slowdissolve1
    voice "voices/ge96.ogg"
    소녀 "“진짜 제 모습은 뭐였을까요?”" 
    show chain1
    with dissolve
    voice ""
    나 "“진짜 네 모습이라니, 지금 네 모습이 진짜 네 모습이잖아?”"
    hide gayeon_black
    hide chain1
    show gayeon_midred at ch3
    show chain1_1
    with dissolve
    voice "voices/ge97.ogg"
    소녀 "“하지만, 아무것도 기억나지 않는 걸요. 제가 어떤 모습이었는지도, 제가 어떤 성격이었는지도, 제가 누구였는지도. 어쩌면 저는 이런 성격을 연기하고 있었던 건지도 몰라요.”"
    hide chain1_1
    show chain2
    with dissolve
    voice ""
    나 "“그렇지만 그건…….”" 
    hide chain2
    show chain3
    with dissolve
    voice "voices/ge98.ogg"
    소녀 "“저, 살인자가 아직 잡히지 않았다고 했었죠?”"
    voice ""
    "고개를 끄덕였지만, 소녀가 무슨 말을 하고 싶은 건지는 알 수 없었다. "
    hide chain3
    hide gayeon_black
    hide white
    hide gayeon_midred
    with dissolve
    show cef251 with dissolve
    voice "voices/ge99.ogg"
    소녀 "“만약 그 연쇄 살인범이 이곳 어딘가에 숨어있다 죽어버려서 찾지 못하게 된 거라면, 제가 그 연쇄 살인범이었던 건 아닐까요?”"
    hide cef251
    show red_
    with slowdissolve1
    voice ""
    나 "“하지만 네가 말했잖아. 그 연쇄 살인범은 30대 정도로 보이는 남자였다고.”" 
    hide red_
    show cef248
    with dissolve
    voice "voices/ge100_1.ogg"
    소녀 "“어쩌면 살아있었을 때의 저는 이런 모습이 아니었을지도 모르잖아요? 제가 학생이었다는 것도, 여자였다는 것도, 아무것도 기억나지 않아요.”"
    voice "voices/ge100_2.ogg"
    소녀 "“저는 제가 죽인 사람들 중 한 명의 모습을 하고 이곳을 떠돌아다니는 거예요. 영원히 타인의 죽음을 먹으며, 죄책감 속에서 살아가야 하는 벌을 받은 거라고요.”" 
    voice ""
    나 "“…… 일단 돌아가서 조금 숨을 가라앉히고 생각해보자. 차분하게 생각해봐야 할 것 같아.”" 
    hide cef248
    show cef251
    with fastdissolve1
    voice "voices/ge101.ogg"
    소녀 "“그치만―――”" 
    hide cef251 with dissolve
    voice ""
    "차분히 호흡하며 머릿속을 비워갔다. "
    show thinksyo1 at ballef1_
    show thinksyo1_1 at ballef2_
    with dissolve
    "눈앞의 여학생이 연쇄 살인범이라니, 있을 수 없는 일이다. "
    hide thinksyo1
    hide thinksyo1_1
    show white at setposition
    with slowdissolve1
    "손을 뻗어 소녀의 이마에 손을 갖다댔다. "
    hide white
    show cef252
    with slowdissolve1
    나 "“단도직입적으로 말하자면, 넌 그 연쇄 살인범일 수 없어.”"
    voice "voices/ge102.ogg"
    소녀 "“어떻게 그렇게 간단히 이야기할 수 있는 거죠?”"
    voice ""
    나 "“네 입으로 말했으니까. 너의 곁엔 네 또래 나이 정도의 남학생이 있었다고.”"

    "어째서였을까. "
    "그 순간 만큼은 맞닿은 소녀의 피부가 뜨겁게, 뜨겁게 느껴졌다. "
    "나의 모든 온기가 소녀에게 빨려들어가듯, 나는 차가움을 유지하고 있었다. "

    나 "“지금은 방금 봤던 죽음의 색에 다른 기억들이 모조리 압도당한 것뿐이야. 그러니까, 돌아가서 이야기하는 걸로 하자.”" 
    hide cef252 with dissolve
    "소녀의 이마에서 손을 떼었다. "
    "소녀는 고개를 떨구었다. "
    show cef253 with dissolve
    voice "voices/ge103.ogg"
    소녀 "“그렇지만, 제가 사람을 죽였다는 건 변함 없는 사실이에요.”"
    voice ""
    나 "“어떻게 단정지을 수 있는 거야?”"
    voice "voices/ge104.ogg"
    소녀 "“아까도 말했듯이, '죽였다'라는 감각이 느껴져요.”"
    voice ""
    나 "“누구를 죽였는지도 기억하는 거야?”" 
    hide cef253 with dissolve
    voice "voices/ge105.ogg"
    소녀 "“아뇨…… 그건 아니에요.”"
    voice ""
    나 "“…… 알겠어.”" 
    show cef252 with dissolve
    voice "voices/ge106.ogg"
    소녀 "“지금 그 표정…… 믿지 못하겠다는 거죠?”"
    voice ""
    나 "“그래.”" 

    "지금 내 눈앞의 존재가 유령이라는 사실보다, 사람을 죽였다는 사실이 더욱 비현실적으로 느껴졌다. "
    "이렇게 여린 소녀가 사람을 죽였다니. "
    "그것도 한 명이 아닌, 여러명을……. "
    "상상 속에서도 그려지기 어려운 일이었다. "
    hide cef252
    show white at setposition
    with slowdissolve1
    나 "“일단 돌아가자.”" 
    hide white with dissolve
    "현지가 기다리고 있는 곳으로 천천히 발걸음을 돌렸다. "
    "그렇지만 소녀가 나를 뒤따라오는 소리가 전혀 들리지 않았다. "
    "나는 발걸음을 멈추고, 뒤를 돌아보았다. "
    hide white
    show lbox2 at setposition
    show skylong at skylongef behind lbox2
    with dissolve
    "나에게서 등을 진 채, 멍하니 하늘을 바라보는 소녀. "
    "나는 소녀에게 다가가서는, 그녀의 손을 붙잡았다. "

    소녀 "“…….”" 

    "여전히 소녀의 손에서는 희미한 온기가 느껴졌다. "
    "소녀 역시 나의 손에서 느껴지는 한기에, 당혹스러운 기색을 감추지 못하는 듯했다. "

    나 "“시간을 줘. 찾을 테니까. 네가 그렇게 이야기했던 따뜻한 사람도, 네가 왜 그런 기억을 갖고 있는지도.”"
    voice "voices/ge107.ogg"
    소녀 "“살인귀에게 그렇게까지 신경 쓸 필요 없어요.”"
    voice ""
    나 "“있어.”" 
    stop music fadeout 3.0
    hide skylong
    hide lbox2
    show walkingon at setposition
    show walking at walkingeffect behind walkingon
    with dissolve
    "짤막한 대답만을 건넨 채, 소녀의 손을 이끌고선 왔던 길을 되돌아가기 시작했다. "
    "다행이라고 해야 하는지, 소녀의 손에서 느껴지던 열기는 조금씩 잦아들고 있었다. "
    "얼마 정도를 한 마디도 않고 침묵 속에서 걸었다. "
    hide walkingon
    hide walking
    with dissolve
    "얼마 정도의 시간이 흘렀는지, 얼마 정도를 걸었는지도 알 수 없었다. "
    "그런 종류의 사고가 머릿속에 들어갈 틈이 없었던 건지도 모르겠다. "
    "그리고 폐전신국 부근에서, 소녀가 갑작스레 입을 열었다. "
    show red_ with dissolve
    voice "voices/ge108.ogg"
    소녀 "“저…… 갑자기 생각난 게 있어요.”" 
    voice ""
    "우물쭈물하며, 소녀가 떨리는 목소리로 말을 이었다. "
    hide red_
    show cef6
    with dissolve
    voice "voices/ge109.ogg"
    소녀 "“아깐 미처 기억 못 했는데, 방금 봤던 그 죽음의 색 말이에요. 처음 본 게 아니었어요.”" 
    hide cef6
    show lbox2 at setposition
    show bg24 behind lbox2
    with dissolve
    voice ""
    나 "“정말? 어디서 봤었어?”" 
    hide lbox2
    hide bg24
    show cef254
    with dissolve
    voice "voices/ge110.ogg"
    소녀 "“옆에 있던 그 사람에게서요.”"
    voice ""
    나 "“……?”"
    voice "voices/ge111.ogg"
    소녀 "“비슷한 색이었어요. 똑바로 본 적은 없지만, 다시 생각해보니까…….”" 
    hide cef254
    show red_
    with dissolve
    voice ""
    나 "“…………?”" 
    hide red_
    show cef255
    with dissolve
    "제 온도를 되찾아가고 있던 온몸이 갑자기 싸늘하게 변했다. "
    "이번에도 주변이 멈춘 것 같은 기분이었다. "
    "다만, 한 가지. "
    "시간은 확실하게 흘러가고 있는 것 같았다. "
    "나의 사고와 행동을 재촉하는 것처럼 말이다. "
    hide cef255
    show red_
    with dissolve
    나 "“나는 왜 이곳을 안전하다고 생각했던 거지?”"
    voice "voices/ge112.ogg"
    소녀 "“사람이 없으니까…… 그러지 않았었나요?”" 

    show black at underblack
    $ renpy.pause(2.6, hard=True)
    hide red_
    voice ""
    나 "“그건 아직 붙잡히지 않은 연쇄 살인범도 마찬가지 아니었을까?”" 

    "나는 붙잡고 있던 소녀의 손을 스르륵 놓았다. "

    나 "“잠깐, 여기서 기다려 줘.”" 

    "머릿속을 가득 메운 불안감과 함께, 나는 무작정 폐전신국 쪽을 향해 뛰었다. "

    $ renpy.pause(2.6, hard=True)
    show lbox4 at setposition
    show fastrepeat behind lbox4
    with dissolve
    play music "sounds/bgm9.ogg" fadein 1.0
    play sound "soundeffects/run6.ogg"
    "도대체 왜 그 생각을 못했던 거지? "
    "괜히 이런 곳에 들어온 거였나? "
    "만약 정말로 그 살인범과 조우한다면, 어떻게 해야 하는 거지? "
    "온갖 생각들이 꼬리에 꼬리를 물고 늘어졌지만, 일단은 무작정 뛰었다. "
    "늦는다는 것보다 더한 최악의 결과는 없을 테니까. "
    stop sound fadeout 1.0
    hide lbox4
    hide fastrepeat
    with dissolve
    $ renpy.pause(2.6, hard=True)
    show cef256 with dissolve
    play sound "soundeffects/run6.ogg"
    voice "voices/he39.ogg"
    현지 "“선배――― 선배―――!”" 
    voice ""
    "전신국 가까이에서, 나는 옥상 위에서 들려오는 현지의 외침을 들을 수 있었다. "
    "다행히 늦지는 않은 걸까? "
    "그런 생각과 함께 전신국으로 뛰어가는데, 현지의 목소리가 다시금 들려왔다. "
    "난간에 기대어 아래를 바라보고 있던 현지의 목소리에는 전에 없던 다급함이 잔뜩 묻어있었다. "
    stop sound fadeout 1.0
    hide cef256 with dissolve
    voice "voices/he40.ogg"
    현지 "“선배, 아래층에서 갑자기 사람이 쫓아와서―――”" 
    voice ""
    "다행이라는 생각이 모조리 다른 감각으로 뒤바뀌는 순간이었다. "
    show red with dissolve
    나 "“그 사람, 뉴스에 나온 연쇄 살인범이야!”"
    voice "voices/he41.ogg"
    현지 "“연쇄…… 살인범이요?”" 
    play sound "soundeffects/iron.ogg"
    hide red
    show lbox4 at setposition
    show fastrepeat behind lbox4
    with dissolve
    voice ""
    "그 순간, 쾅 하는 소리와 함께 현지의 비명소리가 들려왔다. "
    "아슬아슬하게 버티고 있던 옥상 문의 경첩이 그만 충격을 버티지 못하고 으스러진 것 같았다. "
    "나는 여전히 전신국 쪽으로 뛰어가며, 현지에게 소리쳤다. "
    hide lbox4
    hide fastrepeat
    show cef256
    with dissolve
    play sound "soundeffects/run6.ogg"
    나 "“뛰어내려!”"
    voice "voices/he42.ogg"
    현지 "“네에?!”" 
    hide cef256
    show cef257
    with dissolve
    voice ""
    나 "“받아 줄 테니까, 뛰어 내리라고!”" 
    hide cef257
    show cef258
    with dissolve
    voice "voices/he43.ogg"
    현지 "“하지만 여긴 4층인데―――”" 
    voice ""
    "내가 무슨 말을 하고 있는 건지도, 옥상에서 현지가 내게 무슨 말을 하고 있는 건지도 알 수 없었다. "
    hide cef258
    show cef257
    with dissolve
    "이러지도, 저러지도 못한 채. "
    "현지는 옥상에서 나와 연쇄 살인범을 번갈아가며 바라보고 있었다. "
    hide cef257 with dissolve
    나 "“받아 준다니까?!”" 
    현지 "“―――”" 
    stop sound fadeout 1.0
    "정말 다급하게 소리쳤던 것 같다. "
    show lbox4 at setposition
    show fastrepeat behind lbox4
    with dissolve
    현지 "“――――――”"

    "타이밍이 맞기를 바라는 수밖에 없었다. "
    show white at setposition
    hide lbox4
    hide fastrepeat
    with slowdissolve1
    "떨어지는 현지를 향해 몸을 던졌다. "
    play sound "soundeffects/sliding2.ogg"
    hide white with fastdissolve1
    "눈앞이 깜깜해졌다. "
    $ renpy.pause(3, hard=True)
    show cef259 with dissolve
    "그 뒤의 이야기는, 단 몇 초 사이에 벌어진 일이다. "
    "4층 정도의 높이에서 떨어진 물체의 순간 속력이 대략 초속 300킬로미터 정도라는 걸, 누군가로부터 들어본 적이 있었는데. "
    stop music fadeout 3.0
    hide cef259
    show cef260
    with slowdissolve1
    "지금 같은 상황에서 도움 되는 정보는 아니구나, 하고 자조 섞인 생각을 안 할 수가 없었다. "
    "사실 현지가 옥상에서 떨어지고 난 뒤부터, 내가 어렴풋이 정신을 차린 사이에 무슨 일이 있었던 건지는 기억이 잘 나지 않는다. "

    hide cef260 with dissolve
    $ renpy.pause(2.6, hard=True)
    show cef261 with dissolve
    play music "sounds/bgm10.ogg" fadein 1.0
    현지 "“―――――――――”" 

    "띄엄띄엄 기억나는 건 눈을 떴을 때는 건물 외벽에 너무 세게 부딪혔던 건지 몸이 움직이지 않았다는 것. "
    voice "voices/he44.ogg"
    현지 "“선배――――――”" 
    voice ""
    "그리고 내 앞에서 어쩔 줄 몰라 하는 현지가 서 있었다는 것. "
    voice "voices/he45.ogg"
    현지 "“선배, 정신이 들어요?”" 
    voice ""
    "아직 죽을 때는 되지 않았는지 무섭다기보다는 아프다는 생각이 계속 들었다는 것. "

    voice "voices/he46.ogg"
    현지 "“죄송해요, 저 때문에…….”" 
    voice ""
    "움직일 수 있는 현지를 보며, 정말로 다행이라는 생각이 들었다. "
    "내가 눈을 뜬 것을 확인한 현지가 나를 일으키려 하고 있었다. "
    "나도 몸을 움직여 보려 했지만, 내 몸은 전혀 움직일 생각을 않고 있었다. "
    "마치 내 몸이 아닌 것만 같은 기분이 들었다. "
    "아, 원래 내 몸이 아니긴 했지만. "

    나 "“도망가.”"
    voice "voices/he47.ogg"
    현지 "“안 돼요. 위에 사람이…….”"
    voice ""
    나 "“그러니까.”" 
    hide cef261
    show cef262
    with dissolve
    voice "voices/he48.ogg"
    현지 "“…… 죄송해요, 저 때문에…… 저 때문에…….”"
    voice ""
    나 "“…… 네 탓이 어딨어. 빨리 경찰에 신고라도…….”" 
    hide cef262 with dissolve
    "그러고 보니 통화권 이탈 지역이었나. "

    voice "voices/he49.ogg"
    현지 "“아니에요. 전부―――”" 
    voice ""
    "아스라이 정신이 멀어지려 하고 있었다. "
    "그 뒤로 현지가 무슨 말을 한 건지는 기억도 나지 않고, 들리지도 않았던 것 같다. "
    show cef263 with dissolve
    "결국 현지는 내 시야에서 사라지긴 했던 것 같다. "
    "나도 현지가 시야에서 사라지고 나서야 힘겹게 숨을 내뱉으며 눈을 잠시 감을 수 있었으니까. "
    hide cef263 with dissolve
    나 "“………….”" 
    show whiteball with dissolve
    "얼마 정도가 지났을까. "
    "나의 눈앞에 그림자가 드리웠다. "
    "눈동자만을 힐긋 들어 그림자의 주인을 바라보았다. "
    "사람이었다. "
    "30대 후반 정도로 보이는, 눈가에 흉터가 나있는 키 큰 남성. "

    hide whiteball
    show eye__
    with dissolve
    "감정하나 담겨있지 않은 무표정한 눈동자가 나와 마주쳤지만, 그는 아무런 반응도 보이지 않고 하려던 일을 할 뿐이었다. "
    "나에겐 관심조차 없다는 건가. "
    play sound "soundeffects/oil.ogg"
    show white at underblack
    $ renpy.pause(2.6, hard=True)
    hide eye__
    "무언가가 바닥을 적신다. "
    "흐릿해져 가는 감각 속에서, 나는 애써 그 액체의 정체가 기름임을 깨닫는다. "
    "기름이 든 통을 던져버리고선, 그가 주머니를 뒤적였다. "
    "그때였다. "
    play sound "soundeffects/break1.ogg"
    hide eye__
    show red
    with fastdissolve1
    나 "“……?”" 

    "둔탁한 소리와 함께 붉은색이 번쩍였다. "

    who "“하아…… 하아…….”" 
    voice ""
    "거친 숨소리가 들렸다. "
    "내가 내는 소리가 아님은 분명했다. "
    "그림자가 무너지고, 등 뒤에서 붉은색의 주인이 모습을 드러낸다. "
    show pink with slowdissolve2
    "나의 뺨에 누군가의 손이 닿았다. "
    "감각이 사라져가지만, 따뜻함이 느껴졌다. "
    "나는 그런 종류의 따뜻함을 가진 존재를 한 명 알고 있다. "
    "이름은 모르지만, 여하튼 그 따스한 손길이 존재하는 것만큼은 또렷이 알고 있다. "
    hide pink
    hide red
    show white at setposition
    with slowdissolve1
    "그것을 끝으로 기억이 끊어졌다. "
    "그리고, 목소리가 들려왔다. "
    "잊고 있던, 오랫동안 잊고 있던. "
    "갈 곳을 잃은 익숙한 목소리가. "
    $ oldthink = True

    stop music fadeout 3.0
    $ renpy.pause(2.6, hard=True)
    hide white with dissolve
    $ renpy.pause(1.6, hard=True)
    show zef6 with dissolve
    play music "sounds/bgm5.ogg" fadein 1.0
    naro "마치 이명처럼 들려오는 빗소리에 정신을 차렸다. "
    naro "빗줄기가 떨어지는 하늘을 멍하니 바라보며, 나는 어딘가에 홀로 우두커니 서 있었다. "
    naro "떨어지는 빗줄기 소리에서는 어째서인지 그리운 향기가 느껴졌다. "
    naro "한 발짝 발걸음을 떼자 신발에 묻어있던 흙의 잔해가 흔적을 남겼다. "
    naro "무언가를 떠올리려는 찰나, 등 뒤에서 목소리가 들려왔다. "
    $ waitsec = 0.15
    
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    hide zef6
    show yef1
    with fastdissolve1
    $ renpy.pause(waitsec*27, hard=True)
    stop sound fadeout 0.1
    hide yef1
    show zef6
    with fastdissolve1
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“역시, 여기 있었구나. 미안, 오늘 보충 수업이 있어서 경기 못 보러 왔어.”"
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False
    naro "고개를 돌리자, 목소리의 주인공이 활짝 웃는 얼굴을 한 채 나에게 다가오고 있는 것이 보였다. "
    naro "그리운 목소리였다. "
    naro "그리운 얼굴이었다. "
    
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“또 우산 안 들고 왔지? 그럴 줄 알았다니까.”" 
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    hide zef6
    show yef2
    with fastdissolve1
    $ renpy.pause(waitsec*16, hard=True)
    stop sound fadeout 0.1
    hide yef2
    show lbox4 at setposition
    show white at setposition behind lbox4
    with fastdissolve1
    naro "한 치의 망설임도 없이, 나는 무언가를 떠올릴 수 있었다. "
    naro "새까만 우산 하나를 펼치며 나에게 우산 아래로 들어오라는 손짓을 건네는 그녀. "
    naro "우산을 들어주기 위해 손을 뻗자, 오른쪽 어깨로 따끔거리는 통증이 느껴졌다. "
    naro "격한 통증은 아니지만, 욱신거린다고 할 수 있을 정도의 느낌이었다. "
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    hide lbox4
    hide white
    show yef3
    with fastdissolve1
    $ renpy.pause(waitsec*16, hard=True)
    stop sound fadeout 0.1
    hide yef3
    show zef7
    with fastdissolve1
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“우산은 내가 들게~ 어깨 아프면 안 되잖아.”" 
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False

    naro "그녀는 내가 느끼는 감각을 이미 알고 있기라도 한 듯, 자연스럽게 내 위로 우산을 씌워 주었다. "
    naro "어딘가 행복한 색채가 덧씌워진 듯한 그녀의 목소리가 나의 귓가에 편안하게 울리고 있었다. "
    naro "익숙한 목소리다. "
    naro "어디서 들어봤나 하고 가만히 생각에 잠겨 비 내리는 길을 걷는데, 다시금 그녀의 목소리가 들려왔다. "
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“오늘부터 비 계속 온다는데, 내일은 경기 없는 거지?”"
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    hide zef7
    show yef4
    with fastdissolve1
    $ renpy.pause(waitsec*20, hard=True)
    stop sound fadeout 0.1
    hide yef4
    show zef7
    with fastdissolve1
    naro "한여름의 빗내음과 옆에서 은은하게 느껴지는 그녀의 향기가 나의 기억을 자극하고 있었다. "
    naro "그리고 마침내, 빗소리와 어울려 편안하게 울리는 그녀의 목소리가 나의 기억에 닿는다. "
    hide zef7
    show lbox4 at setposition
    show white at setposition behind lbox4
    with dissolve
    naro "무의식 속에서 들려오던 그 목소리. "
    naro "보이지 않는 곳에서 나를 애타게 찾던 그 목소리의 주인공이, 지금 나의 옆에 있는 것이다. "
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    hide lbox4
    hide white
    show yef5
    with fastdissolve1
    $ renpy.pause(waitsec*16, hard=True)
    stop sound fadeout 0.1
    hide yef5
    show zef8
    with fastdissolve1
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“그럼 내일은 모처럼 같이 있을 수 있겠다.”" 
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False
    #stop sound fadeout 4.0
    naro "천진난만하게 웃는 모습을 보며, 한 송이 꽃 같다는 생각을 했다. "
    naro "아름답다는 생각을 했다. "
    naro "나는, 이런 예쁜 기억을 갖고 있었던 걸까. "
    naro "그렇다면 어째서 잊고 있었던 걸까. "
    naro "한 걸음 더 발걸음을 내딛자, 이번엔 다른 목소리가 들려왔다. "

    hide zef8
    show lbox4 at setposition
    show white at setposition behind lbox4
    with dissolve
    naro "온몸에 묻어있던 빗내음을 걷어내고 거실로 돌아오자, 익숙한 향기가 코끝을 간질였다. "
    naro "식탁의 한쪽에 자리를 잡은 나의 맞은편에, 그녀가 당연한 듯 자리를 잡는다. "
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    hide lbox4
    hide white
    show yef6
    with fastdissolve1
    $ renpy.pause(waitsec*17, hard=True)
    stop sound fadeout 0.1
    hide yef6
    show zef9
    with fastdissolve1
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“오랜만이다, 이 시간에 같이 저녁 먹는 것도.”" 
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False
    naro "팔을 뻗으면 아슬아슬하게 닿을 것 같은 거리에서, 그녀가 쿡쿡 웃음 지었다. "
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    show yef7 with fastdissolve1
    $ renpy.pause(waitsec*16, hard=True)
    stop sound fadeout 0.1
    hide yef7 with fastdissolve1
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“이제 얼마 안 남았네. 마지막 경기까지…….”" 
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False

    naro "무언가 아련히 생각에 잠기려는 그녀는, 이야기를 꺼내려다 말고 헤실헤실 웃음을 이어갔다. "
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    show yef8
    hide zef9
    with fastdissolve1
    $ renpy.pause(waitsec*20, hard=True)
    stop sound fadeout 0.1
    hide yef8
    show zef10
    with fastdissolve1
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“아, 저기…… 내일 시간 비면 같이 영화라도 보러 갈래?”" 
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False
    naro "먼저 말을 꺼낸 건 자기였으면서, 그녀는 곧장 자기가 손사래를 쳐가며 자신의 물음에 대답했다. "
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    show yef9
    hide zef10
    with fastdissolve1
    $ renpy.pause(waitsec*36, hard=True)
    stop sound fadeout 0.1
    hide yef9
    show zef11
    with fastdissolve1
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“아니아니, 피곤하면 집에서 쉬어도 되고…… 그냥, 이렇게 시간 남는 거 오랜만인 거 같아서…….”" 
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False

    naro "그녀는 빨개진 얼굴을 숨기기라도 하듯 고개를 돌려 창밖을 바라보았다. "
    naro "바깥에는 여전히 추적추적 빗방울이 내리고 있었다. "
    naro "그녀는 내일도 비일 거라며, 어제 보았던 일기예보의 내용을 중얼거렸다. "
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    show yef10 with fastdissolve1
    $ renpy.pause(waitsec*21, hard=True)
    stop sound fadeout 0.1
    hide yef10 with fastdissolve1
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“영화 하니까 생각난 건데. 너, 레인 맨이라는 영화 알아?”" 
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False

    naro "레인 맨. "
    hide zef11
    show lbox4 at setposition
    show white at setposition behind lbox4
    with dissolve
    naro "홀로 덩그러니 기억 속에 남겨져 있던 그 단어가, 순식간에 타올랐다. "
    naro "타오른 불길이 밝힌 기억의 한 편에는, 너무나도 많은 감정들이 잊힌 채로 남겨져 있었다. "
    
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    hide white
    show yef11
    with fastdissolve1
    $ renpy.pause(waitsec*30, hard=True)
    hide yef11
    show yef12
    with fastdissolve1
    $ renpy.pause(waitsec*22, hard=True)
    stop sound fadeout 0.1
    hide yef12 with fastdissolve1
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“그때 기억해? 네가 나랑 처음 말 텄던 날, 거실에서 나 혼자 영화 보고 있었잖아.\n좋아하는 영화였다고 했는데, 그게 사실 이 영화였거든.”"
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False


    $ renpy.pause(1.0, hard=True)
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    show yef13 with fastdissolve1
    $ renpy.pause(waitsec*40, hard=True)
    hide yef13
    show yef14
    with fastdissolve1
    $ renpy.pause(waitsec*23, hard=True)
    hide yef14
    show yef15
    with fastdissolve1
    $ renpy.pause(waitsec*23, hard=True)
    hide yef15
    show zef12
    stop sound fadeout 0.1
    with fastdissolve1
    #who "“지금처럼 레인 맨이라고 상상 속에 존재하던 따스한 사람이 정말 짜잔하고 모습을 드러내는 거 있지? "
    #who "그것도 처음 보는 사람이 아니라 여태껏 알기만 한 사람……"
    #who " 아차차, 더 이야기하면 스포일러니까 여기까지만 말할래.”" 
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“지금처럼 레인 맨이라고 상상 속에 존재하던 따스한 사람이 정말 짜잔하고 모습을 드러내는 거 있지?\n그것도 처음 보는 사람이 아니라 여태껏 알기만 한 사람……\n아차차, 더 이야기하면 스포일러니까 여기까지만 말할래.”"
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False

    naro "따뜻했다. "
    naro "그녀의 말 한마디, 손짓 하나하나가 모두 따뜻하게만 느껴졌다. "
    naro "소녀가 이야기한 따스함이 무엇인지 알 수 있을 것만 같은……. "
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    hide zef12
    show yef16
    with fastdissolve1
    $ renpy.pause(waitsec*34, hard=True)
    stop sound fadeout 0.1
    hide yef16
    show lbox4 at setposition
    show white at setposition behind lbox4
    with fastdissolve1
    #who 
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“그러니까, 나도 그런 사람이 상상 속에만 있을 줄 알았는데. 진짜 바로 앞에 있었던 거야.”" 
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False
    show white at setposition behind lbox4
    naro "다시금 빗방울이 이명처럼 귓가에 울렸다. "
    naro "잔잔히 퍼져나가는 빗줄기의 파문이 나를 아련하게 쓰다듬는다. "
    
    play sound "soundeffects/oldnoise.ogg" fadein 0.1
    hide lbox4
    hide white
    show yef17
    with fastdissolve1
    $ renpy.pause(waitsec*6+1, hard=True)
    stop sound fadeout 0.1
    hide yef17
    show zef13
    with fastdissolve1
    $ preferences.afm_after_click = True
    $ addlog_afm_time = preferences.afm_time
    $ addlog_text_cps = preferences.text_cps
    $ addlog_afm_enable = preferences.afm_enable
    $ preferences.afm_time = 0.1
    $ preferences.text_cps = 0
    $ preferences.afm_enable = True
    $ quickhide = True
    whol "“비오니까 좋다.”" 
    $ preferences.afm_after_click = False
    $ preferences.afm_time = addlog_afm_time
    $ preferences.text_cps = addlog_text_cps
    $ preferences.afm_enable = addlog_afm_enable
    $ quickhide = False
    naro "그녀의 목소리와 함께, 여름의 기억이 나를 매만진다. "
    naro "그 여름의 끝에, 도대체 무슨 일이 있었던 건지. "
    naro "머릿속에서 빗소리가 걷히자, 각기 높낮이가 다른 풀벌레의 울음소리가 여름의 끝을 연주해갔다. "
    naro "…… 마지막 경기? "
    naro "문득 그런 생각이 났다. "
    naro "나는 그 마지막 경기가 있던 날 그녀에게, 이런 이야기를 건넸던 건 아닐까 하고. "

    hide zef13 with dissolve
    나o "“경기 끝나면 운동장 뒤편에서 보자. 할 말이 있어.”" 
    show zef14 with dissolve
    naro "아마 그랬던 것 같다. "
    naro "나는 그녀에게 무언가 전해야만 했던 이야기가 있다. "
    naro "다만, 그것이 무슨 이야기였는지도, 그녀가 누구였는지도 잘 기억나지 않지만. "
    hide zef14
    show lbox4 at setposition
    show white at setposition behind lbox4
    with dissolve
    naro "전해주지 못했던 걸까? "
    naro "기억의 끝자락이 어지럽게 흔들리기 시작했다. "
    stop music fadeout 3.0
    hide lbox4
    hide white
    with dissolve
    $ renpy.pause(3, hard=True)
    "눈을 떴을 땐 병원이었다. "

    #$ renpy.free_memory()
    $ oldthink = False

    jump chapter5_2

label chapter5_2:
    $ testmode = False
    show blackbg
    #*******************************
    #$ renpy.pause(3, hard=True)
    show fef1 with dissolve
    play music "sounds/naturesound.ogg" fadein 1.0
    "시간 감각이 몽롱했다. "
    "몸은 여전히 잘 움직이지 않았지만, 고개를 돌리지 않아도 이곳이 병실이라는 것쯤은 흐릿한 약품 냄새로 알아챌 수 있었다. "
    "해가 저물고 난 뒤였는지 병실은 어두침침했다. "
    "침대 오른편에서, 짓누르는 듯한 감각이 느껴졌다. "
    hide fef1 with dissolve

    나 "“…….”"
    show bg48 with dissolve
    
    "엎드린 채 얼굴을 파묻고 있는 그녀의 정체가 유미라는 것을 나는 단번에 알 수 있었다. "
    "언제부터 이곳에 있었던 건지, 그리고 유미가 왜 이곳에 있는 건지는 알 수 없었지만. "
    "어쨌거나 지금 내 옆에 유미가 있다는 것만큼은, 알 수 있었다. "
    hide bg48 with dissolve
    show fef2 with dissolve
    "고개를 어렵사리 돌려 창밖을 확인하자, 제법 밤이 깊었음을 알 수 있었다. "
    "밤하늘의 별은 그리 밝지 않았다. "
    "달빛 역시 어렴풋이, 지금이 밤이라는 것만을 알려줄 뿐이었다. "

    나 "‘어떻게 된 거지…….’" 
    hide fef2 with dissolve
    "나는 분명 그때 살인범과 마주하고, 살인범은 나를 죽이려고 했을 텐데. "
    "그런데 이렇게 살아있다는 건……. "
    jump ecg10_label

label ecg10_label:
    if ecg_scenemove_true == 1:
        play music "sounds/naturesound.ogg" fadein 1.0
        $ ecg_scenemove_true = 0
    show greylbox4 with fastdissolve1
    나 "“아야야.”"

    "몸을 움직이려 하자 느껴지는 격통에 나도 모르게 짤막한 신음을 내뱉어버렸다. "
    hide greylbox4 with dissolve
    stop music fadeout 0.5
    "그 소리에, 나의 옆에 웅크려 있던 유미가 부스스 얼굴을 들었다. "
    play music "sounds/bgm5.ogg" fadein 1.0
    show fefecg1_3 with dissolve
    $ persistent.ecg_g_10 = 1
    voice "voices/ye1.ogg"
    유미 "“아, 일어났구나아…….”"
    voice ""
    "다행이라는 기색이 얼굴을 스쳐 지나가는 것도 잠시. "
    hide fefecg1_3 with dissolve
    "잠깐의 정적이 지나고, 몸을 일으킨 유미가 나에게 다가오기 시작했다. "
    "얼굴을 숙인 채 무언가를 중얼거리는 듯한 소리가 들렸지만, 무엇을 말하고자 하는 건지는 알 수 없었다. "
    show fefecg1_2 with dissolve
    "잘은 모르겠지만, 엄청 강렬한 감정이라는 느낌이 들었다. "
    "…… 역시 화난 걸까? "
    "뭐라 변명할 거리를 떠올릴 새도 없이, 유미가 나의 앞에 얼굴을 마주했다. "
    voice "voices/ye2.ogg"
    유미 "“왜 그런 거야……?”"
    voice ""
    나 "“음…… 그게, 왜 그런 거냐고 물으면…….”"

    "갑자기 왜 그런 거냐고 물어도, 생각나는 게 너무 많아서 곧바로 대답을 할 수가 없었다. "
    "어디부터 이야기해야 하지? "
    "유미에게 여태껏 너무 많은 것을 숨겨왔다는 것을, 나는 그 순간에서야 와닿도록 느낄 수 있었다. "
    "우물쭈물하며 이야기를 미처 꺼내지 못하고 있던 나의 앞에, 유미의 얼굴이 조금 더 가깝게 붙었다. "

    voice "voices/ye3.ogg"
    유미 "“다 들었어. 여태껏 있었던 일…… 현지한테.”"
    voice ""
    나 "“…… 어디까지?”"
    voice "voices/ye4.ogg"
    유미 "“전부.”"
    voice ""
    나 "“…….”"

    "익숙하리만치 보아왔던 유미의 동그란 눈동자가 가까이, 가까이 다가온다. "
    "이렇게나 가까이에서 유미의 눈동자를 마주한 적이 있었던가. "
    "나의 안을 꿰뚫어 보려는 듯, 유미의 눈동자가 수정구처럼 반짝였다. "
    "이대로라면 눈동자를 허락하는 것만으로 모든 생각을 읽혀버리는 건 아닐까 하는 생각이 들 정도로, 유미의 눈동자는 투명하게 빛났다. "
    "몸을 일으키고 싶었지만, 내 맘대로 할 수 없다는 것을 깨달은 나는 그냥 침대에 푹 기대어버렸다. "

    나 "“전부…….”"
    voice "voices/ye5.ogg"
    유미 "“그래, 전부.”"
    voice ""
    나 "“과거에서 왔다는 것도, 과거로 돌아갈 방법을 찾고 있었다는 것도…….”"
    voice "voices/ye6.ogg"
    유미 "“그리고 네가 유령 여자아이를 도와주고 있다는 것도.”"
    voice ""
    나 "“으음…….”"

    "어째서인지, 그토록 자주 마주했던 서로의 눈동자였을 텐데. "
    "오늘에서야 나는 처음으로 유미의 눈동자와 진심으로 마주한 건 아니었으려나. "
    "뭐라 이야기를 해야 할까. "
    "일단은 머릿속에서 가장 먼저 떠오른 말을, 나는 유미에게 건넸다. "

    나 "“미안.”" 

    "유미는 그런 나를 빤히 바라보았다. "
    "뭐가 미안한 거냐고 되묻는 듯한 그녀의 시선에, 나는 더듬거리며 말을 이어갔다. "

    나 "“아, 여, 여태껏 숨겼던 것도 그렇고, 직접 이야기 못 했던 것도 그렇고…….”"
    hide fefecg1_2 with dissolve
    voice "voices/ye7.ogg"
    유미 "“괜찮아.”"
    voice ""
    나 "“어……?”"
    show fefecg1_1 with dissolve
    voice "voices/ye8.ogg"
    유미 "“나도 솔직하게 이야기 못 했으니까.”"

    voice ""
    "그런 이야기를 하며 어설프게 웃는 유미의 모습에서는, 왠지 모르게 쓴맛이 묻어났다. "

    voice "voices/ye9.ogg"
    유미 "“…… 운명, 이었던 거네.”"
    voice ""
    "유미는 고개를 숙이고는, 그렇게 중얼거렸다. "
    "평소와는 달라도 너무 다른 유미의 모습이라고밖에는 할 수 없었다. "
    "침묵이 일었다. "
    "침묵 속에서 눈동자를 굴리며 생각을 정리하던 나의 머릿속에, 불현듯 누군가가 스쳐 지나갔다. "

    나 "“아, 그러고 보니 현지는 어딨어?!”"
    show fefecg1_3 with dissolve
    voice "voices/ye10.ogg"
    유미 "“현지? 아까 전까지 옆에 있었는데. 눈 붙인 사이에 어디 잠깐 나갔나 봐.”"
    hide fefecg1_1
    voice ""
    나 "“그래……? 그럼 다행이고.”"

    "어쨌거나 현지에겐 별일 없었던 거구나. "
    hide fefecg1_3 with dissolve
    jump ecg11_label

label ecg11_label:
    if ecg_scenemove_true == 1:
        play music "sounds/bgm5.ogg" fadein 1.0
        $ ecg_scenemove_true = 0

    "다행이라는 안도의 한숨을 내쉬려는 순간, 딸깍하는 소리와 함께 병실 문이 스르르 열렸다. "
    stop music fadeout 3.0
    voice "voices/he50.ogg"
    현지 "“언니, 근처에서 마실 거 사왔―――”"
    show greylbox4 with fastdissolve1
    voice ""
    "문틈 사이로 들려오는 가라앉은 목소리의 주인공이, 나를 바라보고는 그 자리에서 그대로 움직임을 멈췄다. "
    "마법에 걸리기라도 한 듯, 나를 바라본 현지의 얼굴에 순식간에 몇 가지의 감정이 스쳐 지나간다. "
    hide greylbox4
    show grey_lbox4
    with dissolve
    play music "sounds/bgm6.ogg" fadein 1.0
    voice "voices/he51.ogg"
    현지 "“선배애애애애…….”"

    voice ""
    "갑작스레 손에 힘이 풀리기라도 한 건지, 들고 있던 비닐봉지를 투두둑 떨어트린 현지가 그녀답지 않은 어린아이같은 목소리를 냈다. "
    hide grey_lbox4 with dissolve
    "나는 어쩌면 이 짤막한 순간 동안, 여태껏 보아왔던 현지의 감정보다 훨씬 더 많은 종류의 감정을 한순간에 보았는지도 모르겠다. "
    "나에게 달려온 현지가 그대로 나의 품에 안겨버려선, 얼굴을 파묻었다. "
    show fefecg2 with dissolve
    $ persistent.ecg_g_11 = 1
    voice "voices/he52.ogg"
    현지 "“살아있는 거 맞죠?! 걱정했다고요, 이대로 영영 안 일어나는 줄 알고…….”"
    voice ""
    나 "“죽을 정도는 아니었거든…….”"

    "이불 속에 파묻혀 버린 현지의 목소리는 분명 정보의 전달력을 완전히 상실한 채였지만, 그녀의 감정만큼은 온전하다 못해 넘쳐 흐를 정도로 전해지고 있었다. "

    voice "voices/he53.ogg"
    현지 "“하지만 충격을 받으면 유령이 반응하잖아요. 그, 그럼 이대로 선배가 다른 시공간으로 영영 날아가버려서 다시는 못 만나는 거니까……. 흐윽…….”"
    voice ""
    나 "“어…… 으음…….”"

    "고개를 든 현지의 얼굴을 보고, 알 수 있었다. "
    "울고 있었다. "
    "눈물이라는 단어와는 거리가 멀 것 같던 현지의 얼굴에서, 또렷이 물방울이 흘러내리고 있었다. "
    "설마 하는 생각과 함께 고개를 돌려 창밖을 다시 한번 확인했지만, 맑게 개인 밤하늘은 현지의 눈가에 흘러내리는 물방울이 그녀의 것임을 분명히 알려주고 있었다. "

    voice "voices/he54.ogg"
    현지 "“다 제 잘못이에요, 제가…… 제가아…….”"

    voice ""
    "여전히 더듬거리며, 그저 감정뿐인 말을 연거푸 해대는 현지. "
    "그런 현지의 모습을 바라보던 유미가 조용히 입을 열었다. "
    hide fefecg2 with dissolve
    show fefecg1_1 with dissolve
    voice "voices/ye11.ogg"
    유미 "“이틀 전에 갑자기 전화 왔을 때도 이렇게 말해서 알아듣기 힘들었다고.”"
    voice ""
    나 "“이틀 전……?”"
    voice "voices/ye12.ogg"
    유미 "“그래. 너, 이틀 동안이나 쓰러져 있었으니까.”"
    voice ""
    나 "“그럼 너희들은 언제부터 여기 있었던…….”"
    voice "voices/ye13.ogg"
    유미 "“그야, 네가 병원에 실려 왔을 때부터지. 네 부모님, 연락처도 모르고…….”"
    voice ""
    나 "“아, 하긴…… 그렇네.”"
    hide fefecg1_1 with dissolve
    show bg48 with dissolve
    "힐긋 고개를 돌려 다시 현지에게 시선을 옮겼다. "
    "여전히 이불을 부여잡고 있는 현지의 모습은 아직 대화를 하기엔 충분하지 않아 보였다. "

    나 "“아, 그럼 그때 그 연쇄 살인범은 어떻게 됐어?”"
    show lbox1 at setposition
    show yu_dark 1 at ch6 behind lbox1
    with chdissolve
    voice "voices/ye14.ogg"
    유미 "“그건 모르겠어. 나는 F구역에서 너를 병원까지 데려온 것뿐이니까.”"
    voice ""
    나 "“아…… 그렇구나.”"
    hide yu_dark with chdissolve
    "결국 도망간 건가. "
    "맥없는 결말이라는 생각이 들어서인지, 온몸에 힘이 쭉 빠져버렸다. "
    "그래도 이렇게 살아있는 게 어디냐고 편한 마음을 먹으려는데, 옆에서 현지의 떨리는 목소리가 내게 전해졌다. "

    voice "voices/he55.ogg"
    show hy_dark 8 at ch6 behind lbox1 with chdissolve
    현지 "“없어져…… 있었어요. 선배를 찾으러 갔을 때는요.”"
    voice ""
    나 "“없어…… 졌다고?”"
    voice "voices/he56.ogg"
    현지 "“근처가 다 새까맣게 변해 있어서…….”"
    hide hy_dark with chdissolve
    show yu_dark 1 at ch6 behind lbox1 with chdissolve
    voice "voices/ye15.ogg"
    유미 "“그럼 그 연쇄 살인범은 또 도망친 거겠네.”"
    voice ""
    나 "“…….”"
    hide hy_dark
    hide yu_dark
    hide bg48
    with dissolve
    "아니, 도망친 건 아닐 것이다. "
    "확신할 순 없지만, 그런 생각이 들었다. "
    "도망친 게 아니라, 정말 사라져버린 게 아닐까. "
    "나는 정신을 잃기 전 마지막으로 보았던 장면을 찬찬히 떠올렸다. "
    stop music fadeout 3.0
    #*******************************
    $ renpy.pause(3, hard=True)
    play music "sounds/bgm10.ogg" fadein 1.0
    hide black
    hide lbox1
    show greylbox4
    with dissolve
    "그 녀석, 분명 내 주변에 기름을 뿌렸었지. "
    "그리고 내 위로 라이터를 떨어트리려는 찰나, 나는 그 녀석의 등 뒤에서 붉은색 빛을 보았다. "
    "그 색은 죽음의 색이라는 추상적인 것도, 실존하여 바라볼 수 있는 가시광선도 아니었다. "
    hide greylbox4
    show grey_lbox4
    with dissolve
    "그건 분명, 살기였다. "
    "생기 따위는 전혀 느껴지지 않는 새빨간 색채로 물든 기운. "
    hide grey_lbox4
    show grey_lbox4_
    with dissolve
    "하지만 어째서인지, 광기라고만 일컬어져야 했을 그 색이, 가슴 아프리만치 따스하게 느껴졌던 건……. "
    stop music fadeout 3.0
    #*******************************
    $ renpy.pause(3, hard=True)
    play music "sounds/bgm7.ogg" fadein 1.0
    hide grey_lbox4_ with dissolve
    show fefecg2 with dissolve
    voice "voices/he57.ogg"
    현지 "“미안해요 선배애…….”"
    voice ""
    "순간 그와는 조금 다른 느낌의 따스함이 나의 뺨에서 느껴졌다. "
    "살아있다는 증거이자, 감정의 증거가 현지의 얼굴을 타고 흘러내리고 있었다. "

    나 "“괜찮아, 괜찮다니까. 네가 미안해야 할 게 뭐 있어.”"
    voice "voices/he58.ogg"
    현지 "“아니에요. 제가 나쁜 거니까아…….”"
    voice ""
    나 "“거기로 가자고 한 것도 내가 이야기 꺼낸 거잖아.”"
    voice "voices/he59.ogg"
    현지 "“그, 그게, 그러니까…… 거짓말이에요.”" 
    show black at setposition with fastdissolve1
    voice ""
    "…… 거짓말?"
    hide black with fastdissolve1
    voice "voices/he60.ogg"
    현지 "“텔레이도스코프를 설치할 장소가 필요하다는 거, 다 거짓말이에요. 사실 텔레이도스코프는 이미 완성 됐다고요. 그치만 그런 이야기를 했다간 선배가 그냥 훌쩍 과거로 돌아가버릴 거 같아서…….”" 
    voice ""
    나 "“…….”" 
    voice "voices/he61.ogg"
    현지 "“사실, 선배가 텔레이도스코프를 설치할 만한 장소를 못 찾을 거라 생각했어요. 만에 하나 그런 장소를 찾아낸다 해도 분명 오래 걸릴 거라 생각해서…….”"
    voice ""
    나 "“그렇구나.”"

    "그 날 현지와 주고받으며 느꼈던 미묘한 위화감은, 그것 때문이었던 걸까. "
    "현지는 마치 자신의 목소리를 쥐어 짜내듯 이야기를 계속했다. "
    hide fefecg2 with dissolve
    
    show bg48 behind hy_dark
    show lbox1 at setposition
    show hy_dark 8 at ch6 behind lbox1
    with dissolve
    voice "voices/he62_1.ogg"
    현지 "“벼, 변명이 안 된다는 건 알지만…… 그래도 조금 더 선배랑 오래 있고 싶었어요. 제 재미없는 이야기를 들어주는 사람은 선배밖에 없었으니까……”"
    voice "voices/he62_2.ogg"
    현지 "“텔레이도스코프를 설치할 장소를 찾아다니는 걸 빌미로 조금 더 친해지려고 했었는데…….”"
    voice ""
    나 "“알겠어. 무슨 말인지 이해했으니까.”"
    voice "voices/he63.ogg"
    현지 "“우으으…….”"
    hide bg48
    hide lbox1
    hide hy_dark
    with dissolve
    voice ""
    "다시금 이불 속으로 얼굴을 파묻어버린 현지의 얼굴 근처에서 새근새근하는 숨소리가 들려왔다. "
    "어째 숨소리가 묘하게 규칙적으로 변했다 생각했는데, 현지는 어느새 얼굴을 내게 파묻은 채 미동조차 보이지 않고 있었다. "

    나 "“어라…… 얘 지금 잠든 거야?”"
    show fefecg1_1 with dissolve
    voice "voices/ye16.ogg"
    유미 "“그럴 만도 하지. 이틀 밤낮을 꼬박 지새웠으니까.”"
    voice ""
    나 "“…… 역시 미안해해야 할 쪽은 나였구나.”" 

    "스르륵 잠에 든 현지를 바라보고 있자니, 머쓱한 표정이 절로 지어질 수밖에 없었다. "

    voice "voices/ye17.ogg"
    유미 "“기대어 있으면 불편할 텐데, 현지 깨워서 간이침대로 옮겨 줄까?”"
    voice ""
    나 "“아냐, 괜찮아. 별로 안 불편해.”"
    voice "voices/ye18.ogg"
    유미 "“다친 덴 괜찮고?”"
    voice ""
    나 "“글쎄…… 진통제 때문인가. 지금은 잘 모르겠어.”"

    "어렴풋이 몸에 약 기운이 돌고 있다는 것이 느껴졌다. "
    "내 몸이 내 것이 아님을 실감케 하려는 듯한 느낌. "
    "그리고 그 위에 덧대진 현지의 무게는 이상하리만치 포근하게 느껴졌다. "
    
    voice "voices/ye19.ogg"
    유미 "“하긴…… 그나저나, 이제 어떡할 거야?”"
    voice ""
    나 "“어떡하냐니?”"
    voice "voices/ye20.ogg"
    유미 "“원래 있던 곳으로 돌아가야 하잖아.”"
    voice ""
    나 "“아냐, 그렇게 급한 일은 아니니까, 그건 천천히 생각해봐도 괜찮지 않을까? 뭣하면 여기 계속 있을 수도…….”"
    hide fefecg1_1 with dissolve
    voice "voices/ye21.ogg"
    유미 "“으응……?”"

    voice ""
    "서로의 대화 사이에 무언가 혼선이 있었던 걸까. "
    "나의 대답을 들은 유미는 눈을 동그랗게 뜨고선, 이 대화의 흐름이 이해가 가지 않는다는 듯한 눈빛으로 나를 빤히 바라보았다. "
    show bg48 behind yu_dark
    show lbox1 at setposition
    with dissolve
    "그런 유미의 시선에 나 역시 영문을 모르겠다는 듯한 반응을 보였다. "
    show yu_dark 5 at ch6 behind lbox1 with chdissolve
    voice "voices/ye22.ogg"
    유미 "“너 설마, 모르고 있었어?”"
    voice ""
    나 "“…… 뭘?”"

    "유미의 눈동자에 잠시 난감한 기색이 감돈다. "
    "몇 초 정도, 유미의 눈동자가 어둠 속에서 사라졌다 나타나기를 반복했다. "

    나 "“왜, 무슨 일이라도 있었어?”"
    show yu_dark 9 at ch6 behind lbox1 with chdissolve
    voice "voices/ye23.ogg"
    유미 "“병원에서 말했어. 네 몸, 이미 내상이 너무 심해서 움직이는 게 신기할 정도라고.”"
    voice ""
    나 "“음…… 제법 심하게 다쳤던 거였구나.”"

    "4층 정도 높이에서 떨어지는 사람과 부딪힌 셈이니, 그럴 만도 한가. "
    "침대 위에 무기력하게 놓여있는 나의 몸을 훑어보았다. "
    "눈을 뜬 것만 해도 다행이라 생각해야 하는 걸까. "
    "긍정적인 방향으로 생각을 이어나가려는데, 유미의 목소리가 들려왔다. "
    show yu_dark 1 at ch6 behind lbox1 with chdissolve
    voice "voices/ye24.ogg"
    유미 "“아니, 그게 아니라. 이미 고장 나 있었다고. 이 일이 있기 전부터.”"
    hide bg48
    hide lbox1
    hide yu_dark
    show fef3
    with dissolve
    voice ""
    "이 일이 있기 전부터? "
    "고장 나 있었다? "
    "그 말을 듣자, 아까 전부터 내 몸이 아닌 것처럼 느껴지던 이질적인 감각이 한층 더 실감나게 피부에 와닿았다. "
    hide fef3 with dissolve
    나 "“이미 고장 나 있었다니, 그게 무슨 뜻이야?”"
    show bg48 behind yu_dark
    show lbox1 at setposition
    show yu_dark 9 at ch6 behind lbox1
    with dissolve
    voice "voices/ye25.ogg"
    유미 "“그야 그 말 그대로지. 의사 선생님도 이런 사람은 처음 본다고 말했어.”"
    show yu_dark 5 at ch6 behind lbox1 with chdissolve
    voice "voices/ye26.ogg"
    유미 "“너, 정말 몰랐던 거야?”"
    voice ""
    나 "“당연히 몸도 멀쩡하고 다친 적도 없었으니까…….”"
    hide bg48
    hide lbox1
    hide yu_dark
    with dissolve
    "기억을 하나하나 되짚어 보아도, 몸에 큰 내상이 생길 정도의 사고가 있었던 적은 단연코 없었다. "
    "아마 없었을 것이다. "
    "아마도……. "
    "한 가지, 마음에 걸리는 일만을 제외한다면 말이다. "
    show bg48 behind yu_dark
    show lbox1 at setposition
    with dissolve
    나 "“그 교통사고 때문이었으려나?”"
    show yu_dark 1 at ch6 behind lbox1 with chdissolve
    voice "voices/ye27.ogg"
    유미 "“교통사고라면, 우리가 처음 만났을 때 일 말이지?”"
    voice ""
    나 "“으응, 그때 말고는 다쳤다고 할 만한 일이 없었으니까…….”"
    voice "voices/ye28.ogg"
    유미 "“그렇지만 그때는 분명 멀쩡해 보였는걸? 조금 당황한 것 같아 보이긴 했지만…….”"

    voice ""
    "뭐라고 해야 할까. "
    "나는 잠시 마땅한 말을 찾지 못하고 유미의 눈동자를 물끄러미 바라보았다. "

    나 "“멀쩡했어. 죽을 만큼 아프지도 않았고. 정말 가벼운 타박상이라고 생각했으니까. 뭐랄까, 그때는 아프다기보다는 남의 몸에 들어와 있다는 느낌이 더 강했거든.”" 
    show yu_dark 9 at ch6 behind lbox1 with chdissolve
    voice "voices/ye29.ogg"
    유미 "“그랬구나.”"
    voice ""
    나 "“그럼 지금 나는, 좀비 같은 건가? 아니, 소라게라고 하는 쪽이 더 가깝겠다.”"
    show yu_dark 6 at ch6 behind lbox1 with chdissolve
    voice "voices/ye30.ogg"
    유미 "“뭐야, 그게.”"
    show bellgrey behind bell_
    show bell_ at bellef behind lbox4
    show lbox4 at setposition
    with dissolve
    voice ""
    "나의 비유 코드는 이번에도 유미의 취향과는 맞지 않는 모양이었다. "
    "어쨌거나, 유미의 말대로라면 내가 어떻게 이 사람의 몸에 깃들게 되었는지도 조금은 설명이 되는 것 같았다. "
    "말 그대로 우연히, 나의 영혼이 때마침 호버크라프트와 충돌하는 바람에 영혼과 분리되어 껍데기만 남아버린 몸을 찾아 들어가게 되었다는 거겠지. "
    "정말 우연히, 우연히 말이다. "
    "…… 정말일까? "
    show black at setposition with dissolve
    나 "“괜찮을 거야. 여태껏 괜찮았잖아?”"
    hide bellgrey
    hide bell_
    hide lbox4
    hide black with dissolve
    show yu_dark 5 at ch6 behind lbox1
    with dissolve
    voice "voices/ye31.ogg"
    유미 "“그렇지만, 덜컥 몸이 움직이지 않기라도 하면 어쩌려고 그래?”"
    voice ""
    나 "“아, 으음…….”"
    show yu_dark 9 at ch6 behind lbox1 with chdissolve
    voice "voices/ye32.ogg"
    유미 "“그리고, 몸은 죽었는데 정신만 깃들어 있는 상태라고 한다면. 너는 영원히 이 모습 그대로일 수도 있는 거라고.”"
    voice ""
    나 "“영원히 이 모습 그대로…….”"
    show black at setposition with dissolve
    "마치, 로봇처럼 말이다. "
    hide black with dissolve
    나 "“결국, 나는 원래의 나에게로 돌아가야 한다는 거네.”"
    show yu_dark 1 at ch6 behind lbox1 with chdissolve
    voice "voices/ye33.ogg"
    유미 "“그렇…… 겠지.”"
    voice ""
    나 "“아아, 모르겠다. 생각을 더 해봐야 할 것 같아.”"

    "나는 잘 움직이지도 않는 어깨를 애써 으쓱여보려 하며, 그대로 침대에 몸을 푹 기대었다. "
    show bellgrey
    show lbox2 at setposition behind bellgrey
    with fastdissolve1
    "몸의 미묘한 움직임이 현지에게 진동의 형태로 전해졌는지, 답장처럼 허벅지 쪽에 작은 꿈틀거림이 느껴졌다. "

    hide bellgrey
    hide lbox2
    show yu_dark 2 at ch6 behind lbox1
    with dissolve
    voice "voices/ye34.ogg"
    유미 "“그럼 난 일단 돌아가 볼게. 오늘 학교도 가 봐야 하고…….”"
    voice ""
    나 "“지금?”"
    show yu_dark 6 at ch6 behind lbox1 with chdissolve
    voice "voices/ye35.ogg"
    유미 "“으응. 오늘 멘토링도 있고, 학예제 건으로 학생회 회의도 있는 날이라서.”"
    voice ""
    나 "“정말 이래저래 민폐만 끼쳤네. 그나저나 지금 꼭두새벽인데 괜찮겠어?”"
    show yu_dark 2 at ch6 behind lbox1 with chdissolve
    voice "voices/ye36.ogg"
    유미 "“근처에서 호버크라프트 잡아서 타고 가면 되니까 괜찮아.”"
    show black at setposition with dissolve
    voice ""
    "별일 아니라는 듯 병실을 나가려던 유미가 문득 발걸음을 멈춰 세웠다. "
    show cans with dissolve
    "바닥에 떨어져 있던 비닐봉투를 주워 든 유미는 다시금 내 쪽으로 돌아와 봉투 속에 들어있던 캔 음료를 꺼냈다. "
    "봉투 속에 든 캔음료를 꺼내다 말고, 유미는 약간 의아한 눈치로 나를 바라보았다. "
    hide black
    hide cans
    hide lbox1
    show yu_dark 4 at ch3
    with dissolve
    voice "voices/ye37.ogg"
    유미 "“다섯 캔씩이나 사왔네. 너 아메리카노 좋아해?”"
    voice ""
    나 "“그건 갑자기 왜?”"
    show yu_dark 6 at ch3 with chdissolve
    voice "voices/ye38.ogg"
    유미 "“현지가 사 온 게 전부 아메리카노라서.”"
    voice ""
    나 "“아메리카노……?”"

    "유미가 봉투 속에서 꺼낸 다섯 캔의 아메리카노를 보고, 나는 그만 가벼운 웃음을 터뜨리고 말았다. "

    나 "“현지 나름대로 고민해서 사 온 거겠네.”"
    show yu_dark 4 at ch3 with chdissolve
    voice "voices/ye39.ogg"
    유미 "“아메리카노 좋아하는 거였어?”"
    voice ""
    나 "“아니, 좋아한다기보다는…… 뭐, 자주 마시긴 하지.”"
    show yu_dark 9 at ch3 with chdissolve
    voice "voices/ye40.ogg"
    유미 "“그래? 나랑 있을 땐 아메리카노 마시는 거 한 번도 본 적 없는 것 같은데.”"
    voice ""
    나 "“아, 하하…….”"
    show black at setposition with dissolve
    "캔 커피를 모두 침대 맡에 옮겨둔 유미는 다시 병실 바깥쪽으로 발걸음을 돌렸다. "
    hide black
    show yu_dark 2 at ch3
    with dissolve
    voice "voices/ye41.ogg"
    유미 "“어쨌든, 난 이만 가 볼게.”"
    voice ""
    나 "“으응. 고마워.”"
    show yu_dark 7 at ch3 with chdissolve
    voice "voices/ye42.ogg"
    유미 "“그래도, 다행이다. 나도 정말 큰일 나는 줄 알았는데…….”"
    voice ""
    나 "“이제 괜찮은 거 확인했으니까 걱정 안 해도 돼.”"
    show yu_dark 15 at ch3 with chdissolve
    voice "voices/ye43.ogg"
    유미 "“그치만 퇴원할 때까지는 몸조심 해야 한다? 자주 감시하러 올 거니까 그런 줄 알아?!”"
    voice ""
    나 "“네에, 네에.”"
    hide yu_dark with chdissolve
    "그렇게 문이 닫히고, 조용해진 병실 안에는 현지의 숨소리만이 새근새근 들려왔다. "
    "아직 약 기운이 돌고 있어 그런가, 긴장이 풀린 몸에 졸음이 몰려오기 시작했다. "
    "독한 진통제를 맞은 건지, 어차피 몸도 잘 움직이지 않았던 터라 나는 눈을 감고는 몽상에 잠겨갔다. "
    hide bg48 with dissolve
    나 "‘아, 맞다. 소녀는 어떻게 된 걸까.’"
    show fef3 with dissolve
    "짙은 어둠 속에서 눈을 감고서 더더욱 짙은 어둠과 마주한 내가 가장 먼저 떠올린 건 소녀의 행방이었다. "
    "정신을 잃기 전, 마지막으로 느꼈던 정체 모를 따스함. "
    "그것은, 소녀의 온기였을까. "
    hide fef3 with dissolve
    stop music fadeout 3.0
    #*******************************
    $ renpy.pause(3, hard=True)
    show bg48 with dissolve
    "선잠에 들었다 깨어났을 땐, 잠에서 깨어난 현지가 나의 얼굴을 살피고 있는 것이 보였다. "
    play music "sounds/bgm2.ogg" fadein 1.0
    나 "“어, 일어나 있었네.”"
    
    show lbox1 at setposition
    show hy_dark 8 at ch6 behind lbox1
    with chdissolve
    voice "voices/he64.ogg"
    현지 "“저, 저도 모르게 깜빡 잠들어 버려서…….”"
    voice ""
    나 "“유미한테 들었어. 밤을 꼬박 샜다며? 피곤하면 저기 간이침대에서 자.”"
    show hy_dark 7 at ch6 behind lbox1 with chdissolve
    voice "voices/he65.ogg"
    현지 "“아뇨, 이젠 다 깼는걸요. 아, 선배. 목마를 텐데 이거 마셔요.”"
    show hy_dark 14 at ch6 behind lbox1 with chdissolve
    voice ""
    "미소를 지으며, 현지가 내게 캔커피를 권했다. "
    
    나 "“고마워. 신경 써 줘서.”"
    show black at setposition with dissolve
    "캔 커피 쪽을 향해 손을 뻗었다. "
    "손을 뻗었다고 생각했는데, 아직 약 기운이 남아있는지 팔을 움직이려 해도 마음대로 움직이지 않았다. "
    "움직임이 없는 나를 의아한 듯 바라보는 현지에게, 나는 머쓱한 투로 말했다. "

    나 "“아직 약 기운이 남아있나 봐. 나중에 마실게.”"
    hide black
    show hy_dark 18 at ch6 behind lbox1
    with dissolve
    voice "voices/he66.ogg"
    현지 "“아무것도 안 마셨을 텐데, 목마르지 않아요?”"
    voice ""
    나 "“목이야 마르긴 하지만, 손이 안 움직이잖아?”"
    show hy_dark 14 at ch6 behind lbox1 with chdissolve
    voice "voices/he67.ogg"
    현지 "“그럼 선배, 아~ 해보세요.”"
    show black at setposition with dissolve
    voice ""
    "뭐지. "
    "나는 영문도 모른 채 일단 현지가 시키는 대로 입을 벌렸다. "
    hide black
    show hy_dark 8 at ch6 behind lbox1 with chdissolve
    voice "voices/he68.ogg"
    현지 "“그, 그렇게 크게 말고요.”"
    voice ""
    나 "“응? 그나저나 갑자기 입은 왜 벌리라고 하는 거야.”"
    show hy_dark 3 at ch6 behind lbox1 with chdissolve
    voice "voices/he69.ogg"
    현지 "“목마르다고 했잖아요?”"
    voice ""
    나 "“그거야 그렇지만…… 웁.”"
    hide hy_dark
    hide bg48
    show grey_lbox4
    with fastdissolve1
    "캔 커피를 따는 소리가 들려오고, 곧이어 알루미늄 재질의 차가운 감촉이 입술에 닿았다. "

    voice "voices/he70.ogg"
    현지 "“안 흘리게 조심조심 기울일 테니까 마셔요.”"
    hide grey_lbox4 with dissolve
    show fef4 with dissolve
    voice ""
    "나의 입에 캔 커피를 갖다 댄 현지. "
    "나는 현지의 손이 기울어가는 것에 맞추어 천천히 목을 축였다. "
    "아메리카노에서 달콤함이 느껴질 구석은 전혀 없을 텐데, 어째서인지 오늘따라 아메리카노에서 단맛이 느껴졌다. "
    "평소 현지가 즐겨 마시던 카라멜 마끼아또의 향이 혀끝을 맴도는 것만 같았다. "
    "달콤함을 음미하며, 아메리카노를 몇 모금 마셨다. "
    hide fef4 
    hide lbox1
    with dissolve
    "내 목젖이 상하 운동을 몇 번 한 것을 확인하고는, 현지가 입술에서 캔을 떼어냈다. "
    "잠시 침묵이 병실을 감돌았다. "
    "얼마 정도가 지났을까, 먼저 침묵을 깬 쪽은 현지였다. "
    "한 손에 캔 커피를 든 채 나를 바라보던 현지가, 조심조심 내게 말을 건넸다. "
    show bg48 behind hy_dark
    show lbox1 at setposition
    show hy_dark 11 at ch6 behind lbox1
    with dissolve
    voice "voices/he71.ogg"
    현지 "“선배, 돌아가야 하는 거죠?”"

    voice ""
    "현지도 알고 있었던 거구나. "
    "나의 몸은 이미 고장 나 있었다는 것을. "
    "가볍게 숨을 내뱉고는, 아무렇지도 않은 듯 말을 꺼냈다. "

    나 "“언젠간 돌아가야겠지. 급한 건 아냐.”"
    show hy_dark 6 at ch6 behind lbox1 with chdissolve
    voice "voices/he72.ogg"
    현지 "“그치만, 위험한 거 아니에요? 서둘러 과거로 돌아가지 않으면…….”"
    voice ""
    나 "“괜찮을 거야. 여태껏 괜찮았잖아.”"
    show hy_dark 11 at ch6 behind lbox1
    voice "voices/he73.ogg"
    현지 "“정말 괜찮은 거 맞죠?”"
    voice ""
    나 "“그렇다니까.”" 
    show black at setposition with dissolve
    "사실, 확신은 어디에도 없었다. "
    "근거 없는 확신, 그 이상도, 그 이하도 아닌 이야기가 내 입에서 태연하게 흘러나온 것뿐이었다. "

    나 "“그나저나 텔레이도스코프, 그럼 유령을 없애는 데 쓰일 수 있는 거야?”" 

    "나는 애써 여유로운 척, 태연함을 유지하고 있었다. "
    hide black
    show hy_dark 9 at ch6 behind lbox1
    with dissolve
    voice "voices/he74.ogg"
    현지 "“오래 걸릴 거예요. 선배 몸이 못 버틸 정도로 오래요.”"
    voice ""
    나 "“내가 없어도 혼자서 만들 수 있지 않을까?”"
    show hy_dark 17 at ch6 behind lbox1 with chdissolve
    voice "voices/he75.ogg"
    현지 "“선배 없이 혼자서는 못 만들어요.”" 
    voice ""
    나 "“그런가.”" 
    hide hy_dark
    hide lbox1
    hide bg48
    with dissolve
    "태연함도, 괜찮다는 말도 거짓말 같은 건 아니었을 것이다. "
    "그저 그랬으면 좋겠다는 새하얀 소망이라고, 현지가 그렇게 여겨줬으면 좋겠다고 생각했다. "
    "그리고 정말 그랬으면 좋겠다고 바랄 뿐이다. "
    "아직 이곳에서 해야 할 일이 많이 남아있으니까. "
    stop music fadeout 3.0
    #*******************************
    $ renpy.pause(3, hard=True)
    show fef5 with dissolve #빗소리 se 추가 (light)
    play music "soundeffects/rain.ogg" fadein 1.0
    "병원에서 나온 건 그로부터 일주일이 지난 뒤였다. "
    "퇴원하는 날, 늦여름의 끝이 다가오고 있음을 알리는 부슬비가 하늘에서는 뚝뚝 떨어지고 있었다. "
    "마지막 날까지도 병원에 남아 나를 간호하던 현지와 함께 우산을 쓰고 집을 향해 걸어가며, 이런저런 이야기들을 나누었다. "
    stop music fadeout 1.0
    hide fef5 with dissolve
    show bg49
    show hy_dark 3 at ch3
    with dissolve
    play music "sounds/bgm1.ogg" fadein 1.0
    나 "“넌 비 오는 날 좋아해?”"
    show hy_dark 1 at ch3 with chdissolve
    voice "voices/he76.ogg"
    현지 "“별로요. 습기도 차고…… 이래저래 귀찮아서요.”"
    voice "" 
    나 "“그렇구나.”"
    show hy_dark 3 at ch3 with chdissolve
    voice "voices/he77.ogg"
    현지 "“선배는요?”"
    hide hy_dark
    hide bg49
    show fef6
    with fastdissolve1 #비se
    play sound "soundeffects/rain.ogg" fadein 0.1
    voice ""
    나 "“좋아―――”"

    "아주 잠깐, '좋아해'라고 단정지으려던 한 마디가 급히 방향을 선회한다. "
    stop sound fadeout 0.1
    hide fef6 with fastdissolve1
    나 "“―――하는 것 같아.”"
    show bg49
    show hy_dark 5 at ch3
    with dissolve
    voice "voices/he78.ogg"
    현지 "“정말요? 특별한 이유라도 있어요?”"
    voice ""
    나 "“…… 그러게.”"
    show hy_dark 14 at ch3 with chdissolve
    voice "voices/he79.ogg"
    현지 "“흐음, 자기도 모르게 좋아하게 되었다, 같은 건가요?”"
    voice ""
    나 "“그런가 봐.”"

    "현지는 우산 아래에서 나누는 시시콜콜한 이야기들이 마냥 좋은지 내가 집에 도착할 때까지도 웃음을 얼굴에서 거두지 않았다. "
    hide hy_dark 14
    hide bg49
    with dissolve
    voice "voices/he80.ogg"
    현지 "“그럼 선배, 다음에 봐요~”"
    voice ""
    나 "“고마워. 조심해서 들어가.”"
    stop music fadeout 3.0
    #*******************************
    $ renpy.pause(3, hard=True)
    play music "sounds/bgm5.ogg" fadein 1.0
    show bg51 with dissolve
    "오랜만에 돌아온 집이었다. "
    "현관문을 열고 집 안으로 들어섰지만, 최근 들어 나를 자주 반겨주었던 샴푸 향 같은 건 어느 곳에서도 맡을 수 없었다. "
    "언젠가 들어 본 적 있던 욕실에서 새어 나오던 샤워기의 물줄기 소리도 들려오지 않았다. "
    "정적이었다. "
    "창틀을 경계로 밖에서 툭툭 들려오는 빗방울 소리만이 부족한 사운드를 미약하게나마 메꿔줄 뿐. "
    "무언가를 상실한 듯한 집안의 모습은 어째서인지 '비가 오니까'라는 설명으로는 부족할 정도로 무거운 회색을 띠고 있었다. "
    hide bg51 with dissolve
    "소녀가 보이지 않는다. "
    "소녀가 존재하지 않는다. "
    "혹시나 했던 바람은 역시나가 되어 집안을 가득 메웠다. "
    "나는 개수대에서 손을 씻고 나오다, 냉장고에 붙어 있던 레시피를 빤히 쳐다보았다. "

    #*******************************
    $ renpy.pause(1, hard=True)
    show fef5 with dissolve
    "소녀가 남긴 흔적이다. "
    "소녀가 남긴, 몇 안 되는 흔적. "
    "소녀가 사라진 이상, 내가 할 수 있는 일이라고는 그녀가 남긴 흔적을 이렇게 바라보는 것밖엔 없는 듯했다. "
    hide fef5 with dissolve
    show fef7 with dissolve
    "일방적인 관계다. "
    "소녀는 내가 어디 있는지 알고 있겠지만, 나는 소녀가 어디 있는지 알 수 없다. "
    "내가 소녀에게 연락을 취할 수 있는 방법도 없다. "
    "소녀가 어디로 사라진 건지, 나는 자그마한 실마리조차 갖고 있지 않았다. "
    "나의 의지와는 전혀 관계없이, 나는 다시금 소녀가 부재했던 일상으로 돌아온 것이었다. "
    hide fef7 with dissolve
    #*******************************
    $ renpy.pause(3, hard=True)
    show fef5 with dissolve
    "냉장고를 열자 남아있던 식재료가 눈에 들어왔다. "
    "떼어낸 레시피가 적힌 메모를 빤히 바라보며, 오랜만에 집에서의 식사를 준비했다. "
    "1인분 치의 요리를 하는 것도 오랜만이었다. "
    "익숙하지 않을 거라 생각했는데, 혼자 먹을 만큼의 요리를 하는 건 신기하리만치 익숙했다. "
    "일주일씩이나 맛없는 병원 밥을 먹어서 뭐든 먹으면 맛있을 줄 알았는데, 소녀가 남겨둔 레시피로 만든 요리는 그저 그랬던 것 같다. "
    hide fef5 with dissolve
    "식사를 마친 뒤, 나는 침대에 누워 멍하니 빗소리에 귀를 기울였다. "
    "그리 특별할 것도 없이 느껴졌다. "
    "여름 방학도 이젠 열흘 정도밖에 남아있지 않았다. "
    "그동안 나는 무엇을 해야 할까. "
    "빗소리를 들으며, 나는 차분히 생각에 잠겼다. "

    #*******************************
    $ renpy.pause(3, hard=True)
    show fef8 with dissolve
    play sound ["soundeffects/rain.ogg","soundeffects/rain.ogg","soundeffects/rain.ogg","soundeffects/rain.ogg","soundeffects/rain.ogg","soundeffects/rain.ogg","soundeffects/rain.ogg","soundeffects/rain.ogg","soundeffects/rain.ogg"] fadein 1.0
    "집에서 빗소리를 듣는 동안, 이따금 잊고 있었던 과거의 기억들이 연기처럼 피어올랐다 사라졌다. "
    "떨어지는 현지를 겨우 받아냈던 그날, 정신을 잃으며 보았던 기억들이 짝을 이루고자 자아내는 향기 같기도 했다. "
    "과거의 어딘가에서, 누군가가 나를 부르고 있었다. "
    "그런데 이상하게도, 그 청각적 감각은 머릿속에서 변하고 변해서, 몸이 떨릴 만큼 아련한 그 느낌은 언제나 소녀에게로 귀결될 뿐이었다. "
    "아무런 연관도 없어야할 그 이질적인 두 감각의 얽힘은, 분명 내 머릿속에 소녀의 흔적이 가득 남아있다는 증거였을 것이다. "
    stop sound fadeout 1.0
    hide fef8 with dissolve
    "―――라고, 그렇게 생각할 수밖에 없었다. "
    show wone with dissolve
    "그 너머에 있을 우연의 우연까지는, 생각의 끝자락조차 닿지 않았던 것이다. "
    hide wone with dissolve
    stop music fadeout 3.0
    #*******************************
    $ renpy.pause(3, hard=True)
    play music "soundeffects/rain.ogg" fadein 1.0
    show fef5 with dissolve
    "그 뒤로 비는 사흘 정도 더 내렸다. "
    "알아낸 것이 몇 가지 있었다. "
    "첫째로, 나는 소녀가 남겨둔 레시피에 쓰인 음식을 좋아하는 게 아니라는 것. "
    "둘째로, 나는 비 내리는 날을 좋아했던 게 아니었다는 것. "
    stop music fadeout 3.0
    hide fef5 with dissolve
    "내가 좋아했던 건, 그러는 사이에 곁에 있어 주었던 소녀라는 것을. "
    "나는 뒤늦게 알 수 있었다. "

    #*******************************
    $ renpy.pause(3, hard=True)
    show lbox2 at setposition
    show bg50 at bgeffect2 behind lbox2
    with dissolve
    play music "sounds/bgm4.ogg" fadein 1.0
    "비가 그친 거리를 걷고 있었다. "
    "더위는 완전히 걷혀, 아직 가을이 오지 않았다 뿐이지 명목상으로만 여름을 유지하고 있는 것 같았다. "
    "신호등 앞에 서서는, 아무도 없을 옆을 습관처럼 바라보았다. "
    "길을 걸으면서 문득 옆을 바라보는 버릇이 생겨버린 모양이었다. "
    hide bg50
    hide lbox5
    with dissolve
    show humrepeat_ with dissolve
    "좋지 않은 버릇이네, 라고 생각하며, 나는 학교를 향해 계속 발걸음을 옮겼다. "
    $ renpy.pause(1, hard=True)
    hide humrepeat_ with dissolve
    #*******************************
    $ renpy.pause(3, hard=True)
    "아직 개학까지는 열흘 정도가 남았을 학교를 찾아온 건, 개학하고 있을 학예제 준비를 마무리할 겸 텔레이도스코프를 확인하기 위해서였다. "
    "지금으로부터 30분 전, 평소와 같은 요란한 이모티콘이 치렁치렁 섞인 문자 메시지를 받은 나는 서머 카디건을 대충 걸치고 학교로 걸어온 것이었다. "
    show bg52 with dissolve
    "2층 복도 맨 끝에 위치한 오컬트부 부실로 들어서자, 나를 기다리고 있던 현지가 내게 반가이 인사를 건넸다. "
    "내가 병원에 있는 동안 부실은 학예제를 위한 단장을 어느 정도 끝마치고 마무리 단계만을 남겨 둔 것으로 보였다. "

    나 "“이걸 혼자서 다 한 거야? 나 퇴원할 때까지 기다리지 그랬어.”"
    show lbox1 at setposition
    show hy_dark_ 17 at ch6 behind lbox1
    with chdissolve
    voice "voices/he81.ogg"
    현지 "“퇴원하고 나서도 무리하지 말라고 병원에서 그랬잖아요.”"
    voice ""
    나 "“그래도 부실 꾸미는 것 정도는 무리 없이 할 수 있는데.”"
    voice "voices/he82.ogg"
    현지 "“저도 부실 꾸미는 것 정도는 혼자서도 무리 없이 할 수 있다고요.”"
    hide hy_dark_ with chdissolve
    voice ""
    "상대편의 체크메이트를 도와주는 듯한 대화의 흐름이었다. "
    "할 말이 깨끗하게 없어진 나는 그냥 현지를 따라 부스 꾸미는 걸 마저 마무리하기 시작했다. "
    show hy_dark_ 3 at ch6 behind lbox1 with chdissolve
    voice "voices/he83.ogg"
    현지 "“아, 선배. 그 유령은 어떻게 됐어요? 지금도 옆에 있어요?”"
    voice ""
    나 "“아니, 없어.”"
    show hy_dark_ 18 at ch6 behind lbox1 with chdissolve
    voice "voices/he84.ogg"
    현지 "“그럼 오늘은 혼자 온 거였네요.”"
    voice ""
    나 "“응. 근데 앞으로도 없을 것 같아.”"
    show hy_dark_ 5 at ch6 behind lbox1 with chdissolve
    voice "voices/he85.ogg"
    현지 "“네? 벌써 성불시키기라도 한 거예요?”"
    voice ""
    나 "“그게…… 사라졌어. 집에 돌아와도 안 보이더라고.”"
    show hy_dark_ 6 at ch6 behind lbox1 with chdissolve
    voice "voices/he86.ogg"
    현지 "“말도 안 돼. 분명 보이지는 않았지만 둘이 엄청 친해 보였는데…….”"
    show black at setposition with dissolve
    voice ""
    "거짓말 같다며 나를 바라보는 현지에게, 나는 며칠간의 추측이 반쯤 뒤섞인 이야기를 털어놓았다. "

    나 "“어쩌면 그때 E구역에서 나랑 떨어지기로 마음먹었던 건 아닐까 생각해.”"
    hide black
    show hy_dark_ 11 at ch6 behind lbox1
    with dissolve
    voice "voices/he87.ogg"
    현지 "“왜요? 거기서 무슨 일이라도 있었어요?”"
    voice ""
    나 "“글쎄, 왜 그랬는지는 잘 모르겠지만. 그런 이야기를 했거든. 자신은 살인자였음에 틀림 없다고.”"
     
    voice "voices/he88.ogg"
    현지 "“살인자요?”"
    voice ""
    나 "“응. 살인자. 그리고 아마, 그 연쇄 살인범이 그곳에서 발견되지 않았던 것도, 그 유령 여자애가 시체를 처리했다고밖에는 다른 생각이 안 들어.”"
    voice "voices/he89.ogg"
    현지 "“그, 그럼 그때 주변이 새까맣게 타 있었던 이유도…….”"
    voice ""
    나 "“맞아. 화마가 다 태워버린 거라고 하면 되려나. 그래서인 것 같아.”" 
    나 "“말없이 사라진 이유도 내가 더는 살인귀인 자신을 보지 않았으면 해서 나의 앞에서 사라진 게 아닐까, 그렇게 생각해…….”" 
    나 "“그나저나, 보이지도 않았는데 친해 보였다는 건 무슨 말이야.”"
    show hy_dark_ 3 at ch6 behind lbox1 with chdissolve
    voice "voices/he90.ogg"
    현지 "“아, 그건…… 선배는 그런 적 없어요?”"
    voice ""
    나 "“없는데.”"
    show hy_dark_ 14 at ch6 behind lbox1 with chdissolve
    voice "voices/he91.ogg"
    현지 "“둔감하시네요, 선배.”"
    show black at setposition with dissolve
    voice ""
    "그렇게 말하니 다시 할 말이 없어졌다. "
    hide black
    hide hy_dark_
    with dissolve
    나 "“어쨌거나, 이제 텔레이도스코프로 유령을 없앨 방법은 고민 안 해도 될 것 같아.”"
    show hy_dark_ 11 at ch6 behind lbox1 with chdissolve
    voice "voices/he92.ogg"
    현지 "“정말요?”"
    voice ""
    나 "“뭐…… 유령도 사라졌으니까.”"
    show black at setposition behind leaf
    show leaf
    with dissolve
    "이렇게 아무렇지도 않게 이야기해도 되는 걸까, 하는 의구심이 들긴 했다. "
    "현지도 그런 이야기를 하는 나를, 조금은 의아한 얼굴로 바라보고 있었다. "
    hide leaf with dissolve
    나 "“그런데 말야, 그때 유령을 없애기 위해서도 출력이 더 필요하다고 했었잖아.”"
    hide black
    show hy_dark_ 7 at ch6 behind lbox1
    with dissolve
    voice "voices/he93.ogg"
    현지 "“아, 헤헤…… 그것도 거짓말이었어요. 아직 유령을 없앨 공식이 완성되지 않은 건 맞는데, 출력은 충분했거든요.”"
    voice ""
    나 "“뭐야, 그런 건 솔직하게 이야기해도 되지 않았어?”"

    voice "voices/he94.ogg"
    현지 "“그럼 텔레이도스코프를 설치할 장소를 찾는 일에 흥미가 떨어질지도 모르잖아요. 그럼 계획이 틀어지는 거였다고요.”"
    voice ""
    나 "“철두철미했구만.”"
    show hy_dark_ 8 at ch6 behind lbox1 with chdissolve
    voice "voices/he95.ogg"
    현지 "“헤헤헤…… 으음, 죄송해요 선배…….”"
    voice ""
    나 "“아, 아냐. 그러라고 이런 이야기 꺼낸 건 아닌데.”"
    show black at setposition with dissolve
    "갑자기 얼굴을 울상으로 물들이는 현지에게, 나는 다급히 수습의 말을 건넸다. "
    "정말이지, 그런 얼굴을 하면 또 뭐라 할 말이 없어지잖아. "

    나 "“부스 예쁘네.”"
    hide black
    show hy_dark_ 12 at ch6 behind lbox1
    with dissolve
    voice "voices/he96.ogg"
    현지 "“정말요?”"
    
    "다행히도 현지는 금세 표정을 펴고선, 자신이 꾸민 부스를 뿌듯한 표정을 지으며 둘러보았다. "
    "현지를 따라 부스를 둘러보던 나의 시선이 인형 진열대에 고정된다. "
    show hy_dark_ 13 at ch6 behind lbox1 with chdissolve
    "그냥 봤을 땐 잘 몰랐는데, 이렇게 가지런히 진열해 놓고 보니 현지가 만든 인형과 내가 만든 인형이 구분되는 것 같아 보이기도 했다. "
    "서투른 마감과 약간씩 삐뚤어진 이목구비의 인형은 분명 손재주 부족한 어떤 후배가 만든 것이겠지. "

    나 "“근데 인형은 내가 만든 게 더 예쁜 것 같은데.”"
    show hy_dark_ 6 at ch6 behind lbox1 with chdissolve
    voice "voices/he97.ogg"
    현지 "“저, 전혀요? 어느 면에서요?”"

    voice ""
    "자신은 전혀 납득 못 하겠다는 듯, 현지는 강한 부정의 의사를 표했다. "

    나 "“내가 만든 인형이랑 네가 만든 인형, 딱 봐도 둘 중에 내가 만든 게 더 예쁘잖아.”"
    show hy_dark_ 11 at ch6 behind lbox1 with chdissolve
    voice "voices/he98.ogg"
    현지 "“선배, 미적 감각이 부족하시네요.”"
    voice ""
    나 "“아까 전까지 네가 꾸민 부스 예쁘다고 해준 사람한테 그게 뭐야.”"
    show hy_dark_ 19 at ch6 behind lbox1 with chdissolve
    voice "voices/he99.ogg"
    현지 "“그, 그럼 내기할래요? 누구 인형이 더 잘 팔리는지…….”"
    
    voice ""
    "약간은 상기된 현지의 얼굴에서는 묘한 승부욕이 느껴지고 있었다. "
    "자신의 미적 감각에 자부심을 갖고 있었던 걸까. "
    "그건 그런데, 왜 하필 이번에도 내기인 거지. "
    "단순한 승부욕이라 생각할 수도 있겠지만, 약간은 의아하다는 생각이 들기도 했다. "
    show hy_dark_ 3 at ch6 behind lbox1 with chdissolve
    나 "“내기라고 하면, 뭘 걸 건데?”"
    show hy_dark_ 14 at ch6 behind lbox1 with chdissolve
    voice "voices/he100.ogg"
    현지 "“진 사람이 이긴 사람 소원 하나 들어주기 어때요?”"
    voice ""
    나 "“…… 안 할래.”"
    voice "voices/he101.ogg"
    현지 "“선배 지금 질까봐 그러는 거 맞죠?”"
    voice ""
    나 "“자신이 없어서 그래. 질 자신이…… 여하튼 넌 다른 사람 앞에서는 함부로 내기 이야기 꺼내지 마라.”"
    show hy_dark_ 17 at ch6 behind lbox1 with chdissolve
    voice "voices/he102.ogg"
    현지 "“다른 사람한테는 내기하자고 안 하거든요?”"
    voice ""
    나 "“뭐야, 그럼 여태껏 나한테만 그런 이야기 꺼냈던 거였어?”"
    show grey_lbox4 with fastdissolve1
    "약간은 농담조로 꺼낸 이야기였는데, 의외로 현지는 순순히 고개를 끄덕였다. "
    "뭐지, 나 호구라도 잡혔던 건가. "

    나 "“뭐야, 왜 나한테만 그러는 건데.”"
    show greylbox4 with fastdissolve1
    voice "voices/he103.ogg"
    현지 "“음…… 그건…… 비밀이에요.”"

    voice ""
    "뒤로 한 발짝, 발걸음을 물리며 현지가 말꼬리를 내렸다. "
    show black at setposition with fastdissolve1
    나 "“그렇게 말하면 내가 호구 잡힌 것 같다는 생각을 안 할 수가 없잖냐.”"
    hide black
    hide greylbox4
    hide grey_lbox4
    show hy_dark_ 8 at ch6 behind lbox1
    with dissolve
    voice "voices/he104.ogg"
    현지 "“그, 그런 건 아니거든요.”"

    voice ""
    "당황한 듯 다시 말꼬리를 올리는 현지. "
    "그러고선, 현지는 혼잣말처럼 무언가를 중얼거렸다. "
    show black at setposition with dissolve
    "평범한 장소에서였다면 들을 수 없을 크기의 목소리였겠지만, 들리는 소리라고는 단 두 사람의 숨소리와 심장박동뿐인 공간에서는 또렷이 귀에 닿을 정도의 목소리가 나에게 들려왔다. "
    show fef9 with dissolve
    voice "voices/he105.ogg"
    현지 "“그래야 다음에도 자연스럽게 말을 걸 수 있으니까―――”"

    voice ""
    "아무래도 현지는 자신의 목소리가 생각보다 컸다는 것을 눈치채지 못한 모양이었다. "
    hide fef9 with dissolve
    "어쩌면 자신의 심장박동에 말소리가 묻혀버린 걸지도 모르겠다. "
    "자신이 혼잣말처럼 내뱉은 말이 나에게 닿은 줄도 모르고 눈동자를 연신 깜빡이고 있는 현지를 바라보며, 나는 그만 머쓱한 웃음을 터뜨려 버렸다. "
    hide black
    show hy_dark_ 17 at ch6 behind lbox1 with chdissolve
    voice "voices/he106.ogg"
    현지 "“그래서 내기는 안 할 건가요?”"
    voice ""
    나 "“됐어. 학예제 끝나면 내가 저녁이나 살 테니까.”"
    show hy_dark_ 13 at ch6 behind lbox1 with chdissolve
    voice "voices/he107.ogg"
    현지 "“정말이죠?”"
    voice ""
    나 "“아, 으응…….”"
    hide hy_dark_
    hide lbox1
    hide bg52
    with dissolve
    "깜빡이던 현지의 눈동자가 부담스럽게 반짝이기 시작해서였을까. "
    "부실을 꾸미는 일도 다 끝났기에, 나는 슬그머니 문을 열고 복도로 발걸음을 내디뎠다. "
    stop music fadeout 3.0
    $ persistent.scene5 = 1
    #$ renpy.free_memory()
    jump chapter6_pause
    #*******************************

label chapter6_pause:
    $ renpy.pause(3, hard=True)
    jump chapter6

