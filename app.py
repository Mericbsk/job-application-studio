from core import analyze

EXAMPLE = {
    "cv": "Alex Example\nBuilt a Python and FastAPI reporting tool. Used SQL and Git in coursework.",
    "job": "Junior AI Engineer. We are looking for Python, SQL, Git, Docker and RAG skills."
}

def run(data):
    return analyze(data.get("cv", ""), data.get("job", ""), data.get("language", "English"))

import web_common
web_common.EXAMPLE = EXAMPLE
web_common.run = run

if __name__ == "__main__":
    web_common.serve()
