#!/usr/bin/env python3
"""A tiny macOS eye-care reminder without Tkinter dependencies."""

from __future__ import annotations

import random
import shutil
import subprocess
import sys
import time
from dataclasses import dataclass


DEFAULT_INTERVAL_MINUTES = 20


@dataclass(frozen=True)
class Reminder:
    title: str
    body: str


REMINDERS = [
    Reminder("眨眨眼", "慢慢眨眼 10 次，让眼表重新湿润一下。"),
    Reminder("打个呵欠", "试着打 1-2 个呵欠，泪液会更容易分泌。"),
    Reminder("远眺一下", "看向 6 米外 20 秒，顺便放松肩颈。"),
    Reminder("闭眼休息", "轻轻闭眼 15 秒，不要用力挤眼睛。"),
    Reminder("喝口水", "补一点水，空气干的时候眼睛也更容易累。"),
]


def apple_script_quote(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def notify(reminder: Reminder) -> None:
    if not shutil.which("osascript"):
        print(f"\n{reminder.title}: {reminder.body}\a", flush=True)
        return

    title = apple_script_quote(reminder.title)
    body = apple_script_quote(reminder.body)
    script = (
        f"display notification {body} with title {title}\n"
        f"display dialog {body} with title {title} buttons {{\"好\"}} "
        'default button "好" giving up after 20'
    )
    subprocess.run(["osascript", "-e", script], check=False)


def parse_interval_minutes(args: list[str]) -> int:
    if len(args) < 2:
        return DEFAULT_INTERVAL_MINUTES

    try:
        minutes = int(args[1])
    except ValueError:
        print(f"无法识别间隔：{args[1]!r}，将使用默认 {DEFAULT_INTERVAL_MINUTES} 分钟。")
        return DEFAULT_INTERVAL_MINUTES

    return max(1, minutes)


def countdown(seconds: int) -> None:
    while seconds > 0:
        minutes_left, seconds_left = divmod(seconds, 60)
        print(f"\r下次护眼提醒：{minutes_left:02d}:{seconds_left:02d}  Ctrl+C 退出", end="")
        sys.stdout.flush()
        time.sleep(1)
        seconds -= 1
    print()


def main() -> None:
    interval_minutes = parse_interval_minutes(sys.argv)
    interval_seconds = interval_minutes * 60

    print("护眼提醒已启动。")
    print(f"提醒间隔：{interval_minutes} 分钟")
    print("你可以把终端窗口放到一边，按 Ctrl+C 退出。")

    try:
        while True:
            countdown(interval_seconds)
            notify(random.choice(REMINDERS))
    except KeyboardInterrupt:
        print("\n护眼提醒已退出。")


if __name__ == "__main__":
    main()
