# ARLOT: Adversarial Resilient Least-Squares Object Tracking

ARLOT is an inference-time defence mechanism for resilient multi-agent 3D object detection and tracking in Connected Autonomous Vehicles (CAVs).

In collaborative perception, multiple connected vehicles or roadside agents exchange local 3D object detections to improve situational awareness. However, during deployment, one or more agents may be affected by inference-time adversarial attacks that corrupt their local point clouds and consequently degrade the predicted 3D bounding boxes. These corrupted detections can propagate through the cooperative perception pipeline, leading to incorrect object localization, missed detections, false positives, and unstable tracking.

ARLOT addresses this problem by operating after the local perception models. Instead of modifying raw sensor data or retraining the object detector, ARLOT refines and fuses the object-level outputs produced by multiple agents. It exploits geometric consistency, spatial redundancy, and overlapping observations across agents to recover more reliable object estimates and maintain robust object tracks under adversarial conditions.

## Key Idea

ARLOT is designed as a plug-and-play post-processing layer for collaborative 3D perception pipelines.

The method receives local 3D bounding box detections from multiple connected agents, some of which may be corrupted by adversarial perturbations. It then performs resilient multi-agent detection refinement, robust association, and tracking to produce stable object trajectories.

The core pipeline consists of:

1. **Multi-agent detection collection**  
   Local object detectors produce 3D bounding boxes from each connected agent.

2. **Adversarially corrupted detection handling**  
   Some agents may provide degraded detections due to inference-time attacks on their point clouds.

3. **Graph-based detection refinement**  
   ARLOT models inter-agent detection consistency using graph-based relationships between overlapping observations.

4. **Robust least-squares fusion**  
   Corrupted and clean detections are refined into more reliable object estimates through robust geometric fusion.

5. **Track association and Kalman filtering**  
   Refined detections are associated with existing tracks and updated using Kalman filtering.

6. **Second-stage association and recovery**  
   A second matching stage improves the recovery of unmatched objects and reduces missed detections.

7. **Trajectory initialization and update**  
   New tracks are initialized when reliable unmatched detections are found, while existing tracks are continuously updated.

## Why ARLOT?

Most adversarial defence methods focus on protecting individual perception models or purifying raw sensor data. ARLOT follows a different strategy.

It operates at the **collaborative perception output level**, after local object detection has already been performed. This makes it suitable for deployment scenarios where the perception models are fixed, heterogeneous, or distributed across multiple vehicles.

ARLOT is particularly useful when:

- local perception outputs from one or more agents are unreliable;
- adversarial attacks affect selected connected vehicles;
- raw sensor data cannot be shared due to bandwidth, privacy, or system constraints;
- multi-agent redundancy is available;
- robust object tracking is required in real time.

## Main Features

- Inference-time defence mechanism
- No retraining of the object detector required
- Operates on 3D bounding boxes, not raw point clouds
- Supports collaborative multi-agent perception
- Refines corrupted detections using geometric consistency
- Combines graph-based fusion with robust least-squares estimation
- Includes Kalman-filter-based object tracking
- Uses two-stage association for improved recovery of unmatched objects
- Suitable for deployment-oriented CAV perception pipelines

## System Inputs

ARLOT expects object-level perception outputs from multiple agents.

Typical inputs include:

- agent ID;
- timestamp;
- ego pose or agent pose;
- detected 3D bounding boxes;
- object class labels;
- confidence scores;
- bounding box position, size, and orientation;
- optional velocity estimates.

Example detection format:

```python
{
    "agent_id": "vehicle_01",
    "timestamp": 123456.78,
    "detections": [
        {
            "class": "car",
            "score": 0.91,
            "bbox": {
                "x": 12.4,
                "y": -3.1,
                "z": 0.8,
                "length": 4.2,
                "width": 1.8,
                "height": 1.6,
                "yaw": 1.57
            }
        }
    ]
}
