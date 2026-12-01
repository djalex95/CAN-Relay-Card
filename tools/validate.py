"""Run current KiCad DRC/ERC; write generated reports only to build/validation."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--kicad-cli', help='Path to kicad-cli executable')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    cli = args.kicad_cli or shutil.which('kicad-cli')
    if not cli:
        candidate = Path('C:/Program Files/KiCad/10.0/bin/kicad-cli.exe')
        if candidate.is_file():
            cli = str(candidate)
    if not cli:
        parser.error('kicad-cli not found; supply --kicad-cli')
    output = root / 'build/validation'
    output.mkdir(parents=True, exist_ok=True)
    names = ['can_relay_card.kicad_' + ext for ext in ('pcb', 'sch', 'pro', 'dru')]
    hashes = {n: hashlib.sha256((root/n).read_bytes()).hexdigest() for n in names}
    commands = [
        [cli, 'pcb', 'drc', '--refill-zones', '--schematic-parity', '--exit-code-violations', '-o', str(output/'drc.txt'), str(root/names[0])],
        [cli, 'sch', 'erc', '--exit-code-violations', '-o', str(output/'erc.txt'), str(root/names[1])],
    ]
    results = [subprocess.run(cmd, cwd=root).returncode for cmd in commands]
    unchanged = all(hashlib.sha256((root/n).read_bytes()).hexdigest() == h for n,h in hashes.items())
    (output/'manifest.json').write_text(json.dumps({'source_sha256': hashes, 'commands': commands, 'returncodes': results, 'sources_unchanged': unchanged}, indent=2), encoding='utf-8')
    if not unchanged:
        raise SystemExit('Source files changed during validation; inspect before continuing')
    raise SystemExit(next((code for code in results if code), 0))


if __name__ == '__main__':
    main()
