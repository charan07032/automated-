from wrappers.base_wrapper import BaseWrapper

class MockMetasploit(BaseWrapper):
    def run(self, target, params):
        return {
            "tool": "metasploit",
            "target": target,
            "success": True,
            "exploit": params.get("module"),
            "session_created": True
        }

