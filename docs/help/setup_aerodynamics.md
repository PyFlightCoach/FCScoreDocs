# Aircraft setup: Aerodynamics

How the aircraft turns the airflow into force: lift against the angle of attack (α) and side force against the sideslip (β), from its usual flights together.

## The tiles
- **Lift slope**: how quickly lift builds with the angle of attack, CL per radian (and per degree), from the fit. A wing alone gives about 4.5 to 5.5 per radian at model aspect ratios; the fuselage and tailplane add to it.
- **Zero lift**: the angle of attack with no lift, measured from the autopilot's x axis rather than the wing's chord. A change means the autopilot moved in the fuselage or the wing's incidence changed.
- **Lift flown**: the least and most lift coefficient flown, over bins with at least 10 samples.
- **Side-force slope**: how quickly side force builds with sideslip. Steeper is more fuselage and fin side area working in knife edge.

## The charts
Each point is the middle angle over the samples with that much lift (or side force); the bar spans the middle half of them. The straight line is the fit's. Where the lift points bend away from it at the top, the wing is approaching the stall.

The angles come from the airspeed: the ground speed less the wind the fit found, so gusts spread them. CL and CY need the aircraft's flying mass and wing area (set them on its card under My Planes); without them an assumed wing loading of 60 g/dm² is used. They only scale the CL and CY axes: the shape of the curves and the angles do not change.
