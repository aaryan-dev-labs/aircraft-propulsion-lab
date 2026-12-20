# Scratch-Built Aircraft Propulsion Lab (Phase I)

**Role:** Lead Aerospace Tinkerer & Powerplant Designer  
**Status:** Phase I Complete (IC Engine Teardown, Thrust-to-Weight Modeling & Alloy Tubing Procurement) | Phase II (Airframe Welding & Bench Firing) Scheduled Post-Board Exams  

### Engineering Objective
Reverse-engineering a salvaged single-cylinder automotive internal combustion (IC) engine into a lightweight, flight-capable propulsion powerplant for a custom ultralight tubular airframe. Built from first-principles physics, mechanical teardown logs, and custom aluminum vibration-damped mounting structures.

### Phase I Technical Milestones
* **Powerplant Teardown & Weight Reduction:** Stripped non-essential automotive castings, flywheel excess mass, and auxiliary housings to optimize power-to-weight ratio for flight-envelope requirements.
* **Thrust-to-Weight & Propeller Sweep Modeling:** Built `src/propulsion_sim.py` to model static propeller thrust and airframe thrust-to-weight margins across 2,000-7,000 RPM operating bands.
* **Structural Airframe & Mount Engineering:** Completed vibration stress load calculations, custom aluminum engine-mount geometry, and procurement of aircraft-grade structural alloy tubing.

### Repository Structure
* `src/propulsion_sim.py` : Python physics simulation modeling engine RPM sweep, estimated static thrust, and flight-readiness thresholds.
* `media/` : Engineering notebook pencil sketches, IC engine teardown photographs, and structural alloy tubing logs.
