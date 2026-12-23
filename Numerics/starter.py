"""Optional data helpers for BAM Numerics. No installation step.

In your own file in this directory, use e.g. 'from starter import keeling'.
All paths are relative to this file. Each helper can be used independently.
"""
import csv
from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parent / "data"


def keeling(through=None):
    """Return decimal dates and monthly mean CO2 in ppm, optionally through a calendar year.

    Use keeling(through=2005) for degree selection. Once the choice is
    recorded, keeling() returns the full series of 824 monthly means.
    """
    dates, means = [], []
    with (DATA / "co2_mm_mlo_datahub.csv").open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            if through is not None and int(row["Date"][:4]) > through:
                break
            dates.append(float(row["Decimal Date"]))
            means.append(float(row["Average"]))
    return np.array(dates), np.array(means)


def deblur_data():
    """Return the fixed standard normal draw z and a 160 by 160 image in [0,1]."""
    z = np.loadtxt(DATA / "noise200.csv")
    X = np.loadtxt(DATA / "text160.csv", delimiter=",") / 255.
    return z, X


def routes():
    """Return the raw (source, destination) pairs and a name lookup for display.

    The pairs still include duplicate routes and the self-loop.
    Some codes have no name in the metadata. Use names.get(code, code).
    """
    with (DATA / "routes.dat").open(encoding="utf-8", newline="") as stream:
        raw = [(row[2], row[4]) for row in csv.reader(stream)]
    names = {}
    with (DATA / "airports.dat").open(encoding="utf-8", newline="") as stream:
        for row in csv.reader(stream):
            for code in (row[4], row[5]):
                if code != r"\N":
                    names.setdefault(code, row[1])
    return raw, names


if __name__ == "__main__":
    early_t, early_y = keeling(through=2005)
    assert len(early_t) == len(early_y) == 574 and early_t.max() < 2006
    t, y = keeling()
    assert np.array_equal(early_t, t[:574]) and np.array_equal(early_y, y[:574])
    z, X = deblur_data()
    pairs, names = routes()
    assert t.shape == y.shape == (824,) and np.all(np.diff(t) > 0) and y.min() > 0
    assert z.shape == (200,) and X.shape == (160, 160) and 0 <= X.min() <= X.max() <= 1
    assert len(pairs) == 67663 and "BSL" in names
    print("Data check passed. Choose the helper for your topic.")
