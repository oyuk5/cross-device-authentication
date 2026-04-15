import math
from typing import List
from app.schemas.mouse_movement import MousePoint


class FeatureService:
    @staticmethod
    #Calculates the velocity and acceleration of the mouse movement
    def _calculate_motion(points: List[MousePoint]):
        velocities = []
        accelerations = []
        #Calculate Euclidean distance between two points (x, y).distance = sqrt((x2 - x1)^2 + (y2 - y1)^2)
        for i in range(1, len(points)):
            p1, p2 = points[i - 1], points[i]
            dist = math.sqrt((p2.x - p1.x) ** 2 + (p2.y - p1.y) ** 2)
            dt = (p2.t - p1.t).total_seconds()

            if dt > 0:
                #rate of change of position
                v = dist / dt
                velocities.append(v)

                if len(velocities) > 1:
                    #rate of change of velocity
                    dv = velocities[-1] - velocities[-2]
                    accelerations.append(dv / dt)

        return velocities, accelerations
    @staticmethod
    def _calculate_curvature(points: List[MousePoint]):
        #Calculates the trajectory curvature using the angle between movement vectors
        angles = []

        for i in range(1, len(points) - 1):
            p1, p2, p3 = points[i - 1], points[i], points[i + 1]
            # movement from p1 to p2 is (v1) and p2 to p3 is (v2)
            v1 = (p2.x - p1.x, p2.y - p1.y)
            v2 = (p3.x - p2.x, p3.y - p2.y)
            #calulate dot product
            dot = v1[0] * v2[0] + v1[1] * v2[1]
            # length of each vector
            mag1 = math.sqrt(v1[0] ** 2 + v1[1] ** 2)
            mag2 = math.sqrt(v2[0] ** 2 + v2[1] ** 2)

            if mag1 > 0 and mag2 > 0:
                #calculate the cosine of the angle between vectors
                cos_theta = max(-1.0, min(1.0, dot / (mag1 * mag2)))
                #convert the cosine value back into an angle in radians
                angle = math.acos(cos_theta)
                angles.append(angle)

        return angles
    @staticmethod
    def get_feature_vector(points: List[MousePoint]):
        if len(points) < 3:
            return None

        vels, accs = FeatureService._calculate_motion(points)
        curvatures = FeatureService._calculate_curvature(points)
        return {
            "velocities": vels,
            "accelerations": accs,
            "curvatures": curvatures
        }