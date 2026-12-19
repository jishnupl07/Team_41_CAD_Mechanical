# NutPack — CAD & Mechanical Design Repository

**Team Novus · Team 41 · Hardware Hackathon 4.0 · PS09**  
Camera-guided nut sorting and counted kit packing. This repository contains the Trial 4.1_B fabrication package: laser-cut acrylic DXFs, 3D-printed parts, STEP assemblies, assembly guide, placement/map drawings and optional parametric helper scripts.

## Design overview
The machine is designed to present one nut at a time to a fixed camera, then route the inspected part through a motorised feeder, shutter and rotating chute into five removable destination boxes. The report's mechanical scope is M4, M5 and M6 hex nuts. A visual classification does not establish thread pitch, material, grade, mass or internal thread condition.

![CAD overview from project report](docs/images/project-report-page-01.png)
*Figure: Report's Trial 4.1 CAD overview. The optional camera riser is omitted from this view; build notes specify the revised tabbed frame.*

## Folder map
```
design_files/
  00_START_HERE.txt                 quick fabrication instructions
  01_LASER/Trial41_1_of_3_3mm.dxf   sheet 1, 1:1 layout
  01_LASER/Trial41_2_of_3_3mm.dxf   sheet 2, 1:1 layout
  01_LASER/Trial41_3_of_3_3mm.dxf   sheet 3, 1:1 layout
  02_PRINT/T41_Feed_2mm.stl         feeder printed component
  02_PRINT/T41_Chute_2mm.stl        chute printed component
  03_GUIDES/ASSEMBLY.txt            detailed assembly steps
  03_GUIDES/Trial41_Guide.pdf       illustrated build guide
  03_GUIDES/Trial41_Map.pdf         part number/map reference
  03_GUIDES/Trial41_Placement.pdf   optional alignment aid
  04_FUSION/Trial41.step            full assembly STEP
  04_FUSION/Trial41_Flat.stp        alternate flat STEP
  05_OPTIONAL/                       source scripts and CSV tables
docs/images/                          report-page illustrations
docs/NutPack_Project_Report.pdf       complete project report
```

## Fabrication instructions (from `00_START_HERE.txt`)
### Laser cutting
- Submit the three DXF layouts once each.
- Material: clear acrylic, **3 mm**, nominal sheets **400 × 300 mm**.
- Preserve 1:1 scale; confirm units and dimensions with the laser operator before cutting.
- Cut internal paths before external contours.
- Retain all 45 numbered pieces and keep their masking film/labels for identification.

### 3D printing
- Submit the two STLs once each: `T41_Feed_2mm.stl` and `T41_Chute_2mm.stl`.
- Supplied build note specifies black PLA, 100% infill, flat as supplied, no supports; parts are described as 2 mm thick.
- Confirm slicer orientation, dimensions, material, print time and machine limits before starting.

### Assembly and alignment
1. Read `03_GUIDES/Trial41_Guide.pdf` and `03_GUIDES/ASSEMBLY.txt` before assembly.
2. Use `Trial41_Map.pdf` to identify numbered laser-cut pieces.
3. Mark masking film and retain window pieces during cutting/assembly.
4. Use `Trial41_Placement.pdf` as an optional paper alignment aid.
5. Fit printed feeder/chute components and choose the hub option described in the project BOM.
6. Verify shaft alignment, free rotation, shutter travel, chute clearance and bin positioning by hand before powering actuators.
7. Aim and calibrate the camera only after the feed path and inspection surface are stable.

![Assembly and part map report illustration](docs/images/project-report-page-11.png)
*Reference: report assembly page. The detailed part numbering and fit sequence are in the included guide/map; consult those source drawings during construction.*

## Updating from Trial 4
The supplied start file states: reuse both printed parts, the first two sheets and all five boxes. If sheet 3 has already been cut, cut only the right-hand group 37–45 from the revised sheet 3 DXF; preserve the rectangular opening in part 41. If sheet 3 has not been cut, use the complete revised sheet 3. Check the actual build against this instruction before mixing revisions.

## STEP model use
Open `Trial41.step` in Fusion 360 or a compatible CAD tool. If import fails, use `Trial41_Flat.stp`. The supplied notes state both represent the same **89 solids in millimetres**. Confirm units, orientation and assembly geometry after import; STEP is a neutral geometry exchange file and may not retain original parametric feature history.

## Optional design sources
`05_OPTIONAL/` contains Python scripts and CSV tables for positions, cut/print keys and layout/render/nesting helpers. The start file says this folder can be skipped for the physical build. Treat generated layouts as editable design support; re-check all dimensions and cut paths before fabrication.

## Mechanical validation checklist
- [ ] Check all laser-cut pieces against map and retain part IDs.
- [ ] Verify acrylic thickness and actual kerf/tolerance with shop.
- [ ] Confirm frame squareness and camera-to-inspection surface alignment.
- [ ] Check feeder pocket accommodates target nut geometry without wedging.
- [ ] Test shutter and chute clearances over full servo travel.
- [ ] Confirm chute aligns with all five bin openings and removable boxes.
- [ ] Run manual feed/drop trials with power disconnected; then controlled actuator trials.
- [ ] Check jams, double-feeds, rebound, nut orientation and operator access.
- [ ] Recalibrate camera for any new nut geometry or lighting/surface change.

## Scope and limitations
- Design is for separated, flat hex nuts resembling the calibration samples.
- Geometry/fit does not itself prove successful classification or accurate counting.
- The project report says integrated end-to-end physical accuracy and throughput remain unmeasured.
- Electronics/firmware are not included as CAD design content; see the separate software/PCB repositories.

## Evidence and drawings
- [Full project report](docs/NutPack_Project_Report.pdf)
- [Illustrated assembly page](docs/images/project-report-page-11.png)
- [CAD overview image](docs/images/project-report-page-01.png)
- Open the original guide, map and placement PDFs in `design_files/03_GUIDES/`.

## Submission photos/video still required
The report renders included here are design/documentation illustrations, not actual prototype photography. Add 4–6 real hardware/progress photos, including a team group photo, and a 1–2 minute demo video link to satisfy the submission checklist.
