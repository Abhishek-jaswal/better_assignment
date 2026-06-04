from dataclasses import dataclass

@dataclass
class Alarm:
    id: int
    hour: int
    minute: int
    second: int
    triggered: bool = False

    @property
    def time_str(self) -> str:
        return f"{self.hour:02}:{self.minute:02}:{self.second:02}"