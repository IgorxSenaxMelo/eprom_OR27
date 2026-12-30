"""Random group problems: latent consensus plus individual noise."""
import numpy as np

def problem(rng, E, n, K, sr, sw, halo=0.0):
    """Latent consensus + individual noise (sr: ratings, sw: importance)."""
    T = rng.uniform(2, 8, (n, K)); imp = rng.uniform(1, 9, K)
    R, V = [], []
    for e in range(E):
        s = np.clip(np.rint(imp + sw * rng.normal(size=K)), 1, 9)
        v = np.clip(1 + s.max() - s, 1, 9)              # reference = most important = 1
        noise = rng.normal(size=(n, K))
        if halo:                                        # favourite pushed up on the criteria the DM values
            fav = rng.integers(n); noise[fav] += halo * (s - s.mean()) / (s.std() + 1e-9)
        R.append(np.clip(np.rint(T + sr * noise), 1, 9)); V.append(v)
    return np.array(R).astype(int), np.array(V, float)

