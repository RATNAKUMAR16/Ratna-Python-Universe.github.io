from pathlib import Path
files = list(Path('programming/matlab/src').glob('*.m'))
if not files: raise SystemExit('No MATLAB examples found')
for path in files:
    lines = [line.strip() for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
    if not lines or not lines[0].startswith('%'):
        raise SystemExit(f'{path}: first non-empty line must document the script')
print(f'Checked documentation headers in {len(files)} MATLAB files')
