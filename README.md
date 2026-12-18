# Application Studio

A local-first tool for comparing a CV with a job description and drafting an English or German application letter. Built with Python's standard library and a responsive browser interface.

## Quick start

Requires Python 3.9 or newer. No packages or API keys are needed.

```bash
python3 app.py
```

Open http://127.0.0.1:8765 and select **Load example**. Use `--port 9000` to choose another port.

## What it does

- Extracts recognized technical skills from the two input texts.
- Shows matched and missing keywords with a transparent overlap score.
- Produces an editable letter template using only matched skills.
- Runs entirely on your computer without sending CVs to an external service.

## How it works

```text
Browser → local HTTP API → keyword matching → score and letter → browser
```

The score is the number of matched job keywords divided by the number of recognized job keywords. It does not measure seniority, qualifications or hiring probability. The vocabulary is defined in `core.py`. A keyword's presence does not verify experience. Review every letter before using it.

## Tests

```bash
python3 -m unittest -v
```

The sample data is fictional. Text entered in the interface is held for the request and is not saved by the application.

## License

MIT. See [LICENSE](LICENSE).
