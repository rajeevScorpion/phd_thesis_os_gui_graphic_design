# Local visual-intake backup

Rajeev requested local-only copies of research images. The intake subdirectories and this backup are excluded from Git; this record and the backup script are tracked. The pre-existing root-level working-copy PDF and `.gitkeep` remain tracked.

- Source: `04_assets/visual_references/incoming_unregistered/`
- Local backup: `99_archive/local_visual_backups/2026-11-26_intake/incoming_unregistered/`
- Verified: 2026-12-01T13:55:14+05:30
- Files: 1878; total bytes: 673791090. This includes images, viewing derivatives and other intake files; it is not a count of research cases.
- Local per-file SHA-256 manifest: `99_archive/local_visual_backups/2026-11-26_intake/backup_manifest.json`
- Manifest SHA-256: `40683d2d1829fe38ad9b0f6f52847a67aea6f662c625b44e3e6f6e18213e8499`
- Verification: each source file was hashed and matched against its corresponding local copy; existing differing copies are never overwritten.
- Both copies are on the same local drive. This protects against accidental changes to one copy, not drive loss.
- Refresh by running `python 04_assets/visual_references/backup_visual_intake.py` from the repository. If a source file changes, the script stops instead of overwriting the older backup.

## 2026-12-01 full intake refresh

All of `incoming_unregistered/` (2,262 files, including packseries_20261201, shelves_20261201 and graphic_portfolio_20261201) copied to `99_archive/local_visual_backups/2026-12-01_intake/`; SHA-256 compared file by file, 0 mismatches. Same drive as the source; an off-drive copy is still advisable.
- 2026-12-01 (later): pinterest_20261201 (912 files) added to the same backup; checksums compared.
