# Red-circle detector: evaluation (mAP, IoU)

Single class `red_circle`, COCO-style metrics, computed by `bonq_vision/evaluate.py` in the
bonq-vision repo (run commands from the repo root, `C:/BONQ/bonq-vision`). Detector version: commit `79e7cba`; re-run unchanged on `8acf4e0` (2026-11-07), same numbers.

```
bonq-vision eval -m red --data data/real_lid_test --plots ../docs/vision/eval_real --json ../docs/vision/eval_real/results.json        # session 1 held-out
bonq-vision eval -m red --data data/real_s2 --plots ../docs/vision/eval_real_s2 --json ../docs/vision/eval_real_s2/results.json        # session 2
bonq-vision eval -m red --hfov 102 --data data/synth_eval --plots ../docs/vision/eval --json ../docs/vision/eval/synth_eval_results.json  # synthetic
```

## Headline (confirmed detections, clean views of the target)

| test set | images | targets | Precision | Recall | mAP50 | mAP50-95 | mean IoU | false alarms / empty image |
|---|---|---|---|---|---|---|---|---|
| **Real, session 1** (held-out half) | 182 | 152 | **99.2%** | **80.9%** | **0.802** | 0.466 | 0.820 | 0.000 |
| **Real, session 2** (independent) | 109 | 65 | **96.4%** | **81.5%** | **0.811** | 0.629 | 0.872 | 0.023 |
| Synthetic (upper bound) | 600 | 511 | 98.5% | 87.3% | 0.865 | 0.816 | 0.958 | 0.022 |

## Metrics

| metric | meaning |
|---|---|
| IoU | overlap of predicted and true box: area(intersection) / area(union) |
| Precision (P) | fraction of detections that are the real target (IoU >= 0.5) |
| Recall (R) | fraction of real targets that were detected (IoU >= 0.5) |
| mAP50 | area under the precision-recall curve at IoU 0.5 (101-point, COCO). One class, so mAP = AP |
| mAP50-95 | mean AP over IoU thresholds 0.50, 0.55 ... 0.95 - rewards tight boxes |
| mean IoU | average IoU of the true positives |
| FP/neg | false detections per image that contains no target |

Two tiers exist: **confirmed** (`red_circle`, what the aircraft acts on - all tables here) and
**candidates** (`red_candidate`, small red blobs too far away to judge shape). Candidates are
"go look closer" cues, so they are not counted as detections in the headline numbers.

## Real test data

Both sessions: the Pi's USB webcam (AUKEY PC-W3), 1280x720, a red peanut-butter lid (~7 cm,
glossy, ~2 cm thick) held by hand indoors. Labelled in YOLO format, every frame checked by eye.

| | session 1 | session 2 |
|---|---|---|
| setting | couch, bright window behind | across the room, camera on the floor, warmer light, cluttered shelf + TV |
| frames | 475 (414 lid, 61 none) | 117 (73 lid, 44 none) |
| lid size (box's longer side) | 49-204 px (median 104) | 26-122 px (median 46) |
| tags | backlit 22, edge_on 39, underside 2 | edge_on 4, truncated 3, overexposed 1 |
| used for tuning? | first half yes, **second half held out** | **no** (only its failures were inspected) |

Labels: drafted with a colour rule independent of the detector, then reviewed; 24 + 11 hard
frames (motion blur, backlight, edge-on, partly out of frame) boxed by hand from zoomed grids.
Session 2's drafts first swallowed the hand/face (median 1.6x too big) - they were redrawn on the
strongly red core (a* >= 170) and re-checked before scoring.

### Session 1, held-out half - all frames

| subset | P | R | mAP50 | mAP50-95 | mIoU |
|---|---|---|---|---|---|
| clean views (152) | 99.2% | 80.9% | 0.802 | 0.466 | 0.820 |
| all 208 lids | 99.3% | 66.3% | 0.663 | 0.391 | 0.822 |
| backlit (18) | 100% | 83.3% | 0.832 | 0.594 | 0.840 |
| edge-on (37) | - | 0% | 0 | 0 | - |

### Session 2 - all frames

| subset | P | R | mAP50 | mAP50-95 | mIoU |
|---|---|---|---|---|---|
| clean views (65) | 96.4% | 81.5% | 0.811 | 0.629 | 0.872 |
| all 73 lids | 96.4% | 74.0% | 0.732 | 0.564 | 0.870 |
| lid 25-50 px (48) | 97.3% | 75.0% | 0.751 | 0.581 | 0.873 |
| edge-on (4) / cut off at frame edge (3) | - | 0% | 0 | 0 | - |

### Reading it

- **Clutter is almost never confirmed.** 3 confirmed false alarms in 355 real test frames, all
  tiny: a fingernail and lips (both 14 px, right at the confirm size) and a pink patch on the TV
  (21 px). In flight bonq-autonomy's size check removes these: each sighting's apparent size must
  match a 1 m circle at its computed range (`target.size_tolerance`), and a 1 m target is never
  14-21 px when the camera is a few metres away. (The detector's own altitude gate,
  `RedCircleDetector(altitude_m=...)`, is not switched on in `run` - nothing feeds it an altitude.) (Two more "false alarms" in session 1 turned out to be label
  errors - the draft box covered only part of a washed-out lid; both labels were corrected after
  checking by eye.)
- **Candidates are noisy indoors** (~4.7 per empty frame in session 2, from the colourful shelf).
  Expected: candidates are any small red blob. Flight logic should require a candidate to persist
  and grow as the aircraft approaches before acting on it.
- **Remaining misses** (~20% of clean views): fingers wrapped round the rim, the lid's side wall
  at an angle, motion blur. A flat 1 m target seen from above has no side wall and no fingers.
- **Edge-on / cut-off = 0% by design**: no circle is visible. A down-looking camera won't see the
  target edge-on.
- **mean IoU 0.82-0.87** vs 0.96 synthetic: real labels include blur and the lid's side wall;
  the detector boxes the circular face.

## Synthetic data (upper bound)

600 top-down 1280x720 images from `bonq_vision.synth.make_dataset` (seed 1): grass/dirt, 6 black
decoys + red square, red ring and red bar per image (must be rejected); altitude 8-90 m (uniform
target size, Camera Module 3 Wide 102 deg); oblique view 0.6-1.0; 20% partly covered; 15% no
target; brightness 0.6-1.3x, saturation 0.75-1.1x, noise.

| | P | R | mAP50 | mAP50-95 | mIoU | FP/neg |
|---|---|---|---|---|---|---|
| confirmed only | 98.5% | 87.3% | 0.865 | 0.816 | 0.958 | 0.022 |
| confirmed + candidates | 78.8% | 99.0% | 0.969 | 0.888 | 0.943 | 0.236 |

Confirmed recall is capped by design: targets under 14 px (beyond ~37 m) become candidates.

## What each round of data changed

| change | found by | effect (clean real views, confirmed) |
|---|---|---|
| hue window +/-10 -> -10..+5 | synthetic: brown dirt merged into the target | synth mAP50 0.744 -> 0.800 |
| colour: HSV S>=140 -> Lab a*>=155 | session 1: S>=140 kept only 50% of lid pixels | recall 32% -> 40% |
| robust ellipse refit (drop worst 30% of rim, refit x2) | session 1: finger bumps, side wall | tuning half 45% -> 77% |
| per-blob redness split (Otsu on a*, keep redder group + 2 px) | session 2: in warm light skin passed a*>=155 and merged with the lid | S1 held-out 61% -> 81%; S2 42% -> 82%; synthetic unchanged |
| loosening shape limits (tested, **not** adopted) | - | +10-15 pts real recall but let synthetic red squares through |

## Plots

`eval_real/` = session 1 held-out, `eval_real_s2/` = session 2, `eval/` = synthetic.

| | |
|---|---|
| ![PR](eval_real_s2/pr_curve.png) | ![F1](eval_real_s2/f1_confidence.png) |
| ![AP vs IoU](eval_real_s2/ap_vs_iou.png) | ![IoU](eval_real_s2/iou_hist.png) |
| ![confusion](eval_real_s2/confusion.png) | ![size](eval/recall_by_size.png) |

- **pr_curve** - precision vs recall at IoU 0.5; area under it = AP50.
- **f1_confidence** - F1 for each score cut-off; the dot is the best threshold.
- **ap_vs_iou** - AP at each IoU threshold; their mean is mAP50-95.
- **iou_hist** - IoU of every true positive.
- **confusion** - target vs background at IoU 0.5 (background/background is undefined for detection).
- **recall_by_size** - recall per target-size bin.

## Caveats

- Two indoor sessions, one webcam, one small glossy object - not the 1 m matte target outdoors
  from the Camera Module 3. That is the next test, labelled the same way.
- Tuning used session 1's first half; session 2's failure analysis motivated the redness split
  (its threshold was set from first principles and checked on session 1, not tuned on session 2).
- Labels were colour-drafted and checked by eye, not drawn fully by hand; 35 hard frames were.
