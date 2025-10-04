## Pre-Requisite

### Installation of UV

```sh
# Using homebrew
brew install uv
```

### Ollama running

```sh
ollama pull nomic-embed-text:latest
```

## Step to start running the code

```sh
uv sync

uv run src/main.py
```

## Commands

### Prepare environment

```sh
uv sync
```

### Execute code

```sh
uv run src/main.py
```

### Add new dependency into codebase

```sh
uv add <DEPENDENCY_1> <DEPENDENCY_2>
```
