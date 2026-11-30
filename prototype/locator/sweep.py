"""Distance sweep (#16): 8 distances x 12 directions x 3 noise levels = 288 cases.

    python -m locator.sweep        run from prototype/; prints the pass count and every failure
"""

import itertools

from locator.config import DISTANCE_HYDROPHONES
from locator.locate import estimateDistance
from locator.simulate import makeSound, recordAtHydrophones, sourceAtAngle

DISTANCES_M = [25, 50, 75, 100, 150, 200, 300, 500]
DIRECTIONS_DEG = list(range(0, 360, 30))
NOISE_LEVELS = [0.0, 0.3, 1.0]
TOLERANCE = 0.10


def runSweep():
    """Return a list of (distance, direction, noise, estimate, errorPct, passed)."""
    sound = makeSound(0.05)
    results = []
    cases = itertools.product(DISTANCES_M, DIRECTIONS_DEG, NOISE_LEVELS)
    for seed, (distance, direction, noise) in enumerate(cases):
        source = sourceAtAngle(direction, distance, DISTANCE_HYDROPHONES)
        recordings = recordAtHydrophones(sound, source, noise,
                                         hydrophones=DISTANCE_HYDROPHONES, seed=seed)
        estimate = estimateDistance(recordings, DISTANCE_HYDROPHONES)
        errorPct = (estimate - distance) / distance * 100
        results.append((distance, direction, noise, estimate, errorPct,
                        abs(errorPct) <= TOLERANCE * 100))
    return results


def main():
    results = runSweep()
    passed = sum(1 for r in results if r[5])
    print(f"{passed} of {len(results)} cases within {TOLERANCE:.0%}")
    for distance, direction, noise, estimate, errorPct, ok in results:
        if not ok:
            print(f"  FAIL {distance} m, {direction} deg, noise {noise}: "
                  f"{estimate:.1f} m ({errorPct:+.1f}%)")


if __name__ == "__main__":
    main()
