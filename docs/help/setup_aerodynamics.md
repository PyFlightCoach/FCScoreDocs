---
status: coming-soon
---

# Aircraft setup: Aerodynamics

How the aircraft's wing and fuselage turn the airflow into force: lift against the angle of attack (α) and side force against the sideslip (β), from its usual flights together. Slopes and angles are all per degree.

## The tiles
- **Lift slope**: how quickly lift builds with the angle of attack, CL per degree (per radian below it), from the fit. A wing alone gives about 0.08 to 0.1 per degree at model aspect ratios; the fuselage and tailplane add to it, and the wing area you give sets the scale.
- **Zero lift**: the angle of attack with no lift, measured from the autopilot's x axis rather than the wing's chord: how the autopilot sits against the aircraft's zero-lift line. A change means the autopilot moved in the fuselage or the wing's incidence changed.
- **Lift flown**: the least and most lift coefficient flown, over bins with at least 10 samples. Near the top, where the points bend away from the straight line, the wing is approaching the stall.
- **Side-force slope**: how quickly side force builds with sideslip, CY per degree. Steeper is more fuselage and fin side area working in knife edge. Zero side force away from 0° is the autopilot sitting yawed in the fuselage.

## The charts
Each point is the middle angle over the samples with that much lift (or side force); the bar spans the middle half of them. The straight line is the fit's. Where the lift points bend away from it at the top, the wing is approaching the stall.

The angles come from the airspeed: the ground speed less the wind the fit found, so gusts spread them. CL and CY need the aircraft's flying mass and wing area (set them on its card under My Planes); without them an assumed wing loading of 60 g/dm² is used. They only scale the CL and CY axes: the shape of the curves and the angles do not change.
