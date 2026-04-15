import pandas as pd


class KeystrokeFeatureExtractor:
    pause_threshold = 1.0
 
    def __init__(self, keystrokes: list):
        self.df = pd.DataFrame([k.__dict__ for k in keystrokes])

    def extract(self) -> pd.DataFrame:
        if self.df.empty:
            return pd.DataFrame(columns=["session_id"])
        
        self.preprocess()
        self.timing_of_keystrokes()
        self.error_correction()
        self.pause()
        self.z_scores()
        
        features = self.df.groupby("session_id").apply(self.session_averages).reset_index()
        return features.fillna(0)

    def preprocess(self):
        self.df["press_time"] = pd.to_datetime(self.df["press_time"], errors="coerce")
        self.df["release_time"] = pd.to_datetime(self.df["release_time"], errors="coerce")
        self.df = self.df.dropna(subset=["press_time", "release_time", "key", "session_id"])
        self.df = self.df.sort_values(["session_id", "press_time"])

    def timing_of_keystrokes(self):
        self.df["hold_time"] = (self.df["release_time"] - self.df["press_time"]).dt.total_seconds()
        self.df["next_press"] = self.df.groupby("session_id")["press_time"].shift(-1)
        self.df["down_down"] = (self.df["next_press"] - self.df["press_time"]).dt.total_seconds()
        self.df["up_down"] = (self.df["next_press"] - self.df["release_time"]).dt.total_seconds()
        self.df["gap"] = self.df.groupby("session_id")["press_time"].diff().dt.total_seconds()

    def error_correction(self):
        self.df["is_backspace"] = self.df["key"].str.lower().isin(["backspace", "delete"])

    def pause(self):
        self.df["is_pause"] = (self.df["gap"] > self.pause_threshold).fillna(False)
        self.df["burst_id"] = self.df.groupby("session_id")["is_pause"].cumsum()
        
    def z_scores(self):
        self.df["hold_z"] = self.df.groupby("session_id")["hold_time"].transform(lambda s: (s - s.mean()) / s.std())
        self.df["down_down_z"] = self.df.groupby("session_id")["down_down"].transform(lambda s: (s - s.mean()) / s.std())
        self.df["up_down_z"] = self.df.groupby("session_id")["up_down"].transform(lambda s: (s - s.mean()) / s.std())

        self.df["hold_down_down_ratio"] = self.df["hold_time"] / self.df["down_down"]
    
    def session_averages(self, group: pd.DataFrame):
        group = group.dropna(subset=["hold_time", "down_down"])
        
        duration = (group["press_time"].iloc[-1] - group["press_time"].iloc[0]).total_seconds()
        pauses = group.loc[group["is_pause"], "gap"].dropna()
        bursts = group.groupby("burst_id").size()
        corrections = group.loc[group["is_backspace"], "gap"].dropna()
        
        group_result = pd.Series({
            "hold_time_mean": group["hold_time"].mean(),
            "hold_time_std": group["hold_time"].std(),
            "hold_time_median": group["hold_time"].median(),
            "hold_time_cv": group["hold_time"].std() / group["hold_time"].mean(),
            
            "down_down_mean": group["down_down"].mean(),
            "down_down_std": group["down_down"].std(),
            "down_down_median": group["down_down"].median(),
            
            "up_down_mean": group["up_down"].mean(),
            "up_down_std": group["up_down"].std(),
            "up_down_median": group["up_down"].median(),
            
            "hold_z_mean": group["hold_z"].mean(),
            "hold_z_std": group["hold_z"].std(),
            "down_down_z_mean": group["down_down_z"].mean(),
            "up_down_z_mean": group["up_down_z"].mean(),
            "hold_down_down_ratio_mean": group["hold_dd_ratio"].mean(),
            
            "typing_speed": len(group) / duration,
            "backspace_rate": group["is_backspace"].mean(),
            "pause_rate": group["is_pause"].mean(),
            "pause_time_mean": pauses.mean() if not pauses.empty else 0.0,
            "pause_time_median": pauses.median() if not pauses.empty else 0.0,
            "burst_length_mean": bursts.mean(),
            "burst_length_max": bursts.max(),
            "correction_mean": corrections.mean() if not corrections.empty else 0.0,
        })
        
        return group_result
