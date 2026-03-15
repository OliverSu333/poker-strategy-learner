# Implementation Plan

## Goal
构建一个自动化系统，通过浏览器控制ChatGPT进行德州扑克策略学习，并生成结构化的决策树知识库。

## Approach
采用模块化架构，分阶段实现：首先搭建项目骨架和配置，然后实现浏览器自动化核心功能，接着开发问题生成和答案解析模块，最后实现数据管理和Markdown生成。每个模块独立开发和测试，确保系统可靠性。

## Current Phase
**Phase**: Phase 1 - 项目初始化

---

## Phase 1: 项目初始化与环境搭建

**Objective**: 创建项目结构，安装依赖，配置开发环境

**Status**: `pending`

### Task 1.1: 创建项目目录结构

**Files Involved**:
- Create: 多个目录和初始文件

**Step 1: 创建核心目录**
```bash
mkdir -p modules templates data/{conversations,decision_trees} output/markdown browser_session
```
**Expected**: 目录结构创建成功

**Step 2: 创建Python文件骨架**
```bash
touch main.py browser_automation.py question_generator.py answer_parser.py data_manager.py markdown_generator.py
touch modules/{preflop,flop,turn,river}.py
```
**Expected**: 所有Python文件创建完成

**Step 3: 创建配置文件**
```bash
touch config.json .gitignore requirements.txt README.md
```
**Expected**: 配置文件创建完成

---

### Task 1.2: 配置依赖和环境

**Files Involved**:
- Modify: `requirements.txt`
- Create: `.gitignore`

**Step 1: 编写requirements.txt**
```txt
playwright>=1.40.0
python-dotenv>=1.0.0
anthropic>=0.18.0
```
**Expected**: 依赖列表完整

**Step 2: 安装依赖**
```bash
pip install -r requirements.txt
playwright install chromium
```
**Expected**: 所有依赖安装成功，Chromium浏览器下载完成

**Step 3: 创建.gitignore**
```
browser_session/
data/
output/
__pycache__/
*.pyc
.env
.DS_Store
```
**Expected**: Git忽略文件配置完成

---
<!-- Example: Requirements & Discovery, Setup & Configuration, Core Implementation -->

**Objective**: [What this phase accomplishes]

**Status**: `pending` | `in_progress` | `complete`

### Task 1.1: [Task Name]

**Files Involved**:
- Create: `path/to/new/file.ext`
- Modify: `path/to/existing/file.ext:123-145`
- Read: `path/to/reference/file.ext`

**Step 1: [Action]**
<!-- Be specific about what to do -->
```bash
# Example command
command --flag argument
```
**Expected**: [What should happen]

**Step 2: [Action]**
<!-- Include code snippets when relevant -->
```python
# Example code
def function_name(param):
    return result
```
**Expected**: [What should happen]

**Step 3: [Verification]**
<!-- How to verify this step worked -->
```bash
# Verification command
test_command
```
**Expected Output**: [What success looks like]

**Step 4: [Next Action]**
<!-- Continue with small, actionable steps -->

---

### Task 1.2: [Task Name]

**Files Involved**:
- [List files]

**Step 1: [Action]**
[Details]

**Step 2: [Action]**
[Details]

### Task 1.3: 创建基础配置文件

**Files Involved**:
- Create: `config.json`

**Step 1: 编写config.json**
```json
{
  "browser": {
    "headless": false,
    "timeout": 30000,
    "session_path": "./browser_session"
  },
  "chatgpt": {
    "url": "https://chat.openai.com",
    "max_questions_per_conversation": 15,
    "wait_between_questions": 2,
    "retry_on_error": 3
  },
  "modules": {
    "preflop": {"enabled": true, "question_template": "templates/preflop.json"},
    "flop": {"enabled": true, "question_template": "templates/flop.json"},
    "turn": {"enabled": true, "question_template": "templates/turn.json"},
    "river": {"enabled": true, "question_template": "templates/river.json"}
  },
  "parser": {
    "method": "llm",
    "llm_model": "claude-sonnet-4-6"
  },
  "output": {
    "data_dir": "./data",
    "markdown_dir": "./output/markdown"
  }
}
```
**Expected**: 配置文件创建完成

---

## Phase 2: 浏览器自动化核心实现

**Objective**: 实现浏览器控制、ChatGPT交互、会话管理

**Status**: `pending`

### Task 2.1: 实现浏览器控制基础类

**Files Involved**:
- Create: `browser_automation.py`

**Step 1: 导入依赖并创建类结构**
```python
from playwright.sync_api import sync_playwright, Page, BrowserContext
import json
import time
from pathlib import Path

class ChatGPTAutomation:
    def __init__(self, config):
        self.config = config
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
```
**Expected**: 基础类结构创建

**Step 2: 实现浏览器启动方法**
```python
    def start(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=self.config['browser']['headless']
        )

        session_file = Path(self.config['browser']['session_path']) / 'state.json'
        if session_file.exists():
            self.context = self.browser.new_context(storage_state=str(session_file))
        else:
            self.context = self.browser.new_context()

        self.page = self.context.new_page()
        self.page.goto(self.config['chatgpt']['url'])
```
**Expected**: 浏览器启动逻辑完成

---

**Objective**: [What this phase accomplishes]

**Status**: `pending`

### Task 2.1: [Task Name]

[Follow same structure as above]

### Task 2.2: 实现ChatGPT交互方法

**Files Involved**:
- Modify: `browser_automation.py`

**Step 1: 实现发送消息方法**
```python
    def send_message(self, message):
        # 定位输入框
        input_selector = 'textarea[placeholder*="Message"]'
        self.page.wait_for_selector(input_selector, timeout=self.config['browser']['timeout'])

        # 输入消息
        self.page.fill(input_selector, message)

        # 点击发送按钮
        send_button = 'button[data-testid="send-button"]'
        self.page.click(send_button)

        # 等待回复完成
        self.wait_for_response()
```
**Expected**: 消息发送逻辑完成

**Step 2: 实现等待回复方法**
```python
    def wait_for_response(self):
        # 等待"Stop generating"按钮出现并消失
        try:
            self.page.wait_for_selector('button[aria-label*="Stop"]', timeout=5000)
            self.page.wait_for_selector('button[aria-label*="Stop"]', state='hidden', timeout=120000)
        except:
            pass  # 如果没有出现Stop按钮，说明回复很快完成

        # 额外等待确保内容完全加载
        time.sleep(2)
```
**Expected**: 等待逻辑完成

**Step 3: 实现获取最后回复方法**
```python
    def get_last_response(self):
        # 获取所有消息
        messages = self.page.query_selector_all('[data-message-author-role="assistant"]')
        if messages:
            last_message = messages[-1]
            return last_message.inner_text()
        return None
```
**Expected**: 获取回复逻辑完成

---

### Task 2.3: 实现会话管理

**Files Involved**:
- Modify: `browser_automation.py`

**Step 1: 实现保存会话状态**
```python
    def save_session(self):
        session_file = Path(self.config['browser']['session_path']) / 'state.json'
        session_file.parent.mkdir(parents=True, exist_ok=True)
        self.context.storage_state(path=str(session_file))
```
**Expected**: 会话保存逻辑完成

**Step 2: 实现新建对话**
```python
    def start_new_conversation(self):
        # 点击新建对话按钮
        new_chat_button = 'a[href="/"]'
        self.page.click(new_chat_button)
        time.sleep(2)
```
**Expected**: 新建对话逻辑完成

**Step 3: 实现关闭浏览器**
```python
    def close(self):
        if self.context:
            self.save_session()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
```
**Expected**: 清理逻辑完成

---

## Phase 3: 问题生成器实现

**Objective**: 实现问题模板加载和问题生成逻辑

**Status**: `pending`

### Task 3.1: 创建问题模板

**Files Involved**:
- Create: `templates/preflop.json`

**Step 1: 创建翻前问题模板**
```json
{
  "module": "preflop",
  "questions": [
    {
      "id": "pf_utg_premium",
      "text": "在UTG位置，100bb有效筹码，哪些起手牌应该open raise？raise的size应该是多少？",
      "category": "position_strategy",
      "dependencies": []
    },
    {
      "id": "pf_utg_vs_3bet",
      "text": "UTG open raise后面对CO的3bet，应该如何应对？哪些牌4bet，哪些牌call，哪些牌fold？",
      "category": "3bet_defense",
      "dependencies": ["pf_utg_premium"]
    }
  ]
}
```
**Expected**: 翻前问题模板创建完成（后续需要扩展到50+问题）

---

### Task 3.2: 实现问题生成器类

**Files Involved**:
- Create: `question_generator.py`

**Step 1: 创建问题生成器类**
```python
import json
from pathlib import Path

class QuestionGenerator:
    def __init__(self, config):
        self.config = config
        self.templates = {}

    def load_template(self, module_name):
        template_path = self.config['modules'][module_name]['question_template']
        with open(template_path, 'r', encoding='utf-8') as f:
            self.templates[module_name] = json.load(f)

    def get_questions(self, module_name):
        if module_name not in self.templates:
            self.load_template(module_name)
        return self.templates[module_name]['questions']

    def get_question_by_id(self, module_name, question_id):
        questions = self.get_questions(module_name)
        for q in questions:
            if q['id'] == question_id:
                return q
        return None
```
**Expected**: 问题生成器类完成

---

## Phase 4: 答案解析器实现

**Objective**: 实现ChatGPT答案的结构化提取

**Status**: `pending`

### Task 4.1: 实现LLM解析器

**Files Involved**:
- Create: `answer_parser.py`

**Step 1: 创建答案解析器类**
```python
import anthropic
import json
import os

class AnswerParser:
    def __init__(self, config):
        self.config = config
        if config['parser']['method'] == 'llm':
            self.client = anthropic.Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))

    def parse_answer(self, question, answer):
        if self.config['parser']['method'] == 'llm':
            return self._parse_with_llm(question, answer)
        else:
            return self._parse_with_rules(question, answer)
```
**Expected**: 解析器基础结构完成

**Step 2: 实现LLM解析方法**
```python
    def _parse_with_llm(self, question, answer):
        prompt = f'''请从以下德州扑克策略回答中提取关键信息，以JSON格式返回。

问题：{question}

回答：{answer}

请提取以下信息（如果有）：
- hand_ranges: 手牌范围列表
- action: 建议的行动 (raise/call/fold/check)
- sizing: 下注大小
- position: 位置
- reasoning: 策略理由

返回JSON格式，例如：
{{"hand_ranges": ["AA-TT", "AK"], "action": "raise", "sizing": "2.5-3bb", "reasoning": "..."}}
'''

        message = self.client.messages.create(
            model=self.config['parser']['llm_model'],
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )

        try:
            return json.loads(message.content[0].text)
        except:
            return {"raw_answer": answer}
```
**Expected**: LLM解析方法完成

---

## Phase 5: 数据管理器实现

**Objective**: 实现JSON数据的读写和决策树管理

**Status**: `pending`

### Task 5.1: 实现数据管理器类

**Files Involved**:
- Create: `data_manager.py`

**Step 1: 创建数据管理器类**
```python
import json
from pathlib import Path
from datetime import datetime

class DataManager:
    def __init__(self, config):
        self.config = config
        self.data_dir = Path(config['output']['data_dir'])
        self.conversations_dir = self.data_dir / 'conversations'
        self.trees_dir = self.data_dir / 'decision_trees'

        self.conversations_dir.mkdir(parents=True, exist_ok=True)
        self.trees_dir.mkdir(parents=True, exist_ok=True)

    def save_conversation(self, conversation_data):
        conv_id = conversation_data['conversation_id']
        file_path = self.conversations_dir / f'{conv_id}.json'
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(conversation_data, f, ensure_ascii=False, indent=2)

    def load_conversation(self, conv_id):
        file_path = self.conversations_dir / f'{conv_id}.json'
        if file_path.exists():
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return None

    def save_decision_tree(self, tree_data):
        tree_id = tree_data['tree_id']
        file_path = self.trees_dir / f'{tree_id}.json'
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(tree_data, f, ensure_ascii=False, indent=2)

    def load_decision_tree(self, tree_id):
        file_path = self.trees_dir / f'{tree_id}.json'
        if file_path.exists():
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return None
```
**Expected**: 数据管理器类完成

---

## Verification Checklist
<!-- Final checks before considering the plan complete -->
- [ ] All phases marked as `complete`
- [ ] All tests passing
- [ ] Documentation updated
- [ ] [Project-specific verification]

## Notes
<!-- Important reminders -->
- Update phase status as you progress: `pending` → `in_progress` → `complete`
- Mark tasks complete immediately after finishing
- Log any deviations from the plan in progress.md
- If a step fails 3 times, document in progress.md and ask for help

---

## Examples for Different Project Types

### For Coding Projects:
```markdown
### Task: Implement User Authentication

**Files Involved**:
- Create: `src/auth/login.ts`
- Modify: `src/routes/api.ts:45-60`
- Test: `tests/auth/login.test.ts`

**Step 1: Write the failing test**
```typescript
describe('login', () => {
  it('should return JWT token on valid credentials', async () => {
    const result = await login('user@example.com', 'password123');
    expect(result.token).toBeDefined();
  });
});
```
**Expected**: Test fails with "login is not defined"

**Step 2: Run test to verify failure**
```bash
npm test -- login.test.ts
```
**Expected**: FAIL - login function not found

**Step 3: Implement minimal login function**
```typescript
export async function login(email: string, password: string) {
  // Minimal implementation
  return { token: 'mock-jwt-token' };
}
```
**Expected**: Code compiles without errors

**Step 4: Run test to verify pass**
```bash
npm test -- login.test.ts
```
**Expected**: PASS - all tests green
```

### For Learning Projects:
```markdown
### Task: Understand Convolutional Neural Networks

**Resources**:
- Read: `textbook.pdf` lines 223-501
- Reference: `notes/cnn_basics.md`

**Step 1: Read core concepts**
- Read section on CNN architecture
- Focus on: kernels, stride, padding
**Expected**: Understand what a convolution operation does

**Step 2: Answer checkpoint questions**
1. Why is CNN suitable for image processing?
2. What is the role of a kernel?
3. How does stride affect output size?
**Expected**: Can answer all 3 questions

**Step 3: Create summary notes**
Write key concepts in `findings.md`:
- CNN definition
- Kernel operation
- Stride and padding effects
**Expected**: Notes capture main ideas

**Step 4: Practical exercise**
Implement a simple 1D convolution in Python
**Expected**: Working code that demonstrates concept
```

### For Research Projects:
```markdown
### Task: Literature Review on Topic X

**Step 1: Search for papers**
```bash
# Search academic databases
# Keywords: [list keywords]
```
**Expected**: Find 10-15 relevant papers

**Step 2: Screen abstracts**
- Read abstracts of all papers
- Select 5 most relevant
**Expected**: Shortlist of 5 papers to read fully

**Step 3: Deep read selected papers**
- Read each paper thoroughly
- Extract key findings
**Expected**: Detailed notes in findings.md

**Step 4: Synthesize findings**
- Identify common themes
- Note contradictions
- Find research gaps
**Expected**: Summary section in findings.md
```

---
**Last Updated**: [Date]

## Phase 6: Markdown生成器实现

**Objective**: 实现将JSON数据转换为Markdown文档

**Status**: `pending`

### Task 6.1: 实现Markdown生成器类

**Files Involved**:
- Create: `markdown_generator.py`

**Step 1: 创建Markdown生成器类**
```python
from pathlib import Path
import json

class MarkdownGenerator:
    def __init__(self, config):
        self.config = config
        self.output_dir = Path(config['output']['markdown_dir'])
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate_from_tree(self, tree_data):
        tree_id = tree_data['tree_id']
        module = tree_id.split('_')[0]

        module_dir = self.output_dir / module
        module_dir.mkdir(parents=True, exist_ok=True)

        content = self._tree_to_markdown(tree_data)
        output_file = module_dir / f"{tree_id}.md"

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(content)

    def _tree_to_markdown(self, tree_data):
        lines = []
        lines.append(f"# {tree_data['tree_id']}")
        lines.append(f"\n**版本**: {tree_data['version']}")
        lines.append(f"**更新时间**: {tree_data['last_updated']}\n")

        self._node_to_markdown(tree_data['root'], lines, level=2)

        return '\n'.join(lines)

    def _node_to_markdown(self, node, lines, level):
        lines.append(f"{'#' * level} {node.get('value', node['node_id'])}")

        if 'action' in node:
            lines.append(f"\n- **行动**: {node['action']}")
        if 'sizing' in node:
            lines.append(f"- **大小**: {node['sizing']}")
        if 'reasoning' in node:
            lines.append(f"- **理由**: {node['reasoning']}")
        if 'source_conversation' in node:
            lines.append(f"- **来源**: [对话记录](../../data/conversations/{node['source_conversation']}.json)")

        lines.append("")

        for child in node.get('children', []):
            self._node_to_markdown(child, lines, level + 1)
```
**Expected**: Markdown生成器完成

---

## Phase 7: 主控脚本实现

**Objective**: 实现主控逻辑，整合所有组件

**Status**: `pending`

### Task 7.1: 实现主控脚本

**Files Involved**:
- Create: `main.py`

**Step 1: 导入依赖并加载配置**
```python
import json
import sys
from datetime import datetime
from browser_automation import ChatGPTAutomation
from question_generator import QuestionGenerator
from answer_parser import AnswerParser
from data_manager import DataManager
from markdown_generator import MarkdownGenerator

def load_config():
    with open('config.json', 'r', encoding='utf-8') as f:
        return json.load(f)

def main():
    config = load_config()
    print("选择要学习的模块：")
    print("1. 翻前 (preflop)")
    print("2. 翻牌 (flop)")
    print("3. 转牌 (turn)")
    print("4. 河牌 (river)")
    choice = input("请输入选项 (1-4): ")
    module_map = {'1': 'preflop', '2': 'flop', '3': 'turn', '4': 'river'}
    module = module_map.get(choice)
    if not module:
        print("无效选项")
        sys.exit(1)
    run_module(config, module)
```
**Expected**: 主控脚本基础结构完成

---

## Phase 8: 测试与优化

**Objective**: 测试系统功能，修复bug，优化性能

**Status**: `pending`

### Task 8.1: 单元测试

**Step 1: 测试浏览器自动化**
- 手动运行browser_automation.py
- 验证能否正常登录ChatGPT
- 验证能否发送消息并获取回复

**Step 2: 测试问题生成器**
- 验证能否正确加载问题模板
- 验证问题依赖关系处理

**Step 3: 测试答案解析器**
- 使用示例答案测试解析功能
- 验证JSON输出格式正确

---

## Verification Checklist

- [ ] 所有Phase标记为`complete`
- [ ] 浏览器能够正常启动并访问ChatGPT
- [ ] 能够自动发送问题并获取回答
- [ ] 对话历史正确保存为JSON
- [ ] 答案解析功能正常工作
- [ ] Markdown文档生成正确
- [ ] 对话管理（新建对话）功能正常
- [ ] 错误处理和重试机制工作正常
- [ ] 至少完成一个模块的完整测试

## Notes

- 每完成一个Phase立即更新状态为`complete`
- 在progress.md中记录每次运行的详细日志
- 在findings.md中记录遇到的问题和解决方案
- 问题模板需要逐步扩展到50+个问题
- 决策树构建逻辑需要根据实际extracted_info的结构来实现

---
**Last Updated**: 2026-03-14
