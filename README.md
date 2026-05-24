# Sensor Simulator

Realtime temperature and pressure simulator using Python.

## Features

- Simulates realtime temperature data
- Simulates realtime pressure data
- Updates every 1 second
- Random noise added for realistic behavior

---

## Sensor Ranges

### Temperature
- Minimum: 25 °C
- Maximum: 35 °C

### Pressure
- Minimum: 0.9 bar
- Maximum: 1.5 bar

---

## Update Interval

- Sensor update rate: 1 second

---

## Requirements

- Python 3.x

---

## Run the Program

```bash
python sensor_simulator.py
```

---

## Example Output

```text
Temperature : 30.12 °C
Pressure    : 1.18 bar
--------------------------------

Temperature : 31.03 °C
Pressure    : 1.25 bar
--------------------------------
```

---

## Future Improvements

- MQTT publishing
- SQLite logging
- Node-RED integration
- Realtime dashboard
- CSV export
- SCADA simulation