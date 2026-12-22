import math

def polyline_svg(values: list[float], width: int = 400, height: int = 200) -> str:
    if not values or width < 40 or height < 40 or not all(math.isfinite(value) for value in values):
        raise ValueError("provide finite values and a canvas at least 40 by 40")
    low, high = min(values), max(values)
    span = high - low or 1.0
    points = []
    for index, value in enumerate(values):
        x = 20 + index * (width - 40) / max(1, len(values) - 1)
        y = height - 20 - (value - low) * (height - 40) / span
        points.append(f"{x:.2f},{y:.2f}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" '
            f'aria-label="Line chart for {len(values)} values"><polyline fill="none" stroke="#176b87" '
            f'stroke-width="2" points="{" ".join(points)}"/></svg>')
