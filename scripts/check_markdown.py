from pathlib import Path
import sys

files = list(Path('.').rglob('*.md'))
errors = []
required = ['Project Description','Objective','Technologies Used','Requirements','Working Principle','Implementation','Execution Instructions','Circuit Diagram','Results and Output','Applications','Future Improvements']
for path in files:
    text = path.read_text(encoding='utf-8')
    if not text.endswith('\n'): errors.append(f'{path}: missing final newline')
    for number, line in enumerate(text.splitlines(), start=1):
        if line.rstrip() != line: errors.append(f'{path}:{number}: trailing whitespace')
    if path.parts[0] == 'projects' and path.name == 'README.md':
        for heading in required:
            if f'## {heading}' not in text: errors.append(f'{path}: missing heading {heading}')
if errors:
    print('\n'.join(errors), file=sys.stderr); raise SystemExit(1)
print(f'Checked {len(files)} Markdown files')
