@echo off
chcp 65001 > nul
title 中文学习软件 - 高级启动器
color 0a

:MENU
cls
echo.
echo     ████████████████████████████████████
echo     █                                  █
echo     █        中文学习软件 v1.0          █
echo     █      Chinese Learning Software    █
echo     █                                  █
echo     ████████████████████████████████████
echo.
echo     [1] 启动学习软件
echo     [2] 运行功能测试
echo     [3] 查看使用说明
echo     [4] 查看描红功能说明
echo     [5] 检查系统环境
echo     [6] 备份学习数据
echo     [7] 退出程序
echo.
set /p choice=请选择操作 (1-7): 

if "%choice%"=="1" goto START_APP
if "%choice%"=="2" goto RUN_TEST
if "%choice%"=="3" goto SHOW_HELP
if "%choice%"=="4" goto SHOW_TRACE_HELP
if "%choice%"=="5" goto CHECK_ENV
if "%choice%"=="6" goto BACKUP_DATA
if "%choice%"=="7" goto EXIT
goto MENU

:START_APP
cls
echo [信息] 正在启动中文学习软件...
echo.
python --version > nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python环境！请先安装Python 3.6+
    pause
    goto MENU
)
python main.py
if errorlevel 1 (
    echo.
    echo [错误] 程序运行出错！
    pause
)
goto MENU

:RUN_TEST
cls
echo [信息] 运行功能测试...
echo.
python test.py
echo.
pause
goto MENU

:SHOW_HELP
cls
echo [信息] 打开使用说明...
start 使用说明.html
goto MENU

:SHOW_TRACE_HELP
cls
echo [信息] 打开描红功能说明...
start 描红功能说明.md
goto MENU

:CHECK_ENV
cls
echo [信息] 检查系统环境...
echo.
echo Python版本:
python --version 2>nul || echo [警告] Python未安装或未添加到PATH
echo.
echo 当前目录:
cd
echo.
echo 文件列表:
dir *.py *.db *.html *.bat 2>nul
echo.
pause
goto MENU

:BACKUP_DATA
cls
echo [信息] 备份学习数据...
echo.
if exist "chinese_words.db" (
    set backup_name=backup_chinese_words_%date:~0,4%%date:~5,2%%date:~8,2%_%time:~0,2%%time:~3,2%%time:~6,2%.db
    copy "chinese_words.db" "%backup_name%" > nul
    echo [成功] 数据已备份为: %backup_name%
) else (
    echo [警告] 未找到数据库文件，可能还未创建
)
echo.
pause
goto MENU

:EXIT
cls
echo.
echo 感谢使用中文学习软件！再见！
echo.
timeout /t 2 > nul
exit