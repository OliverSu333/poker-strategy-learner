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
