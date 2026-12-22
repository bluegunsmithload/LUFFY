from pathlib import Path
import re
import sys

readme = Path("README.md")
text = readme.read_text(encoding="utf-8")

removals = [
  "- [ ] **luffy/deepscaler/utils.py:45** - Implement OpenAI API client initialization\n",
  "- [ ] **luffy/deepscaler/utils.py:46** - Add proper authentication handling\n",
  "- [ ] **luffy/deepscaler/utils.py:47** - Implement exponential backoff retry logic for rate limits\n",
  "- [ ] **luffy/deepscaler/utils.py:48** - Add comprehensive error handling for different API errors\n",
  "- [ ] **luffy/deepscaler/utils.py:49** - Implement response parsing and validation\n",
  "- [ ] **luffy/verl/verl/protocol.py:114** - Implement batch dimension folding for efficient processing\n",
  "- [ ] **luffy/verl/verl/protocol.py:115** - Add validation for batch size compatibility\n",
  "- [ ] **luffy/verl/verl/protocol.py:116** - Handle edge cases where batch_size is not divisible by new_batch_size\n",
  "- [ ] **luffy/verl/verl/protocol.py:131** - Implement batch dimension unfolding functionality\n",
  "- [ ] **luffy/verl/verl/protocol.py:132** - Add support for variable batch dimensions\n",
  "- [ ] **luffy/verl/verl/protocol.py:134** - Handle non-tensor batch data reshaping properly\n"
]

replacements = [
  [
    "- [ ] **luffy/deepscaler/utils.py:50** - Add logging for API calls and errors\n",
    "- [ ] **luffy/deepscaler/utils.py:45** - Add logging for API calls and errors\n"
  ],
  [
    "- [ ] **luffy/deepscaler/utils.py:51** - Support batch processing for multiple prompts\n",
    "- [ ] **luffy/deepscaler/utils.py:46** - Support batch processing for multiple prompts\n"
  ],
  [
    "- [ ] **luffy/deepscaler/utils.py:52** - Add timeout configuration for API calls\n",
    "- [ ] **luffy/deepscaler/utils.py:47** - Add timeout configuration for API calls\n"
  ],
  [
    "- [ ] **luffy/deepscaler/utils.py:88** - Implement Vertex AI initialization and authentication\n",
    "- [ ] **luffy/deepscaler/utils.py:107** - Implement Vertex AI initialization and authentication\n"
  ],
  [
    "- [ ] **luffy/deepscaler/utils.py:89** - Configure safety settings for content generation\n",
    "- [ ] **luffy/deepscaler/utils.py:108** - Configure safety settings for content generation\n"
  ],
  [
    "- [ ] **luffy/deepscaler/utils.py:90** - Set up GenerativeModel with proper system instructions\n",
    "- [ ] **luffy/deepscaler/utils.py:109** - Set up GenerativeModel with proper system instructions\n"
  ],
  [
    "- [ ] **luffy/deepscaler/utils.py:91** - Implement retry logic with exponential backoff\n",
    "- [ ] **luffy/deepscaler/utils.py:110** - Implement retry logic with exponential backoff\n"
  ],
  [
    "- [ ] **luffy/deepscaler/utils.py:92** - Add comprehensive error handling for API access issues\n",
    "- [ ] **luffy/deepscaler/utils.py:111** - Add comprehensive error handling for API access issues\n"
  ],
  [
    "- [ ] **luffy/deepscaler/utils.py:93** - Handle rate limiting and quota management\n",
    "- [ ] **luffy/deepscaler/utils.py:112** - Handle rate limiting and quota management\n"
  ],
  [
    "- [ ] **luffy/deepscaler/utils.py:94** - Implement response validation and text extraction\n",
    "- [ ] **luffy/deepscaler/utils.py:113** - Implement response validation and text extraction\n"
  ],
  [
    "- [ ] **luffy/deepscaler/utils.py:95** - Add support for different generation configurations\n",
    "- [ ] **luffy/deepscaler/utils.py:114** - Add support for different generation configurations\n"
  ],
  [
    "- [ ] **luffy/verl/verl/protocol.py:117** - Optimize memory usage during tensor reshaping\n",
    "- [ ] **luffy/verl/verl/protocol.py:114** - Optimize memory usage during tensor reshaping\n"
  ],
  [
    "- [ ] **luffy/verl/verl/protocol.py:118** - Add support for different tensor types and shapes\n",
    "- [ ] **luffy/verl/verl/protocol.py:115** - Add support for different tensor types and shapes\n"
  ],
  [
    "- [ ] **luffy/verl/verl/protocol.py:133** - Optimize tensor view operations for performance\n",
    "- [ ] **luffy/verl/verl/protocol.py:136** - Optimize tensor view operations for performance\n"
  ],
  [
    "- [ ] **luffy/verl/verl/protocol.py:135** - Add error handling for invalid batch dimensions\n",
    "- [ ] **luffy/verl/verl/protocol.py:137** - Add error handling for invalid batch dimensions\n"
  ],
  [
    "- [ ] **luffy/verl/verl/protocol.py:156** - (zhangchi.usc1992) add consistency check\n",
    "- [ ] **luffy/verl/verl/protocol.py:169** - (zhangchi.usc1992) add consistency check\n"
  ],
  [
    "- [ ] **luffy/verl/verl/protocol.py:252** - we can actually lift this restriction if needed\n",
    "- [ ] **luffy/verl/verl/protocol.py:265** - we can actually lift this restriction if needed\n"
  ],
  [
    "- [ ] **luffy/verl/verl/protocol.py:338** - (zhangchi.usc1992) whether to copy\n",
    "- [ ] **luffy/verl/verl/protocol.py:351** - (zhangchi.usc1992) whether to copy\n"
  ]
]

new_text = text
for old in removals:
    count = new_text.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one removal target, found {count}: {old!r}")
    new_text = new_text.replace(old, "", 1)

for old, new in replacements:
    count = new_text.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one replacement target, found {count}: {old!r}")
    new_text = new_text.replace(old, new, 1)

title = "### 📝 Complete TODO List"
if new_text.count(title) != 1:
    raise SystemExit("TODO section title must remain exactly once")

start = new_text.index(title)
next_section = new_text.find("\n## ", start + len(title))
section = new_text[start:next_section if next_section != -1 else len(new_text)]

entries = re.findall(r"^- \[ \] \*\*(.+?):(\d+)\*\*", section, flags=re.MULTILINE)
by_file = {}
for file_path, line_no in entries:
    by_file.setdefault(file_path, []).append(int(line_no))
for file_path, line_numbers in by_file.items():
    if line_numbers != sorted(line_numbers):
        raise SystemExit(f"Line numbers are not increasing for {file_path}: {line_numbers}")

for old in removals:
    if old in new_text:
        raise SystemExit(f"Removed TODO line still present: {old!r}")
for old, new in replacements:
    if new not in new_text:
        raise SystemExit(f"Updated TODO line missing: {new!r}")

readme.write_text(new_text, encoding="utf-8")
print("README.md updated successfully")
print(section)
