# Blender motion production reference

## Preproduction — the final shot determines the visual route
Define a clear, original outcome. Build the finished scene first, check the silhouette and material look, then plan how to expose its layers. For an architecture video, use a consistent conceptual lot and plausible walls, rooms and circulation; do not present it as construction documentation, code compliance or structural validation.

### Example silent 90-second architecture brief
Example conceptual house in L on a 10 × 20 m plot: three bedrooms including one suite, integrated living/kitchen, two parking spaces, courtyard, pool. No copy of a reference house.

| Time | Action | Camera |
|---|---|---|
| 0–7 | Outline empty lot, dimensions on ground plane | Aerial oblique → close overhead |
| 7–16 | Color zones for living, sleeping, parking, garden | Slow orbit, intelligible labels |
| 16–25 | Floor and foundation illustration assemble | Lower oblique, follows L-shaped slab |
| 25–39 | Walls grow sequentially; openings and rooms revealed | Alternate overhead and closer details |
| 39–50 | Glass, wood, furnishings, planting and pool appear | Tracking along assembly |
| 50–62 | Roof and facade completed | Wide orbit → eye height |
| 62–82 | Interior walkthrough, patio and pool | Eye-height dolly, real doorway transitions |
| 82–90 | Day-to-night, lights come on, complete house revealed | Smooth aerial pullback |

This storyline is one example, not a mandatory design. Adapt architecture or explanation to the specific request.

## Geometry, materials and animation
- Work in meters if the subject has real-world size. Build complete, distinct meshes for each relevant component, including openings and interior. Parent grouped objects to empties so they move coherently.
- Assets: use authored or appropriately licensed textures and models; keep attribution. Use UV or procedurally generated material variation rather than uniformly colored cubes when realism is requested.
- Place the pivot at the intended physical hinge or bottom edge. For walls that rise, scale from the bottom or animate reveal geometry; for panels that slide, use a consistent travel axis. Prefer staged transforms, e.g. floor first, walls next, windows after them.
- In Blender use loc/rot/scale keyframes and Bézier interpolation; visibility keys or geometry nodes can guide an assembly when appropriate. Avoid opacity tricks that conceal unfinished geometry. In explanatory views, explode parts along natural axes, show their relation, then reassemble.
- Attach labels to world-space planes or appropriate objects. Use readable, limited text with color coding; make them appear when the visual explanation needs them.

## Camera
Plan multiple shots rather than demanding one artificial continuous flight. Use a camera rig with target empty or a curve, keyframe positioning/rotation or path progress, and set smooth acceleration. Establish spatial relationships with an aerial wide shot; then show a meaningful detail, close-up, cutaway or walkthrough. Eye-level camera around 1.5–1.7 m is a design starting point for adult perspective, not a rigid requirement. Avoid huge focal lengths inside tight rooms or wide distortions without reason. Check camera clearance using test frames and the actual trajectory. No camera clipping through solid geometry. Match cuts through what is in view; preserve continuity.

## Render quality
For photorealistic architectural renders, follow the mandatory [ArchViz standard](archviz.md) for detailed furniture, PBR materials, reflections, lighting, preview and quality gate.
Use realistic roughness, metalness, normals and texture scale. Natural light with directional sun and environment illumination; ambient/contact shadows; avoid flat gray shading. For pool use water geometry with a restrained material and physically plausible reflections/transmission. Set color management appropriate to renderer. Choose Eevee for a faster preview or Cycles where available and quality merits time; do not promise a render engine until observed. Render the intended length as actual 30 FPS native frames. Save each frame as PNG or image sequence for resumability. Encode via FFmpeg; for silent video:
```bash
ffmpeg -framerate 30 -i frames/frame_%04d.png -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -an -movflags +faststart final.mp4
```
Adjust filename pattern to actual exported frames, include `-start_number` if needed, and ensure render settings match 1080×1920. Do not mistake an export's FPS metadata for animation quality.

## QA and failsafe
Compare frames against intended states: empty → built → final, or component isolated → in action → resolved. View the actual video; monitor label margins, cuts, model continuity, camera jerk, textures, flicker, motion and all visible artifacts. If preview fails, fix geometry/movement before long render. If render partially fails, resume missing frames and don't silently substitute stills. If visual style is still poor, withhold publication and show clearly labeled preview or describe blocker. User asked for creation, not unsolicited posting.
