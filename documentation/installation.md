# Install reviewed packages

Use Python 3.10 or newer. The installer uses only the standard library. Start in the repository root. For a new user install the [Codex skills guide](https://developers.openai.com/codex/skills/) lists $HOME/.agents/skills. For a project use its .agents/skills directory. For the original system here, the existing active path is $HOME/.codex/skills. Use a single location to avoid duplicate names.

Preview an upgrade on the original system in PowerShell. Choose a new ZIP path outside all skills directories. The preview lists the changes without writing the archive or installing packages.

```powershell
python -B tools/install.py --target "$HOME/.codex/skills" --backup "./before-upgrade.zip"
```

Add `--apply` to install. For a clean installation use a new target such as `python -B tools/install.py --target "$HOME/.agents/skills" --apply`. To install one standalone package, copy only its complete directory under skills into an unused destination by the same name. Keep the source repository and backups outside discovery roots.

## Upgrade and recovery

The installer checks the source for broken relative links, unexpected files and incomplete packages. Use a clean checkout or exported ZIP without caches and scratch files. It skips identical packages and adds missing ones. It can upgrade an existing package only when its file names and bytes match one of these versions exactly.

- The original five-file `skunk-works` package at `f85f18e`.
- The corresponding package in the 14-package library at `6e40c8b`. The [SHA-256 list](../tools/skills-6e40c8b.json) covers all 45 files, using the raw Git blobs from commit `6e40c8b479f62e5be1052e17c8d52047e0c04bf7`.

An extra file, a line-ending change or a proposed removal of an existing file stops the upgrade. Review local changes separately. Keep the checkout and installed packages idle during installation.

For every upgrade, supply `--backup` with a fresh `.zip` filename. On apply, the installer writes one archive containing each complete package to be upgraded, under its original name. It reopens the ZIP, checks the full file list and each SHA-256 digest, then rechecks all affected packages before writing. It leaves identical files in place, replaces changed files individually, and checks each installed package against the source. Run the preview again to confirm there are no pending changes. Keep the private backup out of version control.

An interruption can leave a partial installation. To recover or undo an upgrade, first move the affected package directories outside discovery so you retain any later edits. Inspect the verified archive and restore the original package directories to the target. Restore into empty paths. Overlaying a ZIP can leave a new script behind and cause a later upgrade to fail. Compare the restored package with its original manifest. The ZIP excludes newly added and unchanged packages. Move unwanted additions outside discovery separately. Use a new backup filename for any retry.

Open a new Codex chat, check the skill selector, then try a prompt from [usage](usage.md). Restart Codex if the list is stale. An installed package is an instruction set. Available tools, worker limits and permissions still depend on the session.

## Developer checks

Install PyYAML in a development environment for metadata checks. With system skill-creator installed, run the following from the checkout.

```sh
python -B tools/validate.py
```

Use `--validator PATH` to supply the actual trusted skill-creator quick_validate.py when the default path is unavailable. The command imports it as Python. The optional `--tokens` flag requires tiktoken and the o200k_base encoding, which may require network access on first use. The default reports UTF-8 bytes. Runtime skills and both offline calculators do not require these validation dependencies.
