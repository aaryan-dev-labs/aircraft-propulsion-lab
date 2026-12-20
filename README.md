# Experimental Ultralight Airframe & Powertrain Lab

**Role:** Lead Aerospace Builder & Powerplant Designer  
**Status:** Phase 1 Active (16.05 kg Tubular Structural Jig & Geometry Calibration) | Phase 2 (150-200cc Scrapyard Motorcycle Testbed & 2.8:1 PSRU) | Phase 3 (Stripped 796cc Suzuki Alto / Maruti 800 F8-Series Integration)  

### Iterative Three-Phase Engineering Strategy
* **Phase 1 - Modular Tubular Airframe & Geometry Calibration (Current):** Fabricating a 16.05 kg high-wing skeletal airframe from 1.0-inch and 0.75-inch thin-walled steel tubing (1.04 mm wall) using 3 mm steel gusset plates, saddle (fish-mouth) notches, and M6 fasteners to verify cross-diagonal symmetry (`77.25 in` within `2 mm` tolerance) and Center of Gravity (`25%-32% MAC`) prior to Argon-purged TIG welding.
* **Phase 2 - Sub-Scale Powertrain & Vibration Testbed:** Sourcing a compact 150-200cc scrapyard motorcycle engine to prototype U-bolt rubber isolation mounts and a 2.8:1 belt-driven Propeller Speed Reduction Unit (PSRU) without risking the primary automotive powerplant.
* **Phase 3 - Adapted Maruti/Alto F8-Series Integration (Target: Spring 2027):** Integrating a stripped 796cc F8-series engine block (~52 kg) with clutch/gearbox mass reduction and dual tapered roller thrust bearings for tethered ground thrust trials under Indian DGCA ultralight safety rules.

### Key Engineering Trade-Offs & Calculations
* **Main Axle Bending Stress Optimization:** Shifting dual 16-inch wheels inboard from the outer tips of the 60-inch axle (`15 in` cantilever arm, `293 MPa` stress) to a `36-inch` wheel track (`4.35 in` cantilever arm) reduced bending stress by 71% to `85 MPa`, achieving a Factor of Safety (`FoS`) of `2.82`.
* **Propeller Tip Mach Limit & 2.8:1 PSRU:** At `7,000 RPM` direct drive, a `1.35 m` propeller reaches `Mach 1.44` (supersonic drag/failure). Introducing a `2.8:1` belt reduction drops prop speed to `2,500 RPM` (`176.7 m/s`, `Mach 0.515`) while multiplying output torque by `2.69x`.
* **Zero-Wastage Linear Tube Cutting Matrix:** Mapped all 17 structural members across five 20-ft raw steel pipes (`100.0 ft` total linear steel, `16.05 kg` mass) with virtually zero scrap.

### Repository Structure
* `src/propulsion_sim.py` : Python aerodynamic & propulsion model computing wing loading, stall speed (`16.7 m/s`), direct vs. 2.8:1 PSRU propeller tip Mach numbers, and torque multiplication.
* `docs/` : Structural cutting schedules, bending moment calculations, and build verification logs.
