---
description: Git workflow rule for edits in the crafty-rep repository.
---

# Repository Git Workflow

Always follow this git workflow whenever making edits to files in this repository:

1. **Before starting new edits**: Run `git pull` to ensure the working tree is up to date with the remote.
2. **Make the requested edits**.
3. **When done**: Stage, commit with a concise descriptive message, and push:
   - `git add -A`
   - `git commit -m "<concise summary>"`
   - `git push`

*(Note: On Windows PowerShell 5.1, chain commands with `;` and check `$LASTEXITCODE` instead of `&&`, and use `C:\Program Files\Git\cmd\git.exe` if `git` is not on the default sandbox PATH.)*
