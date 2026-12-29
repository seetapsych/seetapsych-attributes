# -*- coding: utf-8 -*-

from pydantic import BaseModel, ConfigDict, Field

__all__ = [
    "Report",
]


class Pose(BaseModel):
    pitch: float = Field(
        ...,
        description=("Head pitch in degrees; positive tilts the head back to look up. Range about (-90, 90)."),
    )
    yaw: float = Field(
        ...,
        description=("Head yaw in degrees; positive turns the face toward the image left. Range about (-90, 90)."),
    )
    roll: float = Field(
        ...,
        description=(
            "Head roll in degrees; positive tilts the head clockwise as seen in the image. Range (-180, 180]."
        ),
    )


class Report(BaseModel):
    face_pose: list[Pose]

    model_config = ConfigDict(
        title="face/pose",
        json_schema_extra={
            "description": (
                "Per-face head pose as Euler angles (pitch, yaw, roll) in degrees, aligned by "
                "index with face/detection. The angles decompose the 3x3 rotation matrix R "
                "regressed by a 6DRepNet head-pose model: "
                "pitch = atan2(R[2,1], R[2,2]), "
                "yaw = atan2(-R[2,0], sqrt(R[0,0]^2 + R[1,0]^2)), "
                "roll = atan2(R[1,0], R[0,0]), which is equivalent to "
                "R = Rz(roll) @ Ry(yaw) @ Rx(pitch) using the standard right-handed elementary "
                "rotations. R is not returned; rebuild it from the three angles with that formula. "
                "Orientation semantics verified on real face crops: pitch > 0 tilts the head back "
                "to look up, yaw > 0 turns the face toward the image left, and roll > 0 tilts the "
                "head clockwise in the image."
            ),
            "examples": [{"face_pose": [{"pitch": 5.0, "yaw": -12.0, "roll": 3.0}]}],
        },
    )
