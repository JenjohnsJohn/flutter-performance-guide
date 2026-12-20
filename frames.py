import math
import sys
import csv

def summary(samples, hz):
    if not math.isfinite(hz) or hz <= 0 or not samples:
        raise ValueError('Provide a refresh rate and at least one frame')
    if any(not math.isfinite(x) or x < 0 for x in samples):
        raise ValueError('Invalid duration')
    ordered = sorted(samples)
    return dict(p95_ms=ordered[math.ceil(.95*len(samples))-1],
                over_budget=sum(x > 1000/hz for x in samples), count=len(samples))

if __name__ == '__main__':
    with open(sys.argv[1]) as file:
        data = list(csv.DictReader(file))
    for stage in ('build_ms','raster_ms'):
        print(stage, summary([float(r[stage]) for r in data], float(sys.argv[2])))
