# F1 Speed Map

Visualize Formula 1 qualifying telemetry directly on the track. The fastest lap of a driver is drawn on the circuit and colored by speed, and two drivers are shown as animated markers with a live speed readout.

![Demo](demo.gif)

## Features

- Track map colored by speed (km/h), using a color scale and color bar
- Animated markers for two drivers on the same track
- Live speed display for each driver, updated on every frame
- Interactive prompts for Grand Prix, year and drivers

## Requirements

- Python 3.11 or newer
- `numpy`, `matplotlib`, `tif1`

## Installation

```bash
git clone https://github.com/<PPedroMizukwa>/f1_speed_map.git
cd f1-speed-map
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

## Usage

```bash
python f1_speed_map.py
```

The script asks for:

| Prompt | Example |
|---|---|
| Grand Prix name | `Italian Grand Prix` |
| Year | `2024` |
| Driver 1 (three-letter code) | `VER` |
| Driver 2 (three-letter code) | `NOR` |

A window opens with the animated map. The track is colored with the speed of the first driver.

## How it works

1. Telemetry for the fastest qualifying lap of each driver is loaded with `tif1`. Each sample contains the car position (`X`, `Y`) and `Speed`.
2. The lap is split into small line segments between consecutive samples (N points give N-1 segments).
3. A `LineCollection` draws all segments at once, and a colormap converts each segment's speed into a color.
4. `FuncAnimation` moves one marker per driver along the track, and updates the speed text on every frame.

## Known limitations

- The markers advance by sample index, not by real time, so the animation does not show the real time gap between drivers.
- The fastest laps may have been set under different track conditions, so comparing them is not always fair (for example, in rain-affected sessions).
- The animation interval is fixed, so the playback duration does not exactly match the real lap time.
- The color scale uses the first driver's speeds only.

## Ideas for the future

- Align both drivers by real elapsed time
- Show gear, throttle and brake data
- Use a shared color scale for both drivers
- Handle invalid input and network errors gracefully

## Credits and disclaimer

Telemetry data is retrieved with [tif1](https://pypi.org/project/tif1/), a library compatible with [FastF1](https://github.com/theOehrly/Fast-F1).

This project is unofficial and is not associated in any way with the Formula 1 companies. F1, FORMULA ONE, FORMULA 1, FIA FORMULA ONE WORLD CHAMPIONSHIP, GRAND PRIX and related marks are trade marks of Formula One Licensing B.V.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
