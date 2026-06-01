import yaml

class PlaybookEngine:
    def __init__(self, playbook_path: str):
        self.playbook_path = playbook_path

    def load(self):
        with open(self.playbook_path, "r") as file:
            data = yaml.safe_load(file)

        if "steps" not in data:
            raise ValueError("Invalid playbook format: 'steps' not found")

        return data["steps"]
