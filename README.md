# word-counter

Claude Code 스킬: 파일 또는 텍스트의 글자수, 단어수, 줄수를 분석합니다.

## 설치

```bash
claude skill add --from daht-mad/word-counter
```

## 사용법

Claude Code에서 다음과 같이 호출:
- "글자수 세줘"
- "몇 글자야"
- "단어수 세줘"
- `/word-counter`

파일 경로 또는 직접 텍스트 입력 모두 지원합니다.

## 직접 실행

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

## 출력 예시

```
📊 [example.txt] 분석 결과
  글자수 (공백 포함): 1,234
  글자수 (공백 제외): 987
  단어수: 256
  줄수: 42
```
