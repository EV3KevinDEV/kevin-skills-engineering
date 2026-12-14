# Install reviewed packages

Use Python 3.10 or newer. The installer uses only the standard library. Start in the repository root. For a new user install the [Codex skills guide](https://developers.openai.com/codex/skills/) lists $HOME/.agents/skills. For a project use its .agents/skills directory. For the original system here, the existing active path is $HOME/.codex/skills. Use a single location to avoid duplicate names.

Preview on the original system in PowerShell, using a new backup filename outside all discovery roots.

```powershell
python -B tools/install.py --target "$HOME/.codex/skills" --backup "./original-skunk-works.zip"
```

Add `--apply` to install. For a clean installation use a new target such as `python -B tools/install.py --target "$HOME/.agents/skills" --apply`. To install one standalone package, copy only its complete directory under skills into an unused destination by the same name. Keep the source repository and backups outside discovery roots.

The installer checks for collisions, broken relative links and files outside the package resource list before writing. Use a clean checkout or exported ZIP without caches and scratch files. It skips identical copies and refuses unrecognized changes. It can upgrade only the exact five-file installation documented at baseline. That upgrade requires a new ZIP, verifies its contents before editing and compares installed package hashes against source after writing. Do not commit a private backup. Unexpected interruption can leave a partial install. Inspect the target, keep a separate copy of changed directories and restore the verified original before retrying. To undo an upgrade, move the updated package outside discovery, inspect and extract only the original skunk-works directory from the backup into its old location. Move any new packages out of discovery if no longer wanted.

Open a new Codex chat, check the skill selector, then try a prompt from [usage](usage.md). Restart Codex if the list is stale. An installed package is an instruction set. Available tools, worker limits and permissions still depend on the session.

## Developer checks

Install PyYAML in a development environment for metadata checks. With system skill-creator installed, run the following from the checkout.

```sh
python -B tools/validate.py
```

Use `--validator PATH` to supply the actual trusted skill-creator quick_validate.py when the default path is unavailable. The command imports it as Python. The optional `--tokens` flag requires tiktoken and the o200k_base encoding, which may require network access on first use. The default reports UTF-8 bytes. Runtime skills and the offline cost calculator do not require these validation dependencies.
