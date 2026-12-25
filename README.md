# Experimental Ultralight Airframe & Powertrain Lab

**Role:** Lead Aerospace Builder & Powerplant Designer  
**Location:** Rohtak / Haryana, India  
**Status:** Phase 1 Active (16.05 kg Tubular Structural Jig & Geometry Calibration) | Phase 2 (150-200cc Scrapyard Motorcycle Testbed & 2.8:1 PSRU) | Phase 3 (Stripped 796cc Suzuki Alto / Maruti 800 F8-Series Integration)

### Project Motivation & Three-Phase Engineering Strategy
Building a full-scale experimental ultralight testbed on a student budget requires strict mass discipline, structural safety margins, and staged testing rather than high-risk trial-and-error:
* **Phase 1 - Modular Tubular Airframe & Geometry Calibration (Current):** Fabricating a 16.05 kg high-wing skeletal airframe from 1.0-inch and 0.75-inch thin-walled steel tubing (1.04 mm wall) using temporary saddle clamps, 3 mm steel gusset plates, and M6 fasteners to verify cross-diagonal symmetry (`77.25 in` within `2 mm` tolerance) and Center of Gravity (`25%-32% MAC`) prior to Argon-purged TIG fusion welding.
* **Phase 2 - Sub-Scale Powertrain & Vibration Testbed:** Sourcing a compact 150-200cc scrapyard motorcycle engine (~15-18 kg) to safely prototype rubber U-bolt isolation mounts and a `2.8:1` belt-driven Propeller Speed Reduction Unit (PSRU) without risking the primary automotive engine block.
* **Phase 3 - Adapted Maruti/Alto F8-Series Powerplant Integration (Target: Spring 2027):** Integrating a stripped 796cc F8-series engine (~52 kg) with clutch/gearbox mass reduction and dual tapered roller thrust bearings for tethered static thrust trials under Indian DGCA ultralight safety rules.

### Key Engineering Trade-Offs & Validated Calculations
* **Main Axle Cantilever Bending Stress Optimization:** Initial wheel placement at the outer ends of the `60-inch` axle (`15 in` cantilever arm) generated `293 MPa` bending stress under a `2.2g` landing load (`1,100 N`/wheel), exceeding safe yield limits. Shifting wheel hubs inboard to a `36-inch` track (`4.35 in` arm) reduced stress by 71% to `85 MPa`, achieving a Factor of Safety (`FoS`) of `2.82`.
* **Propeller Tip Mach Limit & 2.8:1 Belt PSRU:** At `7,000 RPM` direct drive, a `1.35 m` propeller reaches `494.8 m/s` (`Mach 1.44`, supersonic drag divergence). Introducing a `2.8:1` belt reduction lowers propeller speed to `2,500 RPM` (`176.7 m/s`, `Mach 0.515`) while multiplying torque by `2.69x`.
* **Wing Loading & Stall Envelope:** High-wing geometry (`24 ft` span, `4.0 ft` chord, `96 sq ft` / `8.92 m^2` area) yields a wing loading of `230.9 N/m^2` (`~4.82 lb/sq ft`) and an estimated stall speed of `16.7 m/s` (`~60 km/h`) at `210 kg` MTOW.

### Repository Structure
* `src/propulsion_sim.py` : Aerodynamic stall speed, propeller tip Mach sweep, and 2.8:1 PSRU torque simulation.
* `src/structural_sim.py` : Main axle cantilever bending stress (`293 MPa -> 85 MPa`), floor diagonal symmetry, and CoG moment balance solver.
* `docs/cutting_schedule.md` : Complete zero-wastage linear tube cutting matrix across five 20-ft raw steel stocks.
* `media/` : Workshop fabrication photographs and handwritten engineering notebook logs (uploading after Tuesday workshop session).

### Safety & Regulatory Protocol
All structural fabrication uses eye, ear, and hand protection. Temporary U-bolts and gusset plates are strictly restricted to dry spatial alignment; full Argon back-purged TIG welding and Nyloc self-locking fasteners are mandatory before any dynamic engine run. All static thrust trials are conducted outdoors with wheel chocks and steel ground tethers.

### Simulation Telemetry & Hand-Drawn Design Gallery

| PSRU Torque & Climb Rate Simulation | Aerodynamics & Axle Stress Solver |
| :---: | :---: |
| ![PSRU Climb Sim](media/sim-flight.png) | ![Structural Sim](media/sim-struct.png) |

| Ultralight Airframe Side & Top Planform Sketch | Front-View Strut & Landing Gear Geometry Sketch |
| :---: | :---: |
| ![Planform Sketch](media/sketch-planform.jpeg) | ![Front Sketch](media/sketch-front.jpeg) |

### Simulation Telemetry & Hand-Drawn Design Gallery

| PSRU Torque & Climb Rate Simulation | Aerodynamics & Axle Stress Solver |
| :---: | :---: |
| ![PSRU Climb Sim](media/sim-flight.png) | ![Structural Sim](media/sim-struct.png) |

| Ultralight Airframe Side & Top Planform Sketch | Front-View Strut & Landing Gear Geometry Sketch |
| :---: | :---: |
| ![Planform Sketch](media/sketch-planform.jpeg) | ![Front Sketch](media/sketch-front.jpeg) |
