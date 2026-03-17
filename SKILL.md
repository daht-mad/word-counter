---
name: word-counter
description: 파일 또는 텍스트의 글자수, 단어수, 줄수를 분석. "글자수 세줘", "몇 글자야", "word count", "단어수", "줄수 세줘" 등으로 호출. 파일 경로 또는 직접 텍스트 입력 모두 지원.
---

# Word Counter

텍스트/파일의 글자수(공백 포함/제외), 단어수, 줄수를 분석한다.

## 사용법

`scripts/word_count.py`를 실행하여 분석한다.

```bash
# 파일 분석
python3 scripts/word_count.py /path/to/file.txt

# 텍스트 직접 분석
python3 scripts/word_count.py "분석할 텍스트"

# JSON 출력
python3 scripts/word_count.py /path/to/file.txt --json

# 파이프 입력
cat file.txt | python3 scripts/word_count.py
```

## 워크플로우

1. 사용자가 파일 경로를 제공하면 → 스크립트에 파일 경로 전달
2. 사용자가 텍스트를 직접 입력하면 → 스크립트에 텍스트 전달
3. 결과를 사용자에게 보기 좋게 전달
