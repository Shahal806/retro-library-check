# Retro Library Check

See what's in a game library before reorganizing it. The script reads directory entries and sizes. It does not open, move, rename, or upload files.

Requires Python 3.12 or later. No dependencies.

```sh
python check_library.py ./roms
```

Point it at the folder containing platform folders. Each immediate subfolder gets a file count and byte total. The final total covers all platform folders and is marked partial if there were read errors. Names such as `images`, `saves`, and `manuals` are flagged for review. Counts include those files and are not game counts. Output uses relative paths but still contains your folder names, so check it before sharing.

Exit codes: 0 for complete, 1 for partial results, and 2 for bad arguments or an unreadable root.
