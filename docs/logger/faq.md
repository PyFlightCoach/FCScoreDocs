# Logger questions

## No BIN file is created

Check that the logger is powered, has an SD card, and runs standard ArduPlane with the [recommended settings](../instructions/scoring/logger_setup.md#recommended). The board only logs while armed; see [arming](../instructions/scoring/logger_setup.md#arming).

## The log has gaps or missing data

Use a fast, good-quality SD card and reformat it (copy your logs off first). See [log data was dropped](../instructions/scoring/logger_setup.md#a5). Raising ArduPilot's `LOG_FILE_BUFSIZE` can also help on some boards.

## The flight path has steps or jumps

Redo the accelerometer and compass [calibration](build.md#4-calibrate), give the GPS antenna a clear view of the sky, mount the logger on something that damps vibration without letting it tilt, and make sure it has a steady power supply. A damaged log can often be [repaired](../instructions/scoring/log_repair.md).

## How accurate is the flight path?

About as accurate as a good GPS fix, 2 to 3 metres. ArduPilot combines the GPS with the inertial sensors, which makes the path look smoother than the GPS alone. Attitude is shown to about a degree. For comparison, a person on the ground judges distance to within tens of metres.

## Which file should I keep?

Keep the BIN files. They hold everything the logger recorded and can be analysed again as scoring improves.
