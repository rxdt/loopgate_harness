# Windows Ralph Loop Validation Notes

Validated on Windows 11 (Build 26100) with Windows PowerShell 5.1.26100.10248.

## Observations

1. **Launcher Dispatch (`harness/cli.py`)**: `IS_WINDOWS` correctly selects `powershell.exe -NoProfile -File harness/ralph.ps1`.
2. **Test Suite**: Core Python tests pass under `.venv\Scripts\pytest.exe`.
3. **Known Windows Environment Notes**:
   - Symlink-based hook tests (`os.symlink`) require Windows Developer Mode or elevated privileges (`WinError 1314`).
   - `vale` prose checks require `vale` installed on `PATH` (e.g. via `choco install vale`).
   - Claude Code deny rules targeting `Bash(...)` patterns do not intercept PowerShell-native commands such as `Start-Sleep`.
