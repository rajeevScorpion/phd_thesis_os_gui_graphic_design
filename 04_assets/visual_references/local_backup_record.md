# Local visual-intake backup

Rajeev requested local-only copies of research images. The intake subdirectories and this backup are excluded from Git; this record and the backup script are tracked. The pre-existing root-level working-copy PDF and `.gitkeep` remain tracked.

- Source: `04_assets/visual_references/incoming_unregistered/`
- Local backup: `99_archive/local_visual_backups/2026-11-26_intake/incoming_unregistered/`
- Verified: 2026-12-01T13:00:27+05:30
- Files: 1840; total bytes: 667874153. This includes images, viewing derivatives and other intake files; it is not a count of research cases.
- Local per-file SHA-256 manifest: `99_archive/local_visual_backups/2026-11-26_intake/backup_manifest.json`
- Manifest SHA-256: `ef7faa19770c5c3a6f1d915e3f013b336a9c997bfa057a2cc6bacbd3fdadb98e`
- Verification: each source file was hashed and matched against its corresponding local copy; existing differing copies are never overwritten.
- Both copies are on the same local drive. This protects against accidental changes to one copy, not drive loss.
- Refresh by running `python 04_assets/visual_references/backup_visual_intake.py` from the repository. If a source file changes, the script stops instead of overwriting the older backup.
