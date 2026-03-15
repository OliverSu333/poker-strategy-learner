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

    def start(self):
        """启动浏览器并加载会话状态"""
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

    def send_message(self, message):
        """发送消息到ChatGPT"""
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

    def wait_for_response(self):
        """等待ChatGPT回复完成"""
        # 等待"Stop generating"按钮出现并消失
        try:
            self.page.wait_for_selector('button[aria-label*="Stop"]', timeout=5000)
            self.page.wait_for_selector('button[aria-label*="Stop"]', state='hidden', timeout=120000)
        except:
            pass  # 如果没有出现Stop按钮，说明回复很快完成

        # 额外等待确保内容完全加载
        time.sleep(2)

    def get_last_response(self):
        """获取最后一条ChatGPT回复"""
        # 获取所有消息
        messages = self.page.query_selector_all('[data-message-author-role="assistant"]')
        if messages:
            last_message = messages[-1]
            return last_message.inner_text()
        return None

    def save_session(self):
        """保存浏览器会话状态"""
        session_file = Path(self.config['browser']['session_path']) / 'state.json'
        session_file.parent.mkdir(parents=True, exist_ok=True)
        self.context.storage_state(path=str(session_file))

    def start_new_conversation(self):
        """开始新对话"""
        # 点击新建对话按钮
        new_chat_button = 'a[href="/"]'
        self.page.click(new_chat_button)
        time.sleep(2)

    def close(self):
        """关闭浏览器并保存会话"""
        if self.context:
            self.save_session()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
