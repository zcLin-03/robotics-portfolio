# Robotics and mechanical design portfolio

Six engineering projects covering robot perception, motion control and mechanical design. Each project has its own repository with a focused example, recorded results or design files.

| Project | Engineering work | Evidence |
| --- | --- | --- |
| [Tobacco harvesting robot](https://github.com/2339608419/tobacco-harvesting-vision) | Converted YOLO stem detections and RGB-D depth into camera coordinates and alignment signals. | [Offline ROS logic](https://github.com/2339608419/tobacco-harvesting-vision/blob/main/localize.py) |
| [Solar car](https://github.com/2339608419/solar-car-cam-steering) | Designed cam steering with a 40:1 reduction. Our team measured 3.89 J/m and won the Beijing Special Prize. | [Cam and drivetrain](https://github.com/2339608419/solar-car-cam-steering#how-the-steering-works) |
| [Plant detection](https://github.com/2339608419/plant-object-detection) | Compared preprocessing and attention modules for maize and rice. The full detector reached 86.6% mAP50 on both datasets. | [Ablation data](https://github.com/2339608419/plant-object-detection/blob/main/detection.csv) |
| [Diffusion path planning](https://github.com/2339608419/maze2d-diffusion-planning) | Tested 50 Maze2D requests. Two of 48 accepted plans lost clearance in execution, and two requests were rejected. | [Trajectory analysis](https://github.com/2339608419/maze2d-diffusion-planning/blob/main/analyze.py) |
| [UR5 pick and place](https://github.com/2339608419/ur5-gazebo-pick-place) | Evaluated gripper contact and release in Gazebo. Both blocks landed within 3.4 mm of their targets in one run. | [Simulation replay](https://github.com/2339608419/ur5-gazebo-pick-place/blob/main/pick-place.gif) |
| [Dolphin arm](https://github.com/2339608419/dolphin-arm-belt-fixture) | Extended a tutorial build with an adjustable timing belt fixture. Checked the 51–56 mm travel against the belt geometry. | [3D fixture](https://github.com/2339608419/dolphin-arm-belt-fixture/blob/main/fixture.stl) |

## Motion planning

[Compare the baseline and screened planner](https://github.com/2339608419/maze2d-diffusion-planning) · [Recorded trajectories](trace.json)

[![Maze2D controller overshoot compared with the planned trajectory](https://raw.githubusercontent.com/2339608419/maze2d-diffusion-planning/main/clearance.png)](https://github.com/2339608419/maze2d-diffusion-planning)

## Robot manipulation

[Watch the UR5 simulation](https://github.com/2339608419/ur5-gazebo-pick-place) · [Inspect the measured block poses](placement.json) · [Explore the Dolphin arm fixture](https://github.com/2339608419/dolphin-arm-belt-fixture)

## Plant detection

[Compare detector ablations](https://github.com/2339608419/plant-object-detection) · [Explore RGB-D localization for harvesting](https://github.com/2339608419/tobacco-harvesting-vision)

## Run the checks

The original combined [analysis script](analyze.py), [tests](test_analysis.py) and data remain available here for existing links. Run these commands from this repository with Python 3.9 or later.

```bash
python analyze.py
python -m unittest -v
```

The individual repositories above contain project-specific instructions. [Back to my GitHub profile](https://github.com/2339608419)
