#!/usr/bin/env python3
"""True-RNG & calendar helper for wenai-muse-life (stdlib only).

Subcommands:
  init-blindbox [--seed N] [--out FILE]
      Roll full hidden initialization blind-box (constitution, exact coef,
      awareness, libido archetype & exact base, grounded quirk, and all 14
      parts' potential / awareness state / effective stars).
  chance <prob_percent>
      Roll a percentage check in [0, 100] with OS entropy.
  calendar <YYYY-MM-DD> [--add-days N]
      Compute exact date, Chinese weekday, weekend flag, and offset date.
"""

import argparse
import datetime
import json
import random
import secrets
import sys

PARTS = [
    "阴蒂",
    "小穴",
    "子宫/宫口",
    "乳头/胸部",
    "后穴",
    "颈部",
    "嘴唇/舌头",
    "喉咙深处",
    "耳朵",
    "大腿内侧",
    "屁股",
    "腹部/下腹",
    "脚趾",
    "尿道",
]

OUTER_PARTS = {"颈部", "耳朵", "嘴唇/舌头", "腹部/下腹", "大腿内侧", "脚趾"}
DEEP_PARTS = ["小穴", "子宫/宫口", "阴蒂", "腹部/下腹"]
NO_INNATE_4STAR = {"尿道", "后穴"}

QUIRK_POOLS = {
    "无明显心结": [
        "成长背景普通健全，习惯把甜点最喜欢的一口留到最后",
        "成长背景普通健全，思考或紧张时会无意识转笔或抠杯垫",
        "成长背景普通健全，每天起床前必须赖床五分钟才清醒",
        "成长背景普通健全，喝热饮前总要先吹两下再小口试温",
    ],
    "轻量生活小忌讳": [
        "小时候被大型犬追过，路遇没牵绳的大狗会本能往身边人身后躲",
        "有点怕打雷和没路灯的窄巷子，但嘴上常故作镇定",
        "讨厌某种特定食材（如香菜/苦瓜），背后有一件搞笑的童年糗事",
        "重要汇报或考试前容易胃里发紧、轻微失眠",
        "方向感极差却爱逞强装作认识路，经常走错地铁口",
        "冬天手脚特别冰凉怕冷，被突然拿冰手碰会整个人一激灵",
    ],
    "现实轻微情感防备": [
        "曾被前一段感情冷处理过，格外讨厌吵架时对方玩消失或已读不回",
        "从小被夸懂事习惯自己硬扛，发烧或受委屈时第一反应总嘴硬说没事",
    ],
}

WEEKDAYS_CN = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]


def stars_str(level: int) -> str:
    return "—" if level <= 0 else "★" * level


def roll_blindbox(seed: int | None = None) -> dict:
    if seed is None:
        seed = secrets.randbits(32)
    rng = random.Random(seed)

    constitution = rng.choices(
        ["慢热深沉型", "局部天选型", "均衡自然型", "冰山钝感型", "反差易感型"],
        weights=[25, 25, 20, 15, 15],
        k=1,
    )[0]

    coef_ranges = {
        "慢热深沉型": (0.55, 0.70),
        "局部天选型": (0.85, 1.05),
        "均衡自然型": (0.90, 1.10),
        "冰山钝感型": (0.35, 0.50),
        "反差易感型": (1.15, 1.35),
    }
    lo, hi = coef_ranges[constitution]
    sensitivity_coef = round(rng.uniform(lo, hi), 2)

    awareness = rng.choices(
        ["部分自知型", "懵懂未知型", "纯白后天开发型"],
        weights=[40, 40, 20],
        k=1,
    )[0]

    libido_type = rng.choices(
        ["清淡偏弱型", "自然均衡型", "旺盛偏强型"],
        weights=[25, 45, 30],
        k=1,
    )[0]
    libido_ranges = {
        "清淡偏弱型": (15, 25),
        "自然均衡型": (30, 45),
        "旺盛偏强型": (50, 65),
    }
    libido_base = rng.randint(*libido_ranges[libido_type])

    quirk_type = rng.choices(
        ["无明显心结", "轻量生活小忌讳", "现实轻微情感防备"],
        weights=[40, 45, 15],
        k=1,
    )[0]
    quirk_detail = rng.choice(QUIRK_POOLS[quirk_type])

    # Assign innate potential levels (0..4) for all 14 parts
    potential = {p: 0 for p in PARTS}
    eligible_all = [p for p in PARTS if p not in NO_INNATE_4STAR]
    rng.shuffle(eligible_all)

    if constitution == "慢热深沉型":
        for p in PARTS:
            potential[p] = rng.choices([0, 1], weights=[60, 40])[0]
        deep_picks = rng.sample(DEEP_PARTS, k=rng.randint(1, 2))
        for p in deep_picks:
            potential[p] = 3
    elif constitution == "局部天选型":
        for p in PARTS:
            potential[p] = rng.choices([0, 1], weights=[40, 60])[0]
        hot_count = rng.randint(1, 2)
        for p in eligible_all[:hot_count]:
            potential[p] = rng.choices([3, 4], weights=[55, 45])[0]
    elif constitution == "均衡自然型":
        for p in PARTS:
            potential[p] = rng.choices([0, 1], weights=[45, 55])[0]
        potential[eligible_all[0]] = 3
        mid_count = rng.randint(2, 3)
        for p in eligible_all[1 : 1 + mid_count]:
            potential[p] = 2
    elif constitution == "冰山钝感型":
        for p in PARTS:
            potential[p] = rng.choices([0, 1], weights=[70, 30])[0]
    elif constitution == "反差易感型":
        for p in PARTS:
            potential[p] = 1
        hot_count = rng.randint(2, 3)
        for p in eligible_all[:hot_count]:
            potential[p] = rng.choices([3, 4], weights=[60, 40])[0]
        mid_count = rng.randint(2, 3)
        for p in eligible_all[hot_count : hot_count + mid_count]:
            potential[p] = 2

    # Ensure excluded taboo parts never start above 1 innately
    for p in NO_INNATE_4STAR:
        if potential[p] > 1:
            potential[p] = 0

    # Determine self-awareness state & initial effective stars per part
    outer_known_candidates = [p for p in OUTER_PARTS if potential[p] >= 2]
    rng.shuffle(outer_known_candidates)
    self_known_set = set()
    if awareness == "部分自知型":
        self_known_set = set(outer_known_candidates[: rng.randint(1, 2)])

    parts_table = []
    for p in PARTS:
        pot = potential[p]
        if awareness == "纯白后天开发型":
            state = "后天白纸"
            eff = 1 if pot >= 1 else 0
            progress = "未探索（开发0/3）"
        elif awareness == "懵懂未知型":
            if pot >= 3:
                state = "休眠潜质"
                eff = 1
                progress = "未探索（觉醒0/3）"
            else:
                state = "未知"
                eff = pot
                progress = "未探索"
        else:  # 部分自知型
            if p in self_known_set:
                state = "自知"
                eff = pot
                progress = "未探索"
            elif pot >= 3 and p not in OUTER_PARTS:
                state = "休眠潜质"
                eff = 1
                progress = "未探索（觉醒0/3）"
            else:
                state = "未知"
                eff = pot
                progress = "未探索"

        parts_table.append(
            {
                "part": p,
                "potential": stars_str(pot),
                "awareness_state": state,
                "effective": stars_str(eff),
                "progress": progress,
            }
        )

    return {
        "seed": seed,
        "constitution": constitution,
        "sensitivity_coef": sensitivity_coef,
        "awareness": awareness,
        "libido_type": libido_type,
        "libido_base": libido_base,
        "quirk_type": quirk_type,
        "quirk_detail": quirk_detail,
        "parts": parts_table,
    }


def roll_chance(prob_percent: float) -> dict:
    sys_rng = random.SystemRandom()
    val = round(sys_rng.uniform(0.0, 100.0), 2)
    return {
        "prob_percent": prob_percent,
        "roll": val,
        "hit": val < prob_percent,
    }


def check_calendar(date_str: str, add_days: int = 0) -> dict:
    dt = datetime.date.fromisoformat(date_str)
    target = dt + datetime.timedelta(days=add_days)
    wd = target.weekday()
    return {
        "input_date": dt.isoformat(),
        "add_days": add_days,
        "date": target.isoformat(),
        "weekday": WEEKDAYS_CN[wd],
        "is_weekend": wd >= 5,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="wenai-muse-life RNG & calendar helper")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init-blindbox")
    p_init.add_argument("--seed", type=int, default=None)
    p_init.add_argument("--out", type=str, default=None, help="Write JSON silently to file")

    p_ch = sub.add_parser("chance")
    p_ch.add_argument("prob", type=float, help="Trigger probability percentage (0-100)")

    p_cal = sub.add_parser("calendar")
    p_cal.add_argument("date", type=str, help="Date in YYYY-MM-DD")
    p_cal.add_argument("--add-days", type=int, default=0)

    args = parser.parse_args()

    if args.cmd == "init-blindbox":
        res = roll_blindbox(args.seed)
        payload = json.dumps(res, ensure_ascii=False, indent=2)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(payload + "\n")
            print(f"OK: seed={res['seed']} saved to {args.out}")
        else:
            print(payload)
    elif args.cmd == "chance":
        print(json.dumps(roll_chance(args.prob), ensure_ascii=False))
    elif args.cmd == "calendar":
        print(json.dumps(check_calendar(args.date, args.add_days), ensure_ascii=False))

    return 0


if __name__ == "__main__":
    sys.exit(main())
