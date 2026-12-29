# Orbit

[Back to the profile](../README.md) · [Python source](../orbit.py)

The two numbers in the corner count turns. The first controls how many times the curve circles the center of the ring. The second controls how often it wraps around the tube.

[![Two turns around the ring and three around the tube](../assets/orbit-3.svg)](../assets/orbit-3.svg)
[![Two turns around the ring and five around the tube](../assets/orbit-5.svg)](../assets/orbit-5.svg)

## Draw a variation

Save [orbit.py](../orbit.py) and run it with Python 3.9 or newer. It uses only the standard library.

```sh
python orbit.py 5
```

Open `assets/orbit-5.svg` beside the script in a browser. Try any integer from 1 to 9. The default is 3.

## How a line becomes a ribbon

For each angle `t` from 0 to a full turn, the program calculates a point in three dimensions. A second angle controls the distance from the center and the height above the ring.

```python
angle = n * t + phase
r = 122 + radius * cos(angle)
x = r * cos(2 * t - 0.45)
y = r * sin(2 * t - 0.45)
z = radius * sin(angle)
```

The SVG uses `x` and `0.81 * y - 0.59 * z` to show the ring at a tilt. Each pass changes the tube radius and starting angle slightly. Where neighboring lines crowd together, the ribbon looks solid. Where they spread apart, you can see the individual strokes.
