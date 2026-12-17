#!/usr/bin/env python3
"""Kiểm duyệt toàn bộ ngân hàng đề Tin học trẻ Bảng D1 (tht-d1/data/bank.js)."""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANK_JS = os.path.join(ROOT, "tht-d1", "data", "bank.js")

FORBIDDEN_WORDS = [
    r"\bgame\b",
    r"\bgames\b",
    r"\bhot\b",
    r"\bđập\b",
    r"\bbắn\b",
    r"\bném\b",
    r"\btrộm\b",
    r"\blậu\b",
    r"\bchatgpt\b",
    r"\bopenai\b",
    r"\bclaude\b",
    r"\bgemini\b",
    r"\bcopilot\b",
]

# Danh sách tiêu đề và cụm từ cốt truyện đặc trưng của đề nguồn để chống trùng lặp
SOURCE_TITLES = [
    "chinh phục đường đua",
    "đoán từ tiếng việt",
    "nhận biết đồ vật",
    "điều khiển ô tô tự lái",
    "nhận biết các con vật",
    "đoán tên đồ vật",
    "phân biệt rau củ quả",
    "ngã tư đường phố",
    "vượt mê cung",
    "học từ vựng tiếng anh",
    "lễ hội pháo hoa quốc tế đà nẵng",
    "mô phỏng hướng dẫn sử dụng tàu điện metro",
    "robot vận chuyển hàng",
    "trò chơi bi-a",
    "tập gõ bàn phím",
    "mô tả chuyển động của quả bóng",
    "mèo leo núi",
    "nhảy qua vực sâu",
    "ô tô thu gom rác",
    "đua xe",
    "chạy đua học toán",
    "cá bơi dưới nước",
    "cổ vũ chạy đua",
    "bút vẽ tự do",
    "trắc nghiệm con vật",
    "đoán số",
    "nối ô chữ",
    "luyện gõ phím ở hàng cơ sở",
    "giải toán nhanh",
    "hứng táo có cấp độ",
    "flappy bird",
    "chạy tiếp sức",
]

REQUIRED_FIELDS = [
    "code", "title", "topic", "level", "levelLabel", "duration", "submitFile",
    "templateType", "story", "part1", "part2", "sprites", "backdrops",
    "rubric", "creativityCriteria", "answerGuide", "params"
]

VALID_LEVELS = {"easy": "Dễ", "medium": "Trung bình", "hard": "Nâng cao"}
VALID_TEMPLATES = {"collect", "catch", "quiz", "clicker", "avoid_goal", "draw_stage"}


def load_bank():
    raw = open(BANK_JS, "r", encoding="utf-8").read()
    m = re.search(r"D1_BANK\s*=\s*(\[.*\])\s*;", raw, re.S)
    if not m:
        raise ValueError("Không tìm thấy mảng D1_BANK trong tht-d1/data/bank.js")
    return json.loads(m.group(1))


def collect_strings(obj):
    if isinstance(obj, str):
        return [obj]
    if isinstance(obj, list):
        out = []
        for x in obj:
            out.extend(collect_strings(x))
        return out
    if isinstance(obj, dict):
        out = []
        for v in obj.values():
            out.extend(collect_strings(v))
        return out
    return []


def normalize(text):
    return re.sub(r"\s+", " ", text.strip().lower())


def main():
    errors = []
    try:
        bank = load_bank()
    except Exception as e:
        print(f"LỖI ĐỌC NGÂN HÀNG: {e}")
        sys.exit(1)

    if len(bank) < 60:
        errors.append(f"Tổng số đề phải >= 60, hiện có {len(bank)}")

    level_counts = {"easy": 0, "medium": 0, "hard": 0}
    seen_codes = set()
    seen_titles = set()
    seen_stories = set()

    for idx, item in enumerate(bank, 1):
        prefix = f"[{idx}:{item.get('code', '?')}]"

        # 1. Đủ trường bắt buộc
        for f in REQUIRED_FIELDS:
            if f not in item or item[f] in (None, "", []):
                errors.append(f"{prefix} Thiếu hoặc rỗng trường bắt buộc '{f}'")

        code = str(item.get("code", "")).strip()
        title = str(item.get("title", "")).strip()
        level = item.get("level")

        # 2. Mã đề không trùng
        if code in seen_codes:
            errors.append(f"{prefix} Trùng mã đề '{code}'")
        seen_codes.add(code)

        # 3. Mức độ hợp lệ
        if level not in VALID_LEVELS:
            errors.append(f"{prefix} Mức độ không hợp lệ: '{level}'")
        else:
            level_counts[level] += 1
            if item.get("levelLabel") != VALID_LEVELS[level]:
                errors.append(f"{prefix} levelLabel không khớp level: {item.get('levelLabel')}")

        # 4. Template hợp lệ & thời gian 60 phút
        if item.get("templateType") not in VALID_TEMPLATES:
            errors.append(f"{prefix} templateType không hợp lệ: {item.get('templateType')}")
        if item.get("duration") != 60:
            errors.append(f"{prefix} Thời gian làm bài phải là 60 phút, hiện là {item.get('duration')}")

        # 5. Tên đề: 2-5 từ, IN HOA, không trùng
        words = [w for w in re.split(r"\s+", title) if w]
        if not (2 <= len(words) <= 5):
            errors.append(f"{prefix} Tên đề '{title}' có {len(words)} từ (yêu cầu 2-5 từ)")
        if title != title.upper():
            errors.append(f"{prefix} Tên đề '{title}' không viết IN HOA toàn bộ")
        norm_title = normalize(title)
        if norm_title in seen_titles:
            errors.append(f"{prefix} Trùng tên đề '{title}'")
        seen_titles.add(norm_title)

        # 6. Tổng điểm đúng 10.0
        rubric = item.get("rubric", [])
        if not isinstance(rubric, list) or len(rubric) < 3:
            errors.append(f"{prefix} Thang điểm cần ít nhất 3 mục")
        else:
            total = sum(float(r.get("maxPoints", 0)) for r in rubric)
            if abs(total - 10.0) > 1e-6:
                errors.append(f"{prefix} Tổng điểm thang chấm là {total}, yêu cầu đúng 10.0")
            for r in rubric:
                if float(r.get("maxPoints", 0)) <= 0:
                    errors.append(f"{prefix} Mục chấm có điểm <= 0: {r}")

        # 7. Kiểm tra cấu trúc danh sách
        if len(item.get("part1", [])) < 3:
            errors.append(f"{prefix} Phần 1 cần ít nhất 3 yêu cầu cụ thể")
        if len(item.get("part2", [])) < 2:
            errors.append(f"{prefix} Phần 2 cần ít nhất 2 gợi ý mở rộng")
        if len(item.get("sprites", [])) < 2:
            errors.append(f"{prefix} Cần ít nhất 2 nhân vật")
        if len(item.get("backdrops", [])) < 1:
            errors.append(f"{prefix} Cần ít nhất 1 phông nền")
        if len(item.get("creativityCriteria", [])) < 2:
            errors.append(f"{prefix} Cần ít nhất 2 tiêu chí sáng tạo")

        # 8. Không trùng cốt truyện nội bộ
        story_key = normalize(str(item.get("story", "")))[:80]
        if story_key in seen_stories:
            errors.append(f"{prefix} Câu chuyện mở đầu trùng lặp")
        seen_stories.add(story_key)

        # 9. Không có từ cấm trong bất kỳ trường văn bản nào
        all_text = "\n".join(collect_strings(item))
        for pat in FORBIDDEN_WORDS:
            m = re.search(pat, all_text, re.I)
            if m:
                errors.append(f"{prefix} Chứa từ cấm '{m.group(0)}'")

        # 10. Không trùng tiêu đề hoặc cốt truyện với đề nguồn
        for st in SOURCE_TITLES:
            if norm_title == st or st in norm_title:
                errors.append(f"{prefix} Tên đề '{title}' trùng với đề nguồn '{st}'")
        story_low = normalize(str(item.get("story", "")))
        for st in ["đại dương", "tàu điện metro", "dinh độc lập", "bùng binh", "ngã tư đường phố", "rau củ quả", "chinh phục đường đua", "pháo hoa quốc tế"]:
            if st in story_low or st in norm_title:
                errors.append(f"{prefix} Nội dung trùng bối cảnh đề nguồn ('{st}')")

    for lv, label in VALID_LEVELS.items():
        if level_counts[lv] < 20:
            errors.append(f"Mức '{label}' chỉ có {level_counts[lv]} đề (yêu cầu >= 20)")

    print(f"Đã kiểm tra {len(bank)} đề: Dễ={level_counts['easy']}, Trung bình={level_counts['medium']}, Nâng cao={level_counts['hard']}")
    if errors:
        print(f"PHÁT HIỆN {len(errors)} LỖI:")
        for e in errors[:50]:
            print("  -", e)
        sys.exit(1)
    else:
        print("ĐẠT 0 LỖI! Toàn bộ ngân hàng đề D1 hợp lệ.")


if __name__ == "__main__":
    main()
