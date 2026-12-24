# SPDX-License-Identifier: GPL-3.0-or-later
"""Pins that come along when another one is moved (Pull Other Pins), as cloth does that only lies there.

While a pin is dragged, each of the others holds with a limited force: what it carried when the drag began, and SLIP of the
garment's weight more. Pulled harder it gives way, whatever the direction. So the pins beside and below the dragged one come
along once the cloth between them is tight, those further off later and less, what no pull reaches stays, and a drag that
goes back lets them go back. After the drag those that came along hold the cloth where it is now (newton_vbd._pin_along_end).
Plain arrays, no GPU: positions and places in m, forces in N."""
import numpy as np

SLIP = 0.2         # of the garment's weight
SETTLE = 12        # frames between the end of a drag and the pins holding fast again, the dragged one having arrived
LATEST = 60        # frames after a drag they hold fast at the latest (a dragged pin the cloth keeps from its place)
STAY = 0.001       # m: a pin that has come along less goes back to its own place


class Along:
    """One drag of the pins `moved`. `of`: each held point's pin, `k` its N/m (0: switched off), `places` where it is held,
    `x` where it is."""

    def __init__(self, of, k, places, x, moved, weight):
        self.of, self.n = of, int(of.max()) + 1
        self.most = self.pull(k, places, x) + SLIP * weight
        self.most[list(moved)] = np.inf
        held = np.bincount(of, k, self.n) > 0
        self.free = [j for j in range(self.n) if held[j] and j not in moved]
        self.was = np.array(x)

    def pull(self, k, places, x):
        """What each pin pulls with, in all."""
        f = k[:, None] * (places - x)
        return np.linalg.norm([np.bincount(self.of, f[:, c], self.n) for c in range(3)], axis=0)

    def stiffness(self, k, places, x):
        """The points' N/m in the coming frame: no pin pulls with more than it holds, where its points will be at the frame's
        end if they go on as in the last one."""
        now, then = self.pull(k, places, x), self.pull(k, places, 2.0 * x - self.was)
        self.was = np.array(x)
        return k * np.minimum(1.0, self.most / np.maximum(np.maximum(then, 0.5 * now), 1e-9))[self.of]

    def gone(self, places, x):
        """The pins that have come along, by how far (m)."""
        far = np.bincount(self.of, np.linalg.norm(places - x, axis=1), self.n) / np.maximum(np.bincount(self.of, minlength=self.n), 1)
        return {j: float(far[j]) for j in self.free if far[j] > STAY}
