<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-titleblock-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/header-titleblock-light.svg">
    <img src="assets/header-titleblock-dark.svg" alt="Ajeet Krishnasamy, ASME technical drawing title block with animated NACA 2412 airfoil" width="100%" />
  </picture>
</p>

Mechanical Engineering graduate building high-performance C++ and Rust physics solvers, flight dynamics pipelines, and spacecraft GNC systems. My work spans computational fluid dynamics, finite element analysis, orbital propagation, and attitude determination and control.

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

<img src="assets/flow_viz_demo.gif" alt="AK-Vortex Flow Visualization" width="100%" />

### [AK-Vortex](https://github.com/ajeet-krish/AK-Vortex)
**C++ Lattice Boltzmann CFD Solver**

`C++` · `Python` · `Rust`

MRT collision · Smagorinsky LES · Bouzidi bounce-back · AMR

</td>
<td width="33%" align="center" valign="top">

<img src="assets/cantilever_deformed_mesh.png" alt="Crucible-FEA Deformed Mesh" width="100%" />

### [Crucible-FEA](https://github.com/ajeet-krish/Crucible-FEA)
**C++ Finite Element Structural Solver**

`C++` · `Python`

6 element types · Cholesky + CG solvers · Adaptive refinement

</td>
<td width="33%" align="center" valign="top">

<img src="assets/3d-orbit-view.gif" alt="Zenith 3D Orbit View" width="100%" />

### [Zenith](https://github.com/ajeet-krish/zenith)
**Browser-Based Satellite Mission Planner**

`React` · `C++`

SGP4 C++ engine · 3D orbit viz · Hohmann transfers · Walker constellations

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

<details>
<summary><b>Simulation &amp; Solvers: CFD, FEA &amp; CAD</b> (7 projects)</summary>
<br>

<table>
<tr>
<td width="88" align="center">
<img src="assets/ak-vortex-thumb.png" width="80" alt="AK-Vortex thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/AK-Vortex">AK-Vortex</a></b><br>
<code>C++</code> <code>Rust</code> <code>Python</code><br>
LBM CFD solver with MRT, LES, AMR, Rust desktop app, and PINN surrogate
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/crucible-fea-thumb.png" width="80" alt="Crucible-FEA thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/Crucible-FEA">Crucible-FEA</a></b><br>
<code>C++</code> <code>Python</code><br>
6-element FEA solver with nonlinear dynamics, contact, and desktop app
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
<b><a href="https://github.com/ajeet-krish/rocket-nozzle-cfd">Rocket Nozzle CFD</a></b><br>
<code>Python</code> <code>SU2</code> <code>Gmsh</code><br>
Compressible Euler and RANS analysis of converging-diverging nozzles with triple validation and parametric sweeps
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/airfoil-cfd-thumb.png" width="80" alt="Airfoil CFD Explorer thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/Airfoil_CFD">Airfoil CFD Explorer</a></b><br>
<code>Python</code> <code>SU2</code> <code>Gmsh</code><br>
Automated RANS pipeline with NACA 0012 validation and CST shape optimization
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
<tr>
<td width="88" align="center">
<img src="assets/crankshaft_rotation.gif" width="80" alt="Piston-Crankshaft CAD animation" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/piston-crankshaft-cad">Piston-Crankshaft CAD</a></b><br>
<code>Fusion 360</code> <code>FreeCAD</code> <code>GD&amp;T</code><br>
4-piston inline assembly with ASME Y14.5 tolerancing, FEA validation, and DFM analysis
</td>
</tr>
</table>

</details>

<details>
<summary><b>Aerospace &amp; Autonomy: Flight Dynamics &amp; GNC</b> (4 projects)</summary>
<br>

<table>
<tr>
<td width="88" align="center">
<img src="assets/zenith-web-thumb.png" width="80" alt="Zenith thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/zenith">Zenith</a></b><br>
<code>React</code> <code>C++</code><br>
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
<code>C++</code> <code>Python</code><br>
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

<details>
<summary><b>Competitions &amp; Independent Builds</b> (3 projects)</summary>
<br>

<table>
<tr>
<td width="88" align="center">
<img src="assets/gearflow-thumb.png" width="80" alt="GearFlow CFD agent thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/gearflow">GearFlow</a></b><br>
<code>React</code> <code>TypeScript</code> <code>Python</code> <code>Rust</code><br>
Meta Global AI hackathon: agentic interface where an AI sets up, runs, and explains CFD simulations from plain language
</td>
</tr>
<tr>
<td width="88" align="center">
<img src="assets/stormfund-thumb.png" width="80" alt="Storm Fund weather forecast thumbnail" />
</td>
<td>
<b><a href="https://github.com/ajeet-krish/stormfund">Storm Fund</a></b><br>
<code>Python</code> <code>React</code><br>
Sheridan Datathon: visualizes a bank account as a live weather forecast with runway analysis and shock simulation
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
  <a href="https://raw.githubusercontent.com/ajeet-krish/ajeet-krish/main/resume/AjeetKrishResume.pdf">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/btn-resume-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/btn-resume-light.svg">
      <img src="assets/btn-resume-dark.svg" alt="Resume PDF" width="196" />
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
