<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-titleblock-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/header-titleblock-light.svg">
    <img src="assets/header-titleblock-dark.svg" alt="Ajeet Krishnasamy, ASME technical drawing title block with animated NACA 2412 airfoil" width="100%" />
  </picture>
</p>

Mechanical Engineering graduate building standalone C++20 and Rust physics solvers (VortexCFD, CrucibleFEA, AnvilMesh), CAD and CFD/FEA validated hardware systems, flight dynamics pipelines, and spacecraft GNC. My work spans GPU Lattice Boltzmann CFD, structural and thermal finite element analysis, orbital propagation, and attitude determination and control.

<br>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/sec-01-featured-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/sec-01-featured-light.svg">
    <img src="assets/sec-01-featured-dark.svg" alt="01 Featured Systems" width="100%" />
  </picture>
</p>

<table>
<tr>
<td width="33%" align="center" valign="top">

<sub><code>CFD SOLVER</code></sub><br><br>
<img src="assets/ak-vortex-featured.webp" alt="VortexCFD 3D re-entry capsule CFD flow field" width="100%" />

### [VortexCFD](https://github.com/ajeet-krish/vortex-cfd)
**Agent-First Pure-Rust GPU CFD Solver**

`Rust` · `wgpu` · `CLI`

3D LBM/WMLES, steady FVM, CHT, and 2D RANS · `sim-contract-v2` · `fsi-cht-exchange-v1` · 65 published studies

</td>
<td width="33%" align="center" valign="top">

<sub><code>FEA SOLVER</code></sub><br><br>
<img src="assets/crucible-fea-featured.webp" alt="CrucibleFEA actuator housing thermal and shock stress contours" width="100%" />

### [CrucibleFEA](https://github.com/ajeet-krish/crucible-fea)
**Agent-First C++20 Finite Element Solver**

`C++20` · `OpenMP` · `MCP`

Structural, thermal, thermoelastic, buckling, J2 plasticity, contact · fail-closed verification · 104 tests · one-way FSI/CHT

</td>
<td width="33%" align="center" valign="top">

<sub><code>HARDWARE + FEA</code></sub><br><br>
<img src="assets/humanoid-hand-featured.webp" alt="Humanoid dexterous hand Rev C CAD render" width="100%" />

### [Humanoid Dexterous Hand](https://github.com/ajeet-krish/robotic-hand)
**Rev C 5-Finger Hand CAD &amp; Structural FEA**

`SolidCraft` · `ASME Y14.5` · `CrucibleFEA`

79 STEP solids · 4 verified poses · 4-sheet drawings · solution-verified Tet10 static, modal, and buckling FEA (Cases A to H)

</td>
</tr>
</table>

<br>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/sec-02-catalog-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/sec-02-catalog-light.svg">
    <img src="assets/sec-02-catalog-dark.svg" alt="02 Engineering Catalog" width="100%" />
  </picture>
</p>

### Hardware Systems (CAD + CFD/FEA)

<table>
<tr>
<td width="33%" align="center" valign="top">

<a href="https://github.com/ajeet-krish/liquid-rocket-injector-plate"><img src="assets/cad-liquid-rocket-injector-thumb.webp" alt="Liquid rocket injector plate and manifold section render" width="100%" /></a>

<b><a href="https://github.com/ajeet-krish/liquid-rocket-injector-plate">Liquid Rocket Injector Plate &amp; Manifold</a></b><br>
<code>SolidCraft</code> <code>VortexCFD</code> <code>CrucibleFEA</code><br>
Rev B 6-body injector with 49 orifices, Rev B3 ASME drawings, 3D LBM cold-flow CFD, and pressure-vessel Tet10 static FEA

</td>
<td width="33%" align="center" valign="top">

<a href="https://github.com/ajeet-krish/avionics-liquid-cold-plate"><img src="assets/cad-avionics-cold-plate-thumb.webp" alt="Avionics liquid cold plate open top render" width="100%" /></a>

<b><a href="https://github.com/ajeet-krish/avionics-liquid-cold-plate">Compact Spacecraft Avionics Liquid Cold Plate</a></b><br>
<code>SolidCraft</code> <code>ASME Y14.5</code> <code>CHT CFD / FEA</code><br>
4-body Z-flow cold plate with 3 internal cores, Rev B2 drawings, 12 hydraulic and 72 steady CHT cases, plus modal and proof-pressure FEA

</td>
<td width="33%" align="center" valign="top">

<a href="https://github.com/ajeet-krish/robotic-hand"><img src="assets/cad-humanoid-hand-thumb.webp" alt="Humanoid dexterous hand open pose render" width="100%" /></a>

<b><a href="https://github.com/ajeet-krish/robotic-hand">Humanoid Dexterous Hand</a></b><br>
<code>SolidCraft</code> <code>ASME Y14.5</code> <code>CrucibleFEA</code><br>
Rev C five-finger hand with 79 STEP solids, 4 verified poses, 4-sheet drawings, and multi-pose Tet10 static, modal, and buckling FEA

</td>
</tr>
<tr>
<td width="33%" align="center" valign="top">

<a href="https://github.com/ajeet-krish/qdd-actuator-module"><img src="assets/cad-qdd-actuator-thumb.webp" alt="Hollow-bore QDD actuator quarter section render" width="100%" /></a>

<b><a href="https://github.com/ajeet-krish/qdd-actuator-module">Hollow-Bore QDD Actuator Module</a></b><br>
<code>SolidCraft</code> <code>ASME Y14.5</code> <code>CHT CFD / FEA</code><br>
15-body 4:1 planetary actuator with Ø14 mm bore, Rev B3 drawings, 120 C thermal CHT ratings, and converged housing, carrier, and gear FEA

</td>
<td width="33%" align="center" valign="top">

<a href="https://github.com/ajeet-krish/motorsport-rear-wing"><img src="assets/cad-gt-rear-wing-thumb.webp" alt="GT swan-neck rear wing V4 high-load Gurney CAD render" width="100%" /></a>

<b><a href="https://github.com/ajeet-krish/motorsport-rear-wing">GT Swan-Neck Rear Wing</a></b><br>
<code>SolidCraft</code> <code>VortexCFD</code> <code>CrucibleFEA</code><br>
4-variant parametric GT wing with Rev B2 drawings, 3.0 mm LBM-LES external CFD, one-way Tet10 FSI, and solid and hollow modal FEA

</td>
<td width="33%" align="center" valign="top">

<a href="https://github.com/ajeet-krish/piston-crankshaft-cad"><img src="assets/cad-piston-crankshaft-thumb.webp" alt="Piston-Crankshaft CAD four-piston assembly render" width="100%" /></a>

<b><a href="https://github.com/ajeet-krish/piston-crankshaft-cad">Piston-Crankshaft</a></b><br>
<code>Fusion</code> <code>ASME Y14.5</code> <code>CAD Only</code><br>
13-component inline-4 rotating assembly with constrained mates, BOM, 2D crankshaft drawings, DFM rationale, and STEP exports

</td>
</tr>
</table>

<br>

<details>
<summary><b>CFD, FEA &amp; Meshing</b> (6 projects)</summary>
<br>

<table>
<tr>
<td width="88" align="center">
<img src="assets/anvil-mesh-thumb.svg" width="80" alt="AnvilMesh tetrahedral CAD-to-mesh thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/anvil-mesh">AnvilMesh</a></b><br>
<code>Rust</code> <code>Gmsh</code> <code>OpenCASCADE</code><br>
Agent-first CAD-to-mesh CLI converting STEP, BREP, and IGES to MSH 4.1 T10 and MSH 2.2 or SU2 meshes under <code>sim-contract-v2</code>
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/ak-vortex-thumb.png" width="80" alt="AK-Vortex CFD Studies thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/AK-Vortex">AK-Vortex CFD Studies</a></b><br>
<code>VortexCFD</code> <code>Python</code> <code>React</code><br>
65 aerospace and hardware CFD case studies, CAD geometry, and interactive report website consuming <code>vortex-cfd</code>. <a href="https://ajeet-krish.github.io/AK-Vortex/">Live site</a>
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/crucible-fea-thumb.png" width="80" alt="CrucibleFEA Studies thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/FEA-studies">CrucibleFEA Studies</a></b><br>
<code>CrucibleFEA</code> <code>C++</code> <code>Python</code><br>
Aerospace, space, and robotics FEA case studies, CAD, and interactive portfolio website consuming <code>crucible-fea</code>. <a href="https://ajeet-krish.github.io/FEA-studies/">Live site</a>
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/hypersonic-body-cfd-thumb.png" width="80" alt="Hypersonic Body CFD thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/Hypersonic-Apollo-CFD">Hypersonic Body CFD</a></b><br>
<code>Python</code> <code>SU2</code> <code>Gmsh</code><br>
Apollo CM re-entry RANS analysis at Mach 5 to 15.6, validated against analytical solutions
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/rocket-nozzle-cfd-thumb.png" width="80" alt="Rocket Nozzle CFD thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/Rocket-Nozzle-CFD">Rocket Nozzle CFD</a></b><br>
<code>Python</code> <code>SU2</code> <code>Gmsh</code><br>
Compressible Euler and RANS analysis of converging-diverging nozzles with triple validation and parametric sweeps
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/soccer-cfd-thumb.png" width="80" alt="The Aerodynamics of Soccer thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/Soccer-CFD">The Aerodynamics of Soccer</a></b><br>
<code>Python</code> <code>PhiFlow</code> <code>SU2</code><br>
Magnus effect, vortex shedding, wake drafting, and tactical formation flow
</td>
</tr>
</table>

</details>

<details>
<summary><b>Aerospace &amp; Autonomy</b> (4 projects)</summary>
<br>

<table>
<tr>
<td width="88" align="center">
<img src="assets/zenith-web-thumb.png" width="80" alt="Zenith thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/zenith">Zenith</a></b><br>
<code>React</code> <code>C++</code> <code>TypeScript</code><br>
Interactive satellite mission planner and orbital mechanics educational tool
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/talon-thumb.png" width="80" alt="Talon mission planner thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/Talon">Talon</a></b><br>
<code>Rust</code> <code>React</code> <code>Python</code><br>
Browser UAV autopilot simulator with a Rust GNC core (15-state EKF, NLGL guidance, cascaded PID), 3D flight replay, telemetry, and MAVLink software-in-the-loop
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/astrosim-thumb.png" width="80" alt="AstroSim thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/AstroSim">AstroSim</a></b><br>
<code>C++</code> <code>Eigen3</code> <code>ImGui</code><br>
ADCS simulator with sensor models, EKF attitude determination, and FDIR
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/swarmgnc-thumb.png" width="80" alt="SwarmGNC thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/SwarmGNC">SwarmGNC</a></b><br>
<code>C++</code> <code>Python</code> <code>Rust</code><br>
7-drone swarm with LQR control, artificial potential fields, FDIR, and Rust GCS
</td>
</tr>
</table>

</details>

<details>
<summary><b>Competitions &amp; Software</b> (7 projects)</summary>
<br>

<table>
<tr>
<td width="88" align="center">
<img src="assets/builder-day-mural-thumb.webp" width="80" alt="Builder Day Mural Toronto graffiti wall thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/Builder-Day-Mural">Builder Day Mural</a></b><br>
<code>TypeScript</code> <code>React</code> <code>Supabase</code><br>
Supabase Builder Day 2026 live collaborative QR graffiti wall on the Toronto skyline with real-time strokes, selfies, and 18-second day replay. <a href="https://builder-day-mural.vercel.app">Live site</a>
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/gearflow-thumb.png" width="80" alt="GearFlow CFD agent thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/gearflow">GearFlow</a></b><br>
<code>React</code> <code>TypeScript</code> <code>Python</code> <code>Rust</code><br>
Meta Global AI hackathon: agentic interface where an AI sets up, runs, and explains CFD simulations from plain language. <a href="https://gearflow-five.vercel.app">Live site</a>
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/stormfund-thumb.png" width="80" alt="Storm Fund weather forecast thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/stormfund">Storm Fund</a></b><br>
<code>Python</code> <code>React</code><br>
Sheridan Datathon: visualizes a bank account as a live weather forecast with runway analysis and shock simulation. <a href="https://www.stormfund.work">Live site</a>
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/cybersend-thumb.svg" width="80" alt="CyberSend climbing logbook logo" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/cybersend">CyberSend</a></b><br>
<code>Swift</code> <code>SwiftUI</code> <code>Core ML</code><br>
Local-first iOS bouldering logbook: sessions, grades, photo tagging, on-device pose ML, zero accounts
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/halftime-thumb.webp" width="80" alt="Halftime sports prediction market cockpit thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/halftime">Halftime</a></b><br>
<code>React</code> <code>Rust</code> <code>Solana</code><br>
Read-only sports prediction market cockpit with ESPN match telemetry, integer-cent PnL engine, and Solana devnet provenance. <a href="https://halftimesports.vercel.app">Live site</a>
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/void-chaser-thumb.webp" width="80" alt="Void Chaser 3D space dash thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/void-chaser">Void Chaser</a></b><br>
<code>Next.js</code> <code>TypeScript</code> <code>Three.js</code><br>
Browser 3D endless space dash with deterministic runner, Flight Director HUD, and 6-tool MCP endpoint. <a href="https://factsheet-stimulus-parched-swear.artifacts.sant.ai">Live site</a>
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/ember-thumb.webp" width="80" alt="EMBER NASA fire-safety evidence mapper thumbnail" />
</td>
<td>
<b><a href="https://github.com/AshraySikka/NASA-Space-App">EMBER</a></b><br>
<code>TypeScript</code> <code>Python</code> <code>Three.js</code><br>
NASA Space Apps fire-safety evidence mapper with 3D flame simulator, flammability map, and citation-linked ratings. <a href="https://nasa-space-app-six.vercel.app/">Live site</a>
</td>
</tr>
</table>

</details>

<details>
<summary><b>Quantitative &amp; Financial Systems</b> (4 projects)</summary>
<br>

<table>
<tr>
<td width="88" align="center">
<img src="assets/goc-rates-thumb.svg" width="80" alt="GoC Rates Monitor thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/goc-rates-monitor">GoC Rates Monitor</a></b><br>
<code>Python</code> <code>SolidJS</code><br>
Daily Government of Canada rates desk: 2 year and 10 year yields, curve shape, funding cost, and inflation, with fail-closed verification. <a href="https://ajeet-krish.github.io/goc-rates-monitor/">Live site</a>
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/settlement-race-thumb.svg" width="80" alt="Settlement Race thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/settlement-race">Settlement Race</a></b><br>
<code>Rust</code> <code>TypeScript</code> <code>Solana</code><br>
Tokenized USD/CAD exchange on Solana devnet racing sequential pay-first settlement against atomic delivery-versus-payment from one trade ticket, with hash-chained provenance anchored on chain
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/venture-debt-thumb.svg" width="80" alt="Venture Debt Engine thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/venture-debt-engine">Venture Debt Engine</a></b><br>
<code>Python</code> <code>TypeScript</code><br>
Venture debt sizing, pricing, schedules, and covenant engine with integer cents arithmetic and an independent verify gate. <a href="https://ajeet-krish.github.io/venture-debt-engine/">Live site</a>
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/aml-sentinel-thumb.svg" width="80" alt="AML Sentinel thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/aml-sentinel">AML Sentinel</a></b><br>
<code>Python</code><br>
Rules-plus-graph AML transaction monitoring and alert triage over the PKDD'99 financial ledger, with deterministic byte-identical builds and golden fixtures
</td>
</tr>
</table>

</details>

<br>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/sec-03-telemetry-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/sec-03-telemetry-light.svg">
    <img src="assets/sec-03-telemetry-dark.svg" alt="03 Live Telemetry" width="100%" />
  </picture>
</p>

<table>
<tr>
<td width="50%" align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ajeet-krish/ajeet-krish/output/fig-01-polar-dial-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ajeet-krish/ajeet-krish/output/fig-01-polar-dial.svg">
    <img src="https://raw.githubusercontent.com/ajeet-krish/ajeet-krish/output/fig-01-polar-dial-dark.svg" alt="Polar Activity Dial, 52-week radial commit telemetry" width="100%" />
  </picture>
</td>
<td width="50%" align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ajeet-krish/ajeet-krish/output/fig-02-oscilloscope-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ajeet-krish/ajeet-krish/output/fig-02-oscilloscope.svg">
    <img src="https://raw.githubusercontent.com/ajeet-krish/ajeet-krish/output/fig-02-oscilloscope-dark.svg" alt="Wind-Tunnel Oscilloscope, weekly commit velocity waveform" width="100%" />
  </picture>
</td>
</tr>
</table>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ajeet-krish/ajeet-krish/output/fig-03-vernier-languages-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ajeet-krish/ajeet-krish/output/fig-03-vernier-languages.svg">
    <img src="https://raw.githubusercontent.com/ajeet-krish/ajeet-krish/output/fig-03-vernier-languages-dark.svg" alt="Vernier Language Scale, repository bytes of code" width="100%" />
  </picture>
</p>

<br>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/sec-04-stack-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/sec-04-stack-light.svg">
    <img src="assets/sec-04-stack-dark.svg" alt="04 Systems and Toolchain" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/tech-stack-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/tech-stack-light.svg">
    <img src="assets/tech-stack-dark.svg" alt="Systems and toolchain specification matrix" width="100%" />
  </picture>
</p>

<br>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/sec-05-connect-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/sec-05-connect-light.svg">
    <img src="assets/sec-05-connect-dark.svg" alt="05 Dispatch and Links" width="100%" />
  </picture>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/ajeetkrishnasamy">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/btn-linkedin-light.svg">
      <img src="assets/btn-linkedin-dark.svg" alt="LinkedIn" width="196" />
    </picture>
  </a>
  &nbsp;
  <a href="https://ajeetkrish.vercel.app/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/btn-portfolio-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/btn-portfolio-light.svg">
      <img src="assets/btn-portfolio-dark.svg" alt="Portfolio" width="196" />
    </picture>
  </a>
  &nbsp;
  <a href="mailto:ajeetkrish@icloud.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/btn-email-light.svg">
      <img src="assets/btn-email-dark.svg" alt="Email" width="196" />
    </picture>
  </a>
</p>

<p align="center"><sub>Open to mechanical, aerospace, simulation, and systems engineering opportunities.</sub></p>
