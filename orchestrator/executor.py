from wrappers.nmap_wrapper import NmapWrapper
from wrappers.metasploit import MockMetasploit

class Executor:
    def __init__(self):
        self.tools = {
            "nmap": NmapWrapper(),
            "metasploit": MockMetasploit()  # still mock
        }

    def execute(self, step):
        tool = self.tools.get(step["tool"])
        if not tool:
            raise ValueError("Unsupported tool")
        return tool.run(step["target"], step["params"])
