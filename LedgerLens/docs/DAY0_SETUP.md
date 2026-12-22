# Day 0 setup (Mac, 16 GB)

Do these in order. Each step has a check. Versions and model tags change, so confirm tags at https://ollama.com/library if a pull fails.

## 1. Git and a personal GitHub repo
- `git --version`
- Use your **personal** GitHub account (constitution P12). Create a **private** repo named `ledgerlens` and add it as `origin` later.
Check: `git --version` prints a version.

## 2. Docker Desktop
- Install Docker Desktop. Open Settings, then Resources, and set **Memory to 4 GB**.
Check:
```
docker --version
docker compose version
docker run --rm hello-world
```

## 3. Ollama (runs natively on the Mac, not in Docker)
- Install from ollama.com (or `brew install ollama`), then start it.
```
ollama --version
ollama pull qwen3:8b
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```
- Keep only one model loaded at a time, and unload quickly (set these, then quit and reopen Ollama):
```
launchctl setenv OLLAMA_MAX_LOADED_MODELS 1
launchctl setenv OLLAMA_KEEP_ALIVE 5m
```
Check:
```
curl -s localhost:11434/api/tags | head -c 300
ollama run llama3.2:3b "Say hi in five words"
```

## 4. Python tooling with uv
```
brew install uv          # or: curl -LsSf https://astral.sh/uv/install.sh | sh
uv --version
uv python install 3.12
```
Check: `uv --version` prints a version.

## 5. Editor and Claude Code
- VS Code open on this folder.
- Use whichever Claude Code access you are permitted to use for a personal project. The spec files are plain Markdown, so any assistant can use them (paste `CLAUDE.md` and the spec).

## 6. Memory hygiene on 16 GB
- Check Activity Monitor, Memory tab: "Memory Pressure" should stay green while a model is loaded.
- Close heavy apps before eval runs.
- If the machine swaps, lower Docker memory or unload the model: `ollama stop qwen3:8b`.

## Verification table
| Check | Expected |
|---|---|
| `docker run --rm hello-world` | "Hello from Docker!" |
| `curl localhost:11434/api/tags` | JSON listing your models |
| `ollama run llama3.2:3b "hi"` | A short reply |
| `uv --version` | Version printed |
| Docker Desktop memory | 4 GB |
