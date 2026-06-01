from orchestrator.playbook_engine import PlaybookEngine
from orchestrator.executor import Executor
from orchestrator.core import Orchestrator
from storage.db import Database

def main():
    engine = PlaybookEngine("playbooks/playbook.yaml")
    executor = Executor()
    database = Database()

    orchestrator = Orchestrator(engine, executor, database)
    orchestrator.run()

if __name__ == "__main__":
    main()
