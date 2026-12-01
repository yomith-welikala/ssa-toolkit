from sgp4.api import SatrecArray

from ssa_toolkit.catalogue import load_catalogue
from ssa_toolkit.propagate import propagate_chunked
from ssa_toolkit.timeconv import calendar_to_jd

DATA_PATH = "data/full.json"
N_STEPS = 10080
STEP_S = 60
CHUNK_STEPS = 360
START = (2026, 12, 1, 0, 0, 0)


def main():
    sats, ids, failures = load_catalogue(DATA_PATH)
    arr = SatrecArray(sats)
    jd0, fr0 = calendar_to_jd(*START)
    count, elapsed, peak_mb, first_errors = propagate_chunked(
        arr, jd0, fr0, N_STEPS, STEP_S, CHUNK_STEPS
    )
    print(f"objects loaded: {len(sats)}")
    print(f"objects failed to load: {len(failures)}")
    print(f"number of steps: {N_STEPS}")
    print(f"step size in seconds: {STEP_S}")
    print(f"chunk size in steps: {CHUNK_STEPS}")
    print(f"start date: {START}")
    print(f"elapsed seconds: {elapsed:.1f}")
    print(f"peak memory in mb: {peak_mb:.1f}")
    print(f"non zero entries: {count}")
    print(f"number of objects failed during propagation: {len(first_errors)}")
    print(f"load failures: {failures}")

    with open("docs/failed_objects.csv","w") as out:
        out.writelines("NORAD ID,first failing step,code\n")
        for row, (step,code) in first_errors.items():
            out.writelines(f"{ids[row]},{step},{code}\n")


if __name__ == "__main__":
    main()
