#STEAM

init -50:
    define config.steam_appid = 1173010
    define achievement.steam_position = "bottom right" 

init -2:
    define dissolvenew = Dissolve(0.2, alpha=False, time_warp=None)
    define gui.dialogue_text_xalign = 0.5
    define gui.font = "fonts/NanumSquareB.ttf"
    define config.gl2 = False
    if persistent.uilow == 1:
        define changedissolve = Dissolve(0.25)
    else:
        define changedissolve = Dissolve(0.5)
    if renpy.macintosh != True:
        define config.mouse = { 'default' : [ ('gui/cursor.png', 4, 5)] }



init -100 python:
    #config.image_cache_size = 32
    _game_menu_screen = "navi"
    config.gestures = { "w" : "game_menu", "s" : "hide_windows" , "n" : "quick_save" } #"e" : "log_show" , 
    #config.gestures = { "s" : "hide_windows" }
    #config.keymap['dismiss'].append('mouseup_3')
    #config.keymap['game_menu'].remove('mouseup_3')

init python:
    build.archive("skdjfs", "all") #scripts
    build.archive("iwirou", "all") #images
    build.archive("aouiwe", "all") #audios
    build.archive("vfjlkd", "all") #videos
    build.archive("fouifs", "all") #fonts

    # Put script files into the scripts archive.
    build.classify("game/**.rpy", "skdjfs")
    build.classify("game/**.rpyc", "skdjfs")

    # Put images into the images archive.
    build.classify("game/**.jpg", "iwirou")
    build.classify("game/**.png", "iwirou")

    build.classify("game/**.ogg", "aouiwe")

    build.classify("game/**.webm", "vfjlkd")

    build.classify("game/**.ttf", "fouifs")
    build.classify("game/**.otf", "fouifs")

init -1 python hide:
    
    config.name = "Flowers Blooming at the End of Summer"
    config.version = "1.6"
    
    # 기본 폰트: 나눔 고딕
    # 경로: 프로젝트폴더/tl/None/
    #style.default.font = "tl/None/NanumGothic.ttf"
    #style._default.font = "tl/None/NanumGothic.ttf"
    
    config.has_autosave = False
    config.autosave_on_quit = False
    config.autosave_on_choice = False

    config.window_icon = "gui/pcicon.png"
    
    #config.minimum_presplash_time = 1.6
    ## 개발자 도구를 활성화시킵니까? 게임이 배포되기 전에 False로 설정해서
    ## 사용자가 개발자툴을 이용하여 속임수를 쓰지 않도록 하세요.
    config.developer = False
    config.autosave_slots = 6

    #config.skip_delay = 35
    ## 화면 해상도를 제어합니다.

    config.screen_width = 1280
    config.screen_height = 720
    
    ## 렌파이가 창 모드에서 실행중일 때 표시할 창 제목을 제어합니다.

    config.window_title = u"여름의 끝에 피는 꽃"

    # 트레이스백 파일과 기타 디버그 기록에 적힐
    # 게임 이름과 버전을 입력합니다.
    

    #########################################
    # 테마

    ## 테마 기능은 게임의 겉모양을 꾸밀 때 사용됩니다.
    ## themes.roundrect은 둥근 모서리의 사각형을 사용하는 테마입니다.
    ##
    ## 테마 기능은 색상 체계를 꾸밀 수 있는 여러개의 매개변수를 취합니다.

    theme.tv(
        ## Theme: TV
        ## Color scheme: Favorite Jeans

        ## The color of an idle widget face.
        widget = "#383944",

        ## The color of a focused widget face.
        widget_hover = "#2c1c22",

        ## The color of the text in a widget.
        widget_text = "#dcdfd6",

        ## The color of the text in a selected widget. (For
        ## example, the current value of a preference.)
        widget_selected = "#ffffff",

        ## The color of a disabled widget face.
        disabled = "#000000",

        ## The color of disabled widget text.
        disabled_text = "#B6BFB9",

        ## The color of informational labels.
        label = "#ffffff",

        ## The color of a frame containing widgets.
        frame = "#573844",

        ## The background of the main menu. This can be a color
        ## beginning with '#', or an image filename. The latter
        ## should take up the full height and width of the screen.
        mm_root = "#b0b8ba",

        ## The background of the game menu. This can be a color
        ## beginning with '#', or an image filename. The latter
        ## should take up the full height and width of the screen.
        gm_root = "#b0b8ba",

        ## If this is True, the in-game window is rounded. If False,
        ## the in-game window is square.
        rounded_window = False,

        ## And we're done with the theme. The theme will customize
        ## various styles, so if we want to change them, we should
        ## do so below.
        )


    #########################################
    ## 아래의 설정들은 대사창을 이미지로 교체하여
    ## 대사나 나래이션이 표시되는 대사창을 꾸미도록 해줍니다.

    ## 대사창의 배경그림. Frame에서 두 숫자는
    ## 각각 좌우와 상하 경계의 크기를 뜻합니다.

    # style.window.background = Frame("frame.png", 12, 12)

    ## margin은 대사창의 배경 그림이 그려지지 않는
    ## 대사창 주변의 여백입니다.

    # style.window.left_margin = 6
    # style.window.right_margin = 6
    # style.window.top_margin = 6
    # style.window.bottom_margin = 6

    ## padding은 대사창 내부의 배경그림이 그려지는 공간
    ## 안 쪽에 들어가는 여백입니다.

    # style.window.left_padding = 6
    # style.window.right_padding = 6
    # style.window.top_padding = 6
    # style.window.bottom_padding = 6

    ## 빈 공간과 여백을 포함한 대사창의 최소 높이를 설정합니다.

    # style.window.yminimum = 250


    #########################################
    ## 메인 메뉴의 위치를 변경하는 설정입니다.

    ## 위치를 변경하는 방식:
    ## 디스플레이어블 내에서 앵커를 찾고, 화면에서 위치(pos)점을 찾습니다.
    ## 그 후 디스플레이어블을 위치시켜
    ## 앵커와 위치점을 같은 곳에 위치시킵니다.

    ## 앵커/pos 는 정수나 부동 소수점 숫자 형태로
    ## 지정할 수 있습니다. 정수는 왼쪽 위 모서리로부터
    ## 떨어져있는 픽셀 숫자로 처리됩니다. 부동 소수점이라면
    ## 그 숫자는 디스플레이어블이나 스크린의 비율로
    ## 해석됩니다.

    # style.mm_menu_frame.xpos = 0.5
    # style.mm_menu_frame.xanchor = 0.5
    # style.mm_menu_frame.ypos = 0.75
    # style.mm_menu_frame.yanchor = 0.5


    #########################################
    ## 아래의 설정들을 이용하면
    ## 렌파이에서 사용되는 기본 폰트를 꾸밀 수 있습니다.

    ## 기본 폰트.

    style.default.font = "fonts/NanumSquareB.ttf"
    #style._default.font = "fonts/NanumSquareB.ttf"
    ## 기본 글자 크기

    # style.default.size = 22
    
    ## 위의 설정은 일부 텍스트의 크기만을 변경합니다.
    ## 다른 버튼 텍스트들은 고유의 스타일로 설정되어 있습니다..

    #########################################
    ## 아래의 설정들을 이용하면 렌파이에서 사용되는 소리들을
    ## 변경할 수 있습니다.

    ## 게임에 효과음이 없다면 False로 설정하세요.

    #config.hw_video = True
    config.thumbnail_width = 430
    config.thumbnail_height = 242
    #config.voice_filename_format = "voices/{filename}.ogg"
    config.has_sound = True
    #config.emphasize_audio_channels = [ 'voice' ]
    #config.emphasize_audio_volume = 9.5
    ## 게임에 배경음악이 없다면 False로 설정하세요.

    config.has_music = True

    ## 게임에 음성이 있다면 True로 설정하세요.

    config.has_voice = True

    ## 버튼이나 이미지맵이 클릭될 때 재생하는 효과음.

    style.button.activate_sound = "soundeffects/click.ogg"
    style.imagemap.activate_sound = "soundeffects/click.ogg"
    style.image_button.activate_sound = "soundeffects/click.ogg"
    ## 게임 메뉴에 진입하거나 빠져나올 때 재생하는 효과음.

    #config.enter_sound = "soundeffects/click.ogg"
    #config.exit_sound = "soundeffects/click.ogg"

    ## 효과음 볼륨을 체크할 때 재생되는 샘플 효과음.

    config.sample_sound = "soundeffects/soundcheck.ogg"

    ## 사용자가 메인 메뉴에 있을 때 재생되는 음악.
    config.main_menu = "main_menu"
    config.main_menu_music = "sounds/main.ogg"

    #########################################
    ## 도움말

    ## 렌파이 메뉴에서 도움말 옵션을 설정할 수 있는 변수입니다.
    ## 다음과 같은 값을 입력할 수 있습니다.
    ## - 사용자에게 도움말을 표시할 때 호출되는 스크립트에 적힌 레이블.
    ## - 웹브라우저로 열리는 파일 이름. 기본 디렉토리가 기본 경로이다.
    ## - None : 도움말을 비활성화한다.
    config.help = None


    #########################################
    ## 화면 전환 효과

    ## 게임에서 게임 메뉴로 진입할 때 사용합니다.
    config.enter_transition = changedissolve

    ## 게임 메뉴에서 게임으로 돌아갈 때 사용합니다.
    config.exit_transition = changedissolve

    ## 게임 메뉴 내부의 스크린들을 표시할 때 사용합니다.
    config.intra_transition = changedissolve

    ## 메인 메뉴에서 게임 메뉴로 진입할 때 사용합니다.
    config.main_game_transition = changedissolve

    ## 게임에서 메인 매뉴로 돌아갈 때 사용합니다.
    config.game_main_transition = changedissolve

    ## 스플래시 스크린에서 메인 메뉴로 진입할 때 사용합니다.
    config.end_splash_transition = changedissolve

    ## 게임이 끝난 후 메인 메뉴로 진입할 때 사용합니다.
    config.end_game_transition = changedissolve

    ## 게임을 불러올 때 사용합니다.
    config.after_load_transition = changedissolve


    #config.window = "auto"
    ## 대사창이 나타날 때 사용합니다.
    config.window_show_transition = changedissolve
    
    ## 대사창이 사라질 때 사용합니다.
    config.window_hide_transition = changedissolve

    ## ADV 모드 텍스트 다음에 NVL 모드 텍스트를 표시할 때 사용합니다.
    config.adv_nvl_transition = changedissolve

    ## NVL 모드 텍스트 다음에 ADV 모드 텍스트를 표시할 때 사용합니다.
    config.nvl_adv_transition = changedissolve

    ## 예/아니오 창이 나타날 때 사용합니다.
    config.enter_yesno_transition = changedissolve

    ## 예/아니오 창이 사라질 때 사용합니다.
    config.exit_yesno_transition = changedissolve

    ## 다시보기 화면에 진입할 때 사용합니다.
    config.enter_replay_transition = changedissolve

    ## 다시보기 화면에서 나갈 때 사용합니다.
    config.exit_replay_transition = changedissolve

    ## 이미지 속성이 적힌 say문으로 이미지를 변경할 때 사용합니다.
    config.say_attribute_transition = changedissolve




    #########################################
    ## 게임 데이터가 저장되는 경로의 이름입니다.
    ## (이 경로는 지속 데이터를 init 코드에서 사용할 수 있도록
    ## 다른 init 블럭의 코드가 사용되기 전에 미리 설정되어야 합니다.)
python early:
    config.save_directory = "flowersblooming-1528623205"

init -1 python hide:
    #########################################
    ## 환경설정 기본값.

    ## 주의: 이 옵션은 게임을 실행할 때 처음 한 번만 계산하는 값들입니다.
    ## 값을 수정한 다음에 수정한 값을 다시 적용하려면
    ## game/saves/persistent 파일을 삭제하세요.

    ## 전체 화면 모드로 시작할까요?

    config.default_fullscreen = False

    ## 기본 글자 표시 속도로 초당 표시 글자 수.
    ## 0을 입력하면 글자가 한 번에 표시됩니다.

    config.default_text_cps = 60
    config.default_music_volume = 0.645 #0.45
    config.default_sfx_volume = 0.56
    config.default_voice_volume = 1.0
    ## 자동 진행 시간 설정의 기본값.

    config.default_afm_time = 10
    
    #########################################
    ## 아래에 기타 설정값을 입력할 수 있습니다.



## This section contains information about how to build your project into
## distribution files.


init python:
    #_window = True
    ## The name that's used for directories and archive files. For example, if
    ## this is 'mygame-1.0', the windows distribution will be in the
    ## directory 'mygame-1.0-win', in the 'mygame-1.0-win.zip' file.
    build.directory_name = "FlowersBlooming-1.0"

    ## The name that's uses for executables - the program that users will run
    ## to start the game. For example, if this is 'mygame', then on Windows,
    ## users can click 'mygame.exe' to start the game.
    build.executable_name = "flowersblooming"

    ## If True, Ren'Py will include update information into packages. This
    ## allows the updater to run.


    #플레이스토어
    #build.include_update = False
    build.google_play_key= "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAr67lpedRkAe9tOgMdP0z0MhNj5ToVG/NLWkfDmmrytRA9mcrd7vskeodrFVmF2GuLGhfSywd7jkHYXjHR8Usai0wHHAh/OTfar8WtpAuw60FN7nv7o2NsGTjfKUvWy7eypaQpBQE0QC8eClUXmaSPl+XOvnW8a+PsEvcU03a1j466KDBTqFZ6T0uUabS6c5hcWARD2TQ6kIEeaeap/zZyqwUsaqg3iJP7FYJxXtHVbqiBBQAQpwJo1uRaWUo1OwrqVST/b0y8Hx0qRyyltILfgcjyGY4VZw47l8YChCwyxm6fHOAf8R6xsOmOcflmb/IcOEcBu/ma/QpejEXyz1J0wIDAQAB"
    build.google_play_salt = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19)




    ## File patterns:
    ##
    ## The following functions take file patterns. File patterns are case-
    ## insensitive, and matched against the path relative to the base
    ## directory, with and without a leading /. If multiple patterns match,
    ## the first is used.
    ##
    ##
    ## In a pattern:
    ##
    ## /
    ##     Is the directory separator.
    ## *
    ##     Matches all characters, except the directory separator.
    ## **
    ##     Matches all characters, including the directory separator.
    ##
    ## For example:
    ##
    ## *.txt
    ##     Matches txt files in the base directory.
    ## game/**.ogg
    ##     Matches ogg files in the game directory or any of its subdirectories.
    ## **.psd
    ##    Matches psd files anywhere in the project.

    ## Classify files as None to exclude them from the built distributions.

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    ## To archive files, classify them as 'archive'.

    # build.classify('game/**.png', 'archive')
    # build.classify('game/**.jpg', 'archive')

    ## Files matching documentation patterns are duplicated in a mac app
    ## build, so they appear in both the app and the zip file.

    build.documentation('*.html')
    build.documentation('*.txt')
    