"""Rebuild the wide-notch USB board from the OpenAstroGuider v1.0 export.

See README.md for the exact input file and upstream attribution. All geometric
coordinates are in millimeters, viewed from the component side.
"""

import argparse
from hashlib import sha256
from io import BytesIO
from itertools import product
from math import cos, radians, sin
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

RELEASE = Path(__file__).with_name("OAGv3-USB-27.5-28mm-wide-notch-Gerbers.zip")
SOURCE = '91d7504b0cfaa76c1b24711e916b2221064498a0c3e12a5376b0ed5a359b7983'
PROFILE = 'Gerber_BoardOutlineLayer.GKO'
PLANE = 'Gerber_BottomLayer.GBL'
DRILL = 'Drill_PTH_Through.DRL'
COPPER = {'Gerber_TopLayer.GTL', 'Gerber_BottomLayer.GBL'}
MASK = {'Gerber_TopSolderMaskLayer.GTS', 'Gerber_BottomSolderMaskLayer.GBS'}


def once(data, before, after):
    if data.count(before) != 1:
        raise ValueError(f'Expected exactly one match for {before!r}')
    return data.replace(before, after)


def move_mounts(name, data):
    """Change the four mounting drills and their pads and mask openings."""
    if name == DRILL:
        data = once(data, b';Holesize 5 = 2.501 mm', b';Holesize 5 = 3.200 mm')
        data = once(data, b'T05C2.501', b'T05C3.200')
    elif name in COPPER:
        data = once(data, b'%ADD16C,4.0000*%', b'%ADD16C,3.7200*%')
    elif name in MASK:
        # Retain the source mask expansion of 0.0508 mm per side.
        data = once(data, b'%ADD15C,4.1016*%', b'%ADD15C,3.8216*%')
    else:
        return data

    # ±13.875 mm lies halfway between ±13.750 and ±14.000 on each axis.
    # Excellon is metric 3:3. EasyEDA used metric 4:5 for the copper/mask.
    for sx, sy in product((b'', b'-'), repeat=2):
        if name == DRILL:
            pattern = b'X' + sx + b'%sY' + sy + b'%s\n'
            old, new = b'013750', b'013875'
        else:
            pattern = b'X' + sx + b'%sY' + sy + b'%sD03*\n'
            old, new = b'1375003', b'1387500'
        data = once(data, pattern % (old, old), pattern % (new, new))
    return data


def coords(x, y, axes="XY"):
    return f"{axes[0]}{round(x * 100000)}{axes[1]}{round(y * 100000)}"


def profile(old):
    """Two closed routes. Inside corners at the cable opening are R1."""
    records = [old.split('D10*\n')[0].rstrip(), '%LPD*%', 'D10*', 'G75*']

    def start(x, y):
        records.extend(['G01*', coords(x, y)+'D02*'])

    def line(x, y):
        records.append(coords(x, y)+'D01*')

    def arc(x, y, i, j, cw=False):
        records.extend(['G02*' if cw else 'G03*',
                        coords(x, y)+coords(i, j, 'IJ')+'D01*', 'G01*'])

    # Retain the straight edges. Snap the 0.002 mm variation on the top
    # edge to the square datum so there are no overlapping endpoints.
    a = 15.99994
    start(-a, -a)
    line(-a, a)
    line(-9.50, a)
    line(-9.50, 10.70)
    arc(-8.50, 9.70, 1, 0)
    line(5.00, 9.70)
    arc(6.00, 10.70, 0, 1)
    line(6.00, a)
    line(a, a)
    line(a, -a)
    line(-a, -a)

    # The original inner edge at x=4.7 would intersect the new notch.
    # Use tangent curves to leave a 2.70 mm web. Close the two small
    # gaps at the opposite end of the window with a tangent R2.8 arc.
    start(0, -14.351)
    line(0, -7.747)
    line(4.70, -7.747)
    line(4.70, 5.90)
    arc(5.70, 6.90, 1, 0, cw=True)
    arc(8.70, 9.90, 0, 3)
    line(8.70, 12.716)
    arc(9.70, 13.716, 1, 0, cw=True)
    line(10.916, 13.716)
    arc(13.716, 10.916, 2.80, 0)
    line(13.716, -10.541)
    arc(10.541, -13.716, 0, -3.175)
    line(10.541, -14.351)
    line(0, -14.351)
    return '\n'.join(records + ['M02*', ''])


def quarter(x, y, r, start, end):
    """Sample a region corner in five-degree steps (under 0.003 mm error)."""
    sign = 1 if end > start else -1
    angles = range(start, end + sign, 5 * sign)
    return [(x + r * cos(radians(a)), y + r * sin(radians(a))) for a in angles]


def contour(data, start, end, points):
    first, last = start + 'D01*\n', end + 'D01*\n'
    if data.count(first) != 1 or data.count(last) != 1:
        raise ValueError('Unexpected bottom plane contour')
    i = data.index(first)
    j = data.index(last, i) + len(last)
    if 'G37*' in data[i:j]:
        raise ValueError('Contour crosses a region boundary')
    return data[:i] + ''.join(coords(*p) + 'D01*\n' for p in points) + data[j:]


def plane(old):
    # Dark outer pour. The new contour sits 0.30 mm behind the notch.
    under_notch = [(-9.80, 15.74)]
    under_notch += quarter(-8.50, 10.70, 1.30, 180, 270)
    under_notch += quarter(5.00, 10.70, 1.30, 270, 360)
    under_notch += [(6.30, 15.74)]
    new = contour(old, 'X-936091Y1574292', 'X236067Y1574292', under_notch)
    # First clear region. Follow the revised window so the plane remains
    # continuous, with 2.10 mm of copper in the 2.70 mm wide neck.
    window = [(13.97508, 5.50), (14.016, 5.90)]
    window += quarter(13.716, 10.916, .30, 0, 90)
    window += quarter(13.716, 13.716, 2.50, 270, 180)[1:]
    window += quarter(10.916, 13.716, .30, 0, 90)[1:]
    window += quarter(9.70, 12.716, 1.30, 90, 180)
    window += quarter(5.70, 9.90, 2.70, 0, -90)
    window += quarter(5.70, 5.90, 1.30, 90, 180)[1:]
    window += [(4.44093, 5.50)]
    return contour(new, 'X1397508Y1091742', 'X444093Y1371447', window)


def build(source):
    """Apply the mounting changes and reroute the board outline and plane."""
    raw = source.read_bytes()
    if sha256(raw).hexdigest() != SOURCE:
        raise ValueError("Use the original December 2023 Gerber ZIP linked in README.md")
    with ZipFile(BytesIO(raw)) as archive:
        original = {name: archive.read(name) for name in archive.namelist()}
    layers = {name: move_mounts(name, data) for name, data in original.items()}
    for name, transform in ((PROFILE, profile), (PLANE, plane)):
        layers[name] = transform(layers[name].decode("ascii")).encode("ascii")
    changed = {name for name in layers if layers[name] != original[name]}
    if changed != COPPER | MASK | {DRILL, PROFILE}:
        raise ValueError(f"Unexpected changed layers {changed}")
    return layers


def verify(path, layers):
    with ZipFile(path) as archive:
        if sorted(archive.namelist()) != sorted(layers):
            raise ValueError(f"Unexpected file list in {path}")
        for name, expected in layers.items():
            if archive.read(name) != expected:
                raise ValueError(f"File differs in {path} — {name}")
    print(f"Verified all {len(layers)} files in {path.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Original OpenAstroGuider Gerber ZIP")
    parser.add_argument("--output", type=Path, help="Write a new ZIP instead of checking the release")
    args = parser.parse_args()
    layers = build(args.source)
    if args.output:
        with ZipFile(args.output, "x") as target:
            for name, data in layers.items():
                # Keep the original release timestamp for repeatable builds.
                info = ZipInfo(name, date_time=(2026, 12, 28, 23, 48, 28))
                info.create_system = 3
                target.writestr(info, data, compress_type=ZIP_DEFLATED)
    verify(args.output or RELEASE, layers)


if __name__ == "__main__":
    main()
