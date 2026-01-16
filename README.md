# File Organizer

A simple Python utility to organize files into folders based on their file extensions.

## Features

- **Automatic Organization**: Sorts files into folders by extension (e.g., `.pdf` files go into `pdf/` folder)
- **Dry-Run Mode**: Preview changes before actually moving files with `--dry-run`
- **Detailed Statistics**: See a breakdown of files organized by type
- **Verbose Output**: Track each file operation with `--verbose`
- **Safe Operation**: Skips files that already exist in target folders to prevent overwrites

## Installation

No installation required! Just ensure you have Python 3.6 or higher installed.

## Usage

Basic usage:
```bash
python file_organizer.py /path/to/directory
```

Preview changes without moving files:
```bash
python file_organizer.py /path/to/directory --dry-run
```

Show detailed output:
```bash
python file_organizer.py /path/to/directory --verbose
```

Combine options:
```bash
python file_organizer.py /path/to/directory --dry-run --verbose
```

## Examples

Organize your Downloads folder:
```bash
python file_organizer.py ~/Downloads
```

Preview organization in current directory:
```bash
python file_organizer.py . --dry-run
```

## How It Works

The script scans the specified directory and:

1. Identifies each file's extension
2. Creates a folder named after the extension (if it doesn't exist)
3. Moves the file into the corresponding folder
4. Files without extensions go into a `no_extension/` folder

## Output

After organizing, you'll see statistics like:

```
==================================================
Organization Summary
==================================================
Files moved: 15
Files skipped: 2

Breakdown by type:
  jpg                 : 5 file(s)
  pdf                 : 3 file(s)
  txt                 : 4 file(s)
  docx                : 3 file(s)
```

## Enhancement History

**v1.1** - Added dry-run mode and statistics
- Added `--dry-run` flag to preview changes
- Added `--verbose` flag for detailed output
- Implemented file type breakdown statistics
- Improved error handling

**v1.0** - Initial release
- Basic file organization by extension
