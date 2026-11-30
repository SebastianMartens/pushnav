# IDS camera mount (fork)

A 3D-printed mount that holds an **IDS uEye USB 3 CP** camera (for example the UI-306xCP-M) on the
telescope's **Synta / Orion finder shoe**, next to the existing finder. It has two parts:

- **Camera plate** (`kameraplatte`): 5 mm thick. It is screwed to the four M3 threads in the camera's
  underside with M3 × 6 button-head screws (ISO 7380), whose heads sit in counterbores.
- **Dovetail rail** (`prismenschiene`): 31 mm wide at the bottom, 10 mm high, 60° flanks. It slides into
  the finder shoe and is screwed to the plate with two M3 × 10 countersunk screws (ISO 10642). The plate has
  2.5 mm pilot holes: let the screws cut their own thread in PLA / PETG, or tap them M3.
  `prismenschiene tall` is a taller version of the rail.

Measure your own finder shoe before printing. The rail width and flank angle are the values to check.

![Mount with the camera, CAD preview](vorschau_baugruppe.png)

| File | What it is |
|---|---|
| `kameraplatte.stl` / `.step` | Camera plate |
| `prismenschiene.stl` / `.step` | Dovetail rail |
| `prismenschiene tall.stl` / `.step` | Dovetail rail, tall version |
| `IDS cam mount all parts.3mf` | All parts in one print project |
| `adapter.py` | [CadQuery](https://cadquery.readthedocs.io/) source of the plate and the rail (comments in German). Change the parameters at the top and run `python adapter.py <out dir>` to export new STEP / STL files |
| `baugruppe_mit_kamera.step` | The whole assembly: camera, plate and rail |
| `volume-usb3-ueye-cp-housed-version-v20.STEP` | IDS's CAD model of the uEye USB 3 CP housing, from the IDS website. It is IDS's file, not covered by PushNav's licence. The plate was measured from it |
| `IMG_*.jpg` | Photos of the printed mount on the telescope |

## Photos

<img width="400" alt="Mount on the telescope" src="IMG_20261117_214707242%20(Klein).jpg" />
<img width="400" alt="Mount on the telescope" src="IMG_20261117_214739950%20(Klein).jpg" />
<img width="400" alt="Camera on the mount" src="IMG_20261117_214754674%20(Klein).jpg" />
<img width="400" alt="Mount detail" src="IMG_20261117_214942247%20(Klein).jpg" />
<img width="400" alt="Mount detail" src="IMG_20261117_215018756%20(Klein).jpg" />
