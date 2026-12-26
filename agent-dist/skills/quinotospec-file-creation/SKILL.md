---
name: quinotospec-file-creation
description: Standards and conventions for creating files, especially temporary scripts.
---

# File and Script Creation

## Temporary scripts
When creating scripts for specific tasks, data migrations, temporary interactions (e.g., with PDFs or APIs), or test snippets:

1. **Location**: ALWAYS in the `.quinoto-spec/scripts/` directory at the project root.
2. **Naming convention**: prefix the file with `temp_`.
    - Example: `.quinoto-spec/scripts/temp_read_pdf.py`

## Usage
- Do not create script files at the project root.
- Verify that the `.quinoto-spec/scripts/` directory exists before writing.
- Temporary scripts are not committed: clean them up when the task is done (or use `scripts/cleanup-temp.sh`).
