import BD_Translation_System
import YD_Translation_System
import time

while True:
    print("------ 有道翻译&&百度翻译 ------")
    print("请选择翻译引擎: 1-百度翻译 2-有道翻译")
    select = input("您的选择为:")
    if int(select) == 1:
        print("您当前选择的选择为百度翻译")
        time.sleep(1)
        while True:
            BD_Translation_System.baidu_main()
            print("翻译完毕,是否继续翻译? 1-是 2-否")
            judge_exit = input("您的输入:")
            if int(judge_exit) == 2:
                print("已退出该系统")
                exit()
    elif int(select) == 2:
        print("您当前的选择为有道翻译")
        while True:
            YD_Translation_System.youdao_main()
            print("翻译完毕,是否继续翻译? 1-是 2-否")
            judge_exit = input("您的输入:")
            if int(judge_exit) == 2:
                print("已退出该系统")
                exit()
    else:
        print("您所选择的翻译引擎该系统暂不支持哟！")
        judge_Exit = input("扣1继续使用该系统,扣2退出该系统\n")
        print("请输入:")
        if int(judge_Exit) == 2:
            break

input("按下回车键退出……")