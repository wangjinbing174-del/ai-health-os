#!/usr/bin/env python3
"""Seed 14 days of 100% synthetic demo health data and render dashboards."""
from __future__ import annotations

import datetime
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEALTH_SCRIPT = ROOT / "scripts" / "health_db.py"
HEALTH_DB = ROOT / "数据" / "health.db"


def run_cmd(cmd: list[str]) -> None:
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if res.returncode != 0:
        print("STDOUT:", res.stdout)
        print("STDERR:", res.stderr)
        raise SystemExit(f"Command failed ({res.returncode}): {' '.join(cmd)}")


def main() -> None:
    print("[AI Health OS] Seeding synthetic 14-day demo dataset ...")
    if HEALTH_DB.exists():
        HEALTH_DB.unlink()

    settings = [
        ("height_cm", "身高", "175", "cm"),
        ("initial_weight_kg", "初始体重", "72.4", "kg"),
        ("target_weight_kg", "目标体重", "66.0", "kg"),
        ("calorie_target_kcal", "每日热量目标", "1800", "kcal"),
        ("protein_target_g", "每日蛋白目标", "120", "g"),
    ]
    for key, label, value, unit in settings:
        run_cmd([sys.executable, str(HEALTH_SCRIPT), "set-setting", "--key", key, "--label", label, "--value", value, "--unit", unit])

    start_date = datetime.date(2025, 11, 1)
    weights = [72.4, 72.2, 72.0, 71.9, 71.7, 71.8, 71.5, 71.3, 71.2, 71.0, 70.9, 70.7, 70.6, 70.4]
    for i, w in enumerate(weights):
        d = (start_date + datetime.timedelta(days=i)).isoformat()
        run_cmd([sys.executable, str(HEALTH_SCRIPT), "log-weight", "--date", d, "--kg", str(w), "--condition", "晨起空腹"])
        run_cmd([
            sys.executable, str(HEALTH_SCRIPT), "log-meal",
            "--date", d, "--meal-type", "早餐", "--food", "燕麦牛奶+水煮蛋2个+蓝莓",
            "--kcal", "450", "--protein", "28", "--carbs", "52", "--fat", "12",
        ])
        run_cmd([
            sys.executable, str(HEALTH_SCRIPT), "log-meal",
            "--date", d, "--meal-type", "午餐", "--food", "香煎鸡胸肉+杂粮饭+清炒西兰花",
            "--kcal", "680", "--protein", "52", "--carbs", "70", "--fat", "16",
        ])
        run_cmd([
            sys.executable, str(HEALTH_SCRIPT), "log-meal",
            "--date", d, "--meal-type", "晚餐", "--food", "番茄豆腐肥牛汤+生菜",
            "--kcal", "560", "--protein", "38", "--carbs", "34", "--fat", "22",
        ])
        if i % 2 == 0:
            wtype = ["上肢推力量训练", "下肢与核心力量训练", "上肢拉力量训练", "户外慢跑 5km"][(i // 2) % 4]
            run_cmd([
                sys.executable, str(HEALTH_SCRIPT), "log-workout",
                "--date", d, "--type", wtype, "--summary", f"完成{wtype}（45分钟，体感良好）", "--duration", "45",
            ])

    run_cmd([sys.executable, str(HEALTH_SCRIPT), "log-waist", "--date", "2025-11-01", "--cm", "84.0"])
    run_cmd([sys.executable, str(HEALTH_SCRIPT), "log-waist", "--date", "2025-11-14", "--cm", "82.2"])
    run_cmd([
        sys.executable, str(HEALTH_SCRIPT), "log-event",
        "--date", "2025-11-05", "--type", "补剂", "--item", "维生素D3", "--detail", "每日随午餐1粒（示例）",
    ])
    run_cmd([sys.executable, str(HEALTH_SCRIPT), "render-dashboard"])
    print("[AI Health OS] Done! Open 健康看板.html or 健康总览.md to preview.")


if __name__ == "__main__":
    main()
