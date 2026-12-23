# Robotics and computer vision

[Motion planning](#motion-planning) · [Robot manipulation](#robot-manipulation) · [Plant detection](#plant-detection) · [Run the checks](#run-the-checks)

How much clearance does a robot keep when it follows a planned route? How close does a block land to its target? Which part of a detector matters most under uneven light? These three studies include the measurements behind the answers.

## Motion planning

**A path can pass every geometric check and still lose clearance during execution.** In Maze2D, the controller overshot a turn on seed 314. The selected plan stayed outside the wall buffer. The executed trajectory entered it for eight consecutive segments.

![Maze2D route and zoomed view of the turn where the executed trajectory crosses the clearance limit](clearance.png)

I compared a single diffusion sample with a filter that screens eight samples from the same frozen model. For each wall, the filter expands the bounding box by the particle radius (0.10) plus a margin (0.01). It checks every line segment, including boundary touches. An incursion into this conservative buffer is a clearance violation. It does not establish physical wall penetration.

| Test metric · 50 requests | Single sample | Eight samples + filter |
|---|---:|---:|
| Reached the goal at least once | 50/50 | 48/50 |
| Requests rejected | 0/50 | 2/50 |
| Plans entering the buffer | 3/50 | 0/48 |
| Executions entering the buffer | 6/50 | 2/48 |
| Median recorded time per request | 0.62 s | 5.40 s |

Two requests had no eligible candidate. Both count as failures for goal reach, and neither produced a trajectory to check. The timing compares one sampling call with the full sequential pipeline, including eight draws, checks, ranking and file writes. **The next experiment** would rank candidates by clearance during a simulated controller rollout and measure the extra latency.

<details>
<summary>Experimental protocol and data</summary>

- Environment: D4RL `maze2d-umaze-v1`, 128 planned states and a 300-step rollout. Both methods used the same controller and frozen 10,000-step EMA checkpoint.
- Reject nonfinite states or actions, endpoint errors above 1e-5 and paths touching expanded walls. Rank survivors by normalized length plus the mean squared turning angle in units of π. Break ties by candidate index.
- The table uses seeds 300–349 (`new50`). The earlier 60 diagnostic runs (`old60`) are kept separate in [planning.csv](planning.csv).
- [trace.json](trace.json) contains wall geometry, candidate 6 and the recorded rollout for seed 314. The segment check in [analyze.py](analyze.py) uses only these coordinates.

</details>

This AI-assisted reproduction builds on [Diffuser](https://github.com/jannerm/diffuser) and [D4RL](https://github.com/Farama-Foundation/D4RL). The eight-candidate filter is an experimental extension.

## Robot manipulation

**Can the gripper lift and release both blocks using simulated contact alone?** In this ROS 2 and Gazebo run, a UR5 followed fixed waypoints. Once contact stabilized, the controller canceled the closing command and held the measured gripper position. The simulation used no scripted attachment or teleportation.

![Recorded Gazebo sequence with the UR5 placing blue and red blocks](pick-place.gif)

*Accelerated replay of one run. The timestamp shows simulation time. The camera recorded the motion and provided no control feedback.*

| Block | Peak lift above start | Final XY error from target center |
|---|---:|---:|
| Blue | 19.59 mm | 0.152 mm |
| Red | 20.82 mm | 3.370 mm |

Both centers finished inside their target regions and stayed stationary for the final two seconds. The [offline pose check](placement.json) uses simulator ground truth after the run. One fixed scene cannot establish repeatability, vision-guided sorting or hardware accuracy.

AI-assisted simulation study based on [UR5 Pick and Place ROS 2](https://github.com/Jpst01/ur5-pick-and-place-ros2).

## Plant detection

**Which component mattered most for detecting maize tassels and rice panicles?** My undergraduate project combined multi-scale Retinex with color restoration (MSRCR), fast spatial pyramid pooling (SPPF) and multi-scale channel attention (ECA). I compared the full detector with versions that omit one component at a time.

| Dataset | YOLOv7-tiny mAP50 | Full mAP50 | Without MSRCR | Without SPPF | Without ECA |
|---|---:|---:|---:|---:|---:|
| MTDC · maize | 0.839 | **0.866** | 0.830 | 0.847 | 0.853 |
| DRPD · rice | 0.835 | **0.866** | 0.831 | 0.842 | 0.850 |

Removing MSRCR produced the largest drop on both datasets, **3.6 and 3.5 mAP50 points**. The full detector also used more compute than YOLOv7-tiny. On MTDC the reported cost rose from 13.2 to 14.5 GFLOPs. A deployment decision would also need end-to-end latency including preprocessing.

[Reported metrics](detection.csv) are transcribed from thesis tables 4-2 through 4-5. Blank cells indicate unreported values. These are historical results without a new training run or repeated-seed uncertainty estimates. Related implementation: [TasselELANet](https://github.com/Ye-Sk/TasselELANet).

## Run the checks

With Python 3.9+ installed, run from the repository root. No GPU, ROS installation or third-party packages are required.

```bash
python analyze.py
python -m unittest -v
```

The [analysis](analyze.py) and [tests](test_analysis.py) recompute summaries, check segment intersections for the example trajectory, calculate placement errors and compare ablations. To reproduce the underlying experiments from scratch you would also need the original training and simulation environments.
