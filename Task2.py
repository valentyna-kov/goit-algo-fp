
import argparse
import math
import matplotlib.pyplot as plt

def pythagoras_tree(ax: plt.Axes, x: float, y: float, length: float, angle_rad: float, level: int, scale: float = 0.7, branch_angle_deg: float = 45):
    '''
        Draw Pythagoras tree as a binary fractal crown of segments
        Args:
            ax: matplotlib Axes to draw on
            x, y: starting point of the current "branch"
            length: length of the current branch
            angle_rad: direction of the branch (in radians, 0 - to the right, pi/2 - upwards)
            level: current recursion depth (0 - stop)
            scale: scaling factor for the length of the descendants
            branch_angle_deg: branching angle (in degrees), default is 45°
    '''
    if level == 0 or length <= 0:
        return

    # last segment of the branch
    x2 = x + length * math.cos(angle_rad)
    y2 = y + length * math.sin(angle_rad)

    ax.plot([x, x2], [y, y2], linewidth=max(1.0, level * 0.6), color="#2c7fb8")

    ang = math.radians(branch_angle_deg)
    new_len = length * scale

    # left and right branches
    pythagoras_tree(ax, x2, y2, new_len, angle_rad + ang, level - 1, scale, branch_angle_deg)
    pythagoras_tree(ax, x2, y2, new_len, angle_rad - ang, level - 1, scale, branch_angle_deg)

def parse_args() -> argparse.Namespace:
    '''
        Parse command line arguments.
    '''
    p = argparse.ArgumentParser(
        description="Visualization of the Pythagorean tree fractal using recursion."
    )
    p.add_argument(
        "--level", "-l",
        type=int,
        default=10,
        help="level of recursion (default: 10)"
    )
    p.add_argument(
        "--angle", "-a",
        type=float,
        default=45.0,
        help="branching angle in degrees (default: 45)"
    )
    return p.parse_args()

def main():
    args = parse_args()

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_aspect("equal")
    ax.axis("off")

    # start tree trunk - upwards from the bottom of the frame
    start_x, start_y = 0.0, -1.0
    start_len = 1.0

    pythagoras_tree(ax, start_x, start_y, start_len, math.pi / 2, args.level, 0.7, args.angle)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()