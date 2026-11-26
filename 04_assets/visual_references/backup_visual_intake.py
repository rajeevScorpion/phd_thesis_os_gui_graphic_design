"""Copy and checksum-verify the local visual intake; never overwrite a backup."""
import hashlib
import json
import shutil
from datetime import datetime
from pathlib import Path

repo = Path(__file__).resolve().parents[2]
source = repo / '04_assets/visual_references/incoming_unregistered'
backup = repo / '99_archive/local_visual_backups/2026-11-26_intake'
manifest = backup / 'backup_manifest.json'
record = repo / '04_assets/visual_references/local_backup_record.md'

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

backup.mkdir(parents=True, exist_ok=True)
files = sorted(p for p in source.rglob('*') if p.is_file())
rows = []
for path in files:
    rel = path.relative_to(source)
    target = backup / 'incoming_unregistered' / rel
    expected = digest(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        if digest(target) != expected:
            raise RuntimeError(f'Backup already exists with different contents: {target}; refusing overwrite')
    else:
        shutil.copy2(path, target)
        if digest(target) != expected:
            raise RuntimeError(f'Backup verification failed: {target}')
    rows.append({'relative_path': rel.as_posix(), 'bytes': path.stat().st_size, 'sha256': expected})

payload = {'source': '04_assets/visual_references/incoming_unregistered',
           'backup': '99_archive/local_visual_backups/2026-11-26_intake/incoming_unregistered',
           'verified_at_local': datetime.now().astimezone().isoformat(timespec='seconds'),
           'files': rows}
manifest.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
manifest_hash = digest(manifest)
size = sum(row['bytes'] for row in rows)
record.write_text('\n'.join([
    '# Local visual-intake backup', '',
    'Rajeev requested local-only copies of research images. The intake subdirectories and this backup are excluded from Git; this record and the backup script are tracked. The pre-existing root-level working-copy PDF and `.gitkeep` remain tracked.', '',
    f'- Source: `{payload["source"]}/`',
    f'- Local backup: `{payload["backup"]}/`',
    f'- Verified: {payload["verified_at_local"]}',
    f'- Files: {len(rows)}; total bytes: {size}. This includes images, viewing derivatives and other intake files; it is not a count of research cases.',
    f'- Local per-file SHA-256 manifest: `99_archive/local_visual_backups/2026-11-26_intake/backup_manifest.json`',
    f'- Manifest SHA-256: `{manifest_hash}`',
    '- Verification: each source file was hashed and matched against its corresponding local copy; existing differing copies are never overwritten.',
    '- Both copies are on the same local drive. This protects against accidental changes to one copy, not drive loss.',
    '- Refresh by running `python 04_assets/visual_references/backup_visual_intake.py` from the repository. If a source file changes, the script stops instead of overwriting the older backup.', ''
]), encoding='utf-8', newline='\n')
print(f'Verified {len(rows)} files, {size} bytes; manifest SHA-256 {manifest_hash}')
