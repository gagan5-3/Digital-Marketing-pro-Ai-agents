# Contributing

Thanks for helping improve this open-source toolkit. Check existing issues before starting substantial work. Fork the repo, use a focused branch, and explain your changes and actual test results in the pull request.

## Setup and tests

Python 3.10+:

```sh
python -m pip install -e ".[dev]"
python -m pytest -v
python -m unittest discover -s tests -v
marketing-ai workflow examples/demo.json
```

The repository currently contains two complementary implementations: the
`marketing_agents` offline CLI and the separate `marketing_ai` workflow and
dashboard package. Please state which package your change affects, and add
regression tests for bug fixes. Avoid duplicate features without discussion.

Beginner-friendly tasks include documentation, HTML parser edge cases, CLI
tests, synthetic examples, and accessible UI improvements.

Do not submit credentials, private customer data, unlicensed source code,
fabricated marketing results, or bulk low-value changes. Review AI-generated
changes before submitting them. Be respectful. Contributors' code is
distributed under the project's MIT license.
