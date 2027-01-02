# Choosing a flight logger

Flight Coach Score scores the log that an [ArduPilot](https://ardupilot.org/) flight controller records. You can buy a ready-made logger or build your own. The parts come from the drone industry and are widely available.

## Ready-made loggers

These vendors have sold ready-made kits, in no particular order.

| Vendor | Where |
| --- | --- |
| Proton Control Systems, Inc. | [teamproton.com](https://www.teamproton.com) or eBay, "Flight Logger, PathFinder" |
| Precision Aero Products | [precisionaeroproducts.com.au](https://precisionaeroproducts.com.au) or local distributors, for example [ckaero.net](https://ckaero.net) |
| VLV International | [vlvinternational.com.au](https://vlvinternational.com.au) or local distributors, for example [hobbynet-jp.com](https://hobbynet-jp.com) |
| RombautRC | [rombautrc.com](https://rombautrc.com), SkyTracker |

![Proton Control Systems logger](images/vendor-proton.jpg){ width="240" }
![Precision Aero Products logger](images/vendor-precision-aero.jpg){ width="240" }
![VLV International logger](images/vendor-vlv.png){ width="240" }
![RombautRC SkyTracker](images/vendor-rombaut.png){ width="240" }

Whichever you buy, check its settings against [Setting up your ArduPilot logger](../instructions/scoring/logger_setup.md).

## The parts of a logger

**Flight controller.** A small computer with inertial sensors (accelerometers and gyros) and an SD card slot. Any controller that runs ArduPilot works; see ArduPilot's [list of autopilots](https://ardupilot.org/plane/docs/common-autopilots.html). Choose one with a built-in SD or microSD slot.

**GPS and compass.** Gives the position and the direction of north.

**Power supply.** You can power the logger from your receiver pack, but keeping it separate from the radio gear is safer. A 400 mAh 2S LiPo lasts a few days of flying. Some controllers also need a power module to regulate the voltage.

**SD card.** A fast, good-quality card, and a reader for your computer.

**A computer with [Mission Planner](https://ardupilot.org/planner/).** Used to install the firmware and set up the controller.

**Telemetry radio (optional).** Lets you set up and calibrate the controller without a USB cable to the model. Remove it before flight unless you use it for live data.

Next: [Building a logger](build.md) and [Fitting it in your model](fitting.md).
