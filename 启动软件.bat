@echo off
chcp 65001 > nul
title 中文学习软件

echo ================================
echo     中文学习软件启动程序
echo ================================
echo.

REM 检查Python是否安装
python --version > nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python环境！
    echo 请先安装Python 3.6或更高版本
    echo 下载地址: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo [信息] Python环境检测正常
echo [信息] 正在启动中文学习软件...
echo.

REM 运行程序
python main.py

if errorlevel 1 (
    echo.
    echo [错误] 程序运行出错！
    echo 请检查错误信息或联系技术支持
    echo.
)

pause