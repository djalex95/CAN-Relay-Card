"""Export current JLCPCB Gerbers and drills with KiCad's Python."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import zipfile
import pcbnew


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', default='build/jlcpcb_rev21_2026-12-03')
    parser.add_argument('--kicad-cli', default=r'C:\Program Files\KiCad\10.0\bin\kicad-cli.exe')
    parser.add_argument('--revision', default='0.21')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    out = (root/args.output).resolve()
    if not out.is_relative_to(root/'build') or out.exists():
        parser.error('Output must be a new directory inside build/; use --output for another export')
    out.mkdir(parents=True)
    gerbers = out/'gerbers'
    checks = out/'checks'
    gerbers.mkdir()
    checks.mkdir()
    source = root/'can_relay_card.kicad_pcb'
    originals = {p.name:sha(p) for p in root.glob('can_relay_card.kicad_*') if p.suffix != '.kicad_prl'}
    commands = []
    def run(*cmd):
        commands.append(list(cmd))
        subprocess.run(cmd,cwd=root,check=True)
    cli = args.kicad_cli
    run(cli,'pcb','drc','--refill-zones','--schematic-parity','--exit-code-violations','-o',str(checks/'drc.txt'),str(source))
    run(cli,'sch','erc','--exit-code-violations','-o',str(checks/'erc.txt'),str(root/'can_relay_card.kicad_sch'))
    run(cli,'pcb','export','gerbers','--check-zones','--subtract-soldermask','--precision','6','--layers','F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,F.Paste,B.Paste,Edge.Cuts','-o',str(gerbers),str(source))
    run(cli,'pcb','export','drill','--format','excellon','--drill-origin','absolute','--excellon-units','mm','--excellon-zeros-format','decimal','--excellon-separate-th','--generate-report','--report-path',str(checks/'drill_report.txt'),'-o',str(gerbers),str(source))
    board = pcbnew.LoadBoard(str(source))
    vias = [t for t in board.GetTracks() if isinstance(t,pcbnew.PCB_VIA)]
    diameters = Counter(round(pcbnew.ToMM(v.GetDrillValue()),6) for v in vias)
    notes = f"""FABRICATION NOTES - CAN RELAY CARD REV {args.revision}
Two-layer prototype. Source: current project, see separate export manifest.
FR-4, thickness 1.6 mm, outline 99.75 x 60.00 mm.
Outer copper: 1 oz design assumption. ENIG surface finish recommended.
Select thickness, copper, finish, color and quantity in the order form.

No blanket epoxy-fill or copper-capping process is requested in this export.
Follow supplied soldermask data. Do not cover J6 Pogo contact surfaces with
soldermask; do not apply solder paste to J6. The customer accepts unfilled
J6 contact-pad vias for the prototype. Do not fill component/mounting holes.
Via-in-pad elsewhere (including U1 thermal pad) remains an assembly process
consideration: coordinate solder wicking / underside tenting with assembler.
No assembly or paste-aperture redesign has been made by this export.

GTL/GBL copper; GTS/GBS mask; GTO/GBO legend; GTP/GBP paste;
GM1 outline; separate PTH/NPTH Excellon (mm, decimal, absolute, unmirrored).
Paste is provided for stencil use; this is not a BOM or placement package.
"""
    (gerbers/'FABRICATION_NOTES.txt').write_text(notes,encoding='ascii')
    for name,digest in originals.items():
        if sha(root/name) != digest:
            raise RuntimeError(f'Source changed during export: {name}')
    manifest = {'source_sha256':originals,'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip(),'commands':commands,'via_count':len(vias),'via_drill_mm':dict(diameters),'files_sha256':{p.name:sha(p) for p in sorted(gerbers.iterdir())},'sources_unchanged':True}
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
    archive = out/f"CAN_RELAY_REV{args.revision.replace('.', '')}_JLCPCB.zip"
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(gerbers.iterdir()):
            z.write(p,p.name)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
    print('ZIP',archive,'BYTES',archive.stat().st_size,'SHA256',sha(archive))


if __name__ == '__main__':
    main()
