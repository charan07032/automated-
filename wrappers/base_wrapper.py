class BaseWrapper:
    def run(self, target: str, params: dict) -> dict:
        raise NotImplementedError("Wrapper must implement run() method")
