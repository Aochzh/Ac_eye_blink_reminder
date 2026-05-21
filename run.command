#!/bin/zsh
cd "$(dirname "$0")"
echo "护眼提醒启动中。按 Ctrl+C 可以退出。"
/usr/bin/env python3 eye_blink_reminder.py
