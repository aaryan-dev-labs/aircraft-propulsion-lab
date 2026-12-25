# Experimental Ultralight Airframe & Powertrain Lab

**Role:** Lead Aerospace Builder & Powerplant Designer  
**Location:** Rohtak / Haryana, India  
**Status:** Phase 1 Active (16.05 kg Tubular Structural Jig & Geometry Calibration) | Phase 2 (Sub-Scale Powertrain & 2.8:1 PSRU Testbed) | Phase 3 (Adapted 796cc Suzuki Alto / Maruti 800 F8-Series Integration)

### Project Overview & Engineering Strategy
* **Phase 1 - Modular Tubular Airframe & Geometry Calibration:** Designing and assembling a 16.05 kg high-wing skeletal airframe from 1.0-inch and 0.75-inch thin-walled steel tubing (1.04 mm wall) using 3 mm gusset plates and M6 fasteners to verify cross-diagonal symmetry (`77.25 in` within `2 mm` tolerance) and Center of Gravity (`25%-32% MAC`).
* **Phase 2 - Sub-Scale Powertrain & Vibration Isolation:** Prototyping rubber isolation mounts and a `2.8:1` belt-driven Propeller Speed Reduction Unit (PSRU) on a compact testbed prior to full powerplant integration.
* **Phase 3 - Adapted F8-Series Powerplant Integration:** Integrating an adapted 796cc F8-series engine (~52 kg) with mass reduction and dual tapered roller thrust bearings for ground instrumentation trials.

### Key Engineering Calculations
* **Main Axle Bending Stress Optimization:** Shifting wheel hubs inboard from a `60-inch` track (`15 in` cantilever arm, `292.5 MPa` stress) to a `36-inch` track (`4.35 in` arm) reduced landing bending stress by 71% to `85.5 MPa`, achieving a Factor of Safety (`FoS`) of `2.81`.
* **Propeller Tip Mach Limit & 2.8:1 Belt PSRU:** Introducing a `2.8:1` belt reduction lowers `7,000 RPM` engine speed to `2,500 RPM` propeller speed (`176.7 m/s`, `Mach 0.52`) while multiplying torque by `2.69x`.
* **Wing Loading & Stall Envelope:** High-wing geometry (`24 ft` span, `4.0 ft` chord, `96 sq ft` / `8.92 m^2` area) yields a wing loading of `231.0 N/m^2` and an estimated stall speed of `16.7 m/s` (`60.2 km/h`) at `210 kg` MTOW.

### Repository Structure
* `src/propulsion_sim.py` : Aerodynamic stall speed, propeller tip Mach sweep, and 2.8:1 PSRU simulation.
* `src/structural_sim.py` : Main axle cantilever bending stress (`292.5 MPa -> 85.5 MPa`), floor diagonal symmetry, and CoG moment balance solver.
* `src/flight_envelope.py` : 796cc F8-series PSRU torque multiplier (`2.69x`) and climb rate estimator.
* `docs/cutting_schedule.md` : Complete zero-wastage linear tube cutting matrix across five 20-ft raw steel stocks.

### Simulation Telemetry & Hand-Drawn Design Gallery

| PSRU Torque & Climb Rate Simulation | Aerodynamics & Axle Stress Solver |
| :---: | :---: |
| ![PSRU Climb Sim](media/sim-flight.png) | ![Structural Sim](media/sim-struct.png) |

| Ultralight Airframe Side & Top Planform Sketch | Front-View Strut & Landing Gear Geometry Sketch |
| :---: | :---: |
| ![Planform Sketch](media/sketch-planform.jpeg) | ![Front Sketch](media/sketch-front.jpeg) |
