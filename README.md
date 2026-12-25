# deprecify-demo

A small support bot that still calls OpenAI the 0.x way, with `gpt-4o`, which OpenAI shuts down
on 14 January 2027. It exists to show [Deprecify](https://github.com/Deprecify-Labs/deprecify)
finding that and fixing it, with the
[GitHub Action](https://github.com/marketplace/actions/deprecify).

| File | What's old in it |
|---|---|
| `app.py` | `openai.ChatCompletion` and `openai.Embedding`, removed in openai 1.0; `gpt-4o` |
| `tests/test_app.py` | Mocks written for openai 0.x |
| `requirements.txt` | `openai==0.28.1`, which is far behind |

## What the workflows do

- **Deprecify, audit** (every pull request and push to `main`): a health score and every problem, in
  the job summary, in Security → Code scanning, and as one comment on each pull request that says what
  is new and what is fixed. The run also keeps the whole dashboard as one HTML file.
- **Deprecify, migrate** (Actions → Deprecify → Run workflow): one pull request per fix,
  `deprecify/openai-python-v1` and `deprecify/model-ids`, each with the tests run before and
  after in Docker. It never merges them.
- **Tests**: `pytest`, on pull requests and pushes.

Try it on your own machine:

```bash
pipx install deprecify
deprecify ui                     # the dashboard, with Fix it
deprecify audit                  # the same list, in the terminal
deprecify migrate                # shows the fixes; --apply writes them
```

A bigger example, with nothing to install: [the dashboard in your browser](https://deprecify.pages.dev/try).
