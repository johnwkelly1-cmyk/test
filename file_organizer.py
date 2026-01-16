#!/usr/bin/env python3
"""
File organizer that sorts files into folders by extension.
Enhanced with dry-run mode and detailed statistics.
"""
import argparse
import shutil
from collections import defaultdict
from pathlib import Path


def organize_files(directory, dry_run=False, verbose=False):
    """
    Organize files in the given directory by their extensions.

    Args:
        directory: Path to the directory to organize
        dry_run: If True, only show what would be done without moving files
        verbose: If True, show detailed output for each file

    Returns:
        Dictionary with statistics about the operation
    """
    directory = Path(directory)

    if not directory.exists():
        print(f"Error: Directory '{directory}' does not exist")
        return None

    if not directory.is_dir():
        print(f"Error: '{directory}' is not a directory")
        return None

    stats = {
        'moved': 0,
        'skipped': 0,
        'by_type': defaultdict(int),
        'errors': 0
    }

    mode_label = "DRY RUN - " if dry_run else ""
    print(f"{mode_label}Organizing files in: {directory}\n")

    for item in directory.iterdir():
        if item.is_file():
            extension = item.suffix.lower()

            if not extension:
                folder_name = "no_extension"
            else:
                folder_name = extension[1:]

            target_folder = directory / folder_name
            target_path = target_folder / item.name

            if target_path.exists():
                if verbose:
                    print(f"⏭  Skipping {item.name} - already exists in {folder_name}/")
                stats['skipped'] += 1
                continue

            if dry_run:
                print(f"Would move: {item.name} -> {folder_name}/")
            else:
                try:
                    target_folder.mkdir(exist_ok=True)
                    shutil.move(str(item), str(target_path))
                    if verbose:
                        print(f"✓ Moved {item.name} -> {folder_name}/")
                    stats['moved'] += 1
                    stats['by_type'][folder_name] += 1
                except Exception as e:
                    print(f"✗ Error moving {item.name}: {e}")
                    stats['errors'] += 1

            if dry_run:
                stats['moved'] += 1
                stats['by_type'][folder_name] += 1

    print_statistics(stats, dry_run)
    return stats


def print_statistics(stats, dry_run=False):
    """Print summary statistics of the organization operation."""
    mode_label = "(DRY RUN) " if dry_run else ""
    print(f"\n{'='*50}")
    print(f"Organization Summary {mode_label}")
    print(f"{'='*50}")
    print(f"Files moved: {stats['moved']}")
    print(f"Files skipped: {stats['skipped']}")

    if stats['errors'] > 0:
        print(f"Errors: {stats['errors']}")

    if stats['by_type']:
        print(f"\nBreakdown by type:")
        for file_type, count in sorted(stats['by_type'].items()):
            print(f"  {file_type:20s}: {count} file(s)")


def main():
    """Main entry point with argument parsing."""
    parser = argparse.ArgumentParser(
        description="Organize files into folders by extension",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s /path/to/downloads
  %(prog)s /path/to/downloads --dry-run
  %(prog)s /path/to/downloads --verbose
        """
    )

    parser.add_argument(
        'directory',
        help='Directory to organize'
    )

    parser.add_argument(
        '--dry-run', '-n',
        action='store_true',
        help='Show what would be done without actually moving files'
    )

    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Show detailed output for each file operation'
    )

    args = parser.parse_args()

    organize_files(args.directory, dry_run=args.dry_run, verbose=args.verbose)


if __name__ == "__main__":
    main()
