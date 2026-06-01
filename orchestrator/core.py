class Orchestrator:
    def __init__(self, playbook_engine, executor, database):
        self.playbook_engine = playbook_engine
        self.executor = executor
        self.database = database

    def run(self):
        results = []
        steps = self.playbook_engine.load()

        print("[*] Starting Orchestrator")

        for step in steps:
            print(f"[+] Executing step: {step['id']} ({step['action']})")
            result = self.executor.execute(step)
            results.append(result)

            # Store result
            self.database.insert_result(
                tool=result["tool"],
                action=step["action"],
                target=result["target"],
                success=result["success"],
                result=result
            )

            print(f"[+] Result: {result}")

        print("[*] Orchestration completed")
        return results
