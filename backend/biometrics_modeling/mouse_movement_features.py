import pandas as pd
import numpy as np


class MouseFeatureExtractor:
    idle_threshold = 1e-3
    
    def __init__(self, mouse_movements: list):
        self.df = pd.DataFrame([m.__dict__ for m in mouse_movements])

    def extract(self) -> pd.DataFrame:
        if self.df.empty:
            return pd.DataFrame(columns=["session_id"])
        
        self.preprocess()
        
        features = self.df.groupby("session_id").apply(self.session_averages).reset_index()
        return features.fillna(0)

    def preprocess(self):
        self.df["timestamp"] = pd.to_datetime(self.df["timestamp"], errors="coerce")
        self.df = self.df.dropna(subset=["timestamp", "x", "y", "session_id"])
        self.df = self.df.sort_values(["session_id", "timestamp"])
    
    def differences(self):
        self.df["delta_time"] = self.df.groupby("session_id")["timestamp"].diff().dt.total_seconds()
        self.df["delta_x"] = self.df.groupby("session_id")["x"].diff()
        self.df["delta_y"] = self.df.groupby("session_id")["y"].diff()
        self.df["distance"] = np.sqrt(self.df["delta_x"]**2 + self.df["delta_y"]**2)

    def speed(self):
        self.df["speed"] = self.df["distance"] / self.df["delta_t"]
        self.df["speed"] = self.df["speed"].replace([np.inf, -np.inf], np.nan)
        
        self.df["acceleration"] = self.df.groupby("session_id")["speed"].diff() / self.df["delta_t"]
        self.df["acceleration"] = self.df["acceleration"].replace([np.inf, -np.inf], np.nan)
        
    def angle(self):
        self.df["angle"] = np.arctan2(self.df["delta_y"], self.df["delta_x"])
        self.df["angle_difference"] = self.df["angle"].diff().abs()
        self.df["angle_difference"] = np.minimum(self.df["angle_difference"], 2 * np.pi - self.df["angle_difference"])

    def session_averages(self, group):                
        duration = (group["timestamp"].iloc[-1] - group["timestamp"].iloc[0]).total_seconds()
        idle_ratio = (group["speed"] < self.idle_threshold).mean()
        
        group_result = pd.Series({
            "speed_mean": group["speed"].mean(),
            "speed_std": group["speed"].std(),
            "speed_median": group["speed"].median(),
            "speed_max": group["speed"].max(),
            "speed_cv": group["speed"].std() / group["speed"].mean(),
            
            "acceleration_mean": group["acceleration"].mean(),
            "acceleration_std": group["acceleration"].std(),
            "acceleration_max": group["acceleration"].max(),
            "acceleration_cv": group["acceleration"].std() / group["acceleration"].mean(),

            "direction_change_mean": group["angle_difference"].mean(),
            "direction_change_std": group["angle_difference"].std(),
            
            "movement_rate": len(group["distance"].dropna()) / duration,
            "idle_ratio": idle_ratio,
        })
        
        return group_result
