#!/usr/bin/env python3
"""파일 또는 텍스트의 글자수, 단어수, 줄수를 분석하는 스크립트."""

import sys
import argparse
import json


def count_text(text: str) -> dict:
    """텍스트를 분석하여 통계를 반환한다."""
    lines = text.splitlines()
    # 공백 제외 글자수
    chars_no_space = len(text.replace(" ", "").replace("\n", "").replace("\t", ""))
    # 공백 포함 글자수
    chars_with_space = len(text)
    # 단어수 (공백 기준 분리)
    words = text.split()

    return {
        "chars_with_space": chars_with_space,
        "chars_no_space": chars_no_space,
        "words": len(words),
        "lines": len(lines),
    }


def format_result(stats: dict, source: str) -> str:
    """결과를 보기 좋게 포맷팅한다."""
    return (
        f"📊 [{source}] 분석 결과\n"
        f"  글자수 (공백 포함): {stats['chars_with_space']:,}\n"
        f"  글자수 (공백 제외): {stats['chars_no_space']:,}\n"
        f"  단어수: {stats['words']:,}\n"
        f"  줄수: {stats['lines']:,}"
    )


def main():
    parser = argparse.ArgumentParser(description="텍스트/파일 글자수 분석")
    parser.add_argument("target", nargs="?", help="파일 경로 또는 텍스트")
    parser.add_argument("--json", action="store_true", help="JSON 형식으로 출력")
    args = parser.parse_args()

    # stdin에서 읽기 (파이프 입력)
    if not sys.stdin.isatty() and not args.target:
        text = sys.stdin.read()
        source = "stdin"
    elif args.target:
        try:
            with open(args.target, "r", encoding="utf-8") as f:
                text = f.read()
            source = args.target
        except FileNotFoundError:
            # 파일이 아니면 텍스트로 처리
            text = args.target
            source = "text"
        except Exception as e:
            print(f"오류: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        print("사용법: word_count.py <파일경로 또는 텍스트>", file=sys.stderr)
        sys.exit(1)

    stats = count_text(text)

    if args.json:
        stats["source"] = source
        print(json.dumps(stats, ensure_ascii=False))
    else:
        print(format_result(stats, source))


if __name__ == "__main__":
    main()
