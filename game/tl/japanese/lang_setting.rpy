init -1 python:  
    # 设置语言配置  
    config.language = "japanese"  # 默认语言  
      
    # 注册语言回调函数（如果需要自定义字体）  
    def japanese_language_callback():  
        gui.text_font = "tl/japanese/fonts/851tegaki.ttf"  
        gui.system_font = "tl/japanese/fonts/MPLUS1-Medium.ttf"  
      
    # 将回调函数添加到语言回调中  
    config.language_callbacks["japanese"] = [japanese_language_callback]

    print("Language setting:", config.language)  
    print("Available translations:", renpy.game.script.translator.languages)