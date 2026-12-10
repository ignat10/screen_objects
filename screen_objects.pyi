from pathlib import Path
from typing import ClassVar


class SwipeSpeed:
    Slow: ClassVar[SwipeSpeed]
    Normal: ClassVar[SwipeSpeed]
    Fast: ClassVar[SwipeSpeed]
    Turbo: ClassVar[SwipeSpeed]

class ScreenObject:
    def exists(self, timeout: float = 0.0, index: int | None = None) -> bool: ...

    def force_exists(self, timeout: float = 0.0, index: int | None = None) -> None: ...

    def tap(
        self,
        timeout: float = 0.0,
        index: int | None = None,
        times: int = 1,
        interval: float = 0.0,
    ) -> bool: ...

    def force_tap(
        self,
        timeout: float = 0.0,
        index: int | None = None,
        times: int = 1,
        interval: float = 0.0,
    ) -> None: ...

    def swipe(
        self, angle: float, speed: SwipeSpeed, duration: float, index: int | None = None
    ) -> bool: ...

    def force_swipe(
        self, angle: float, speed: SwipeSpeed, duration: float, index: int | None = None
    ) -> None: ...

    def count(self) -> int: ...

    def tap_each(self) -> int: ...

    def calibrate(
        self,
        fixed: bool = False,
        region: str | None = None,
        index: int | None = None,
    ) -> None: ...

def get_objects(objects_dir: Path, regions_dir: Path | None = None) -> dict[str, ScreenObject]: ...

class ScreenRegion:
    def calibrate(self) -> None: ...

def get_regions(regions_dir: Path) -> dict[str, ScreenRegion]: ...

def device_config(
    adb: Path = Path("adb"),
    serial: str | None = None,
    app: str | None = None,
) -> None: ...

def start_app(args: list[str] | None = None) -> None: ...

def close_app() -> None: ...

def run_adb(args: list[str], check: bool = False) -> tuple[int | None, str, str]: ...

def reset_screen() -> None: ...

def tap_center() -> None: ...

def swipe_center(angle: float, speed: SwipeSpeed, duration: float) -> None: ...

def screenshot(path: Path | None = None) -> None: ...

def back() -> None: ...

def home() -> None: ...

def write(text: str) -> None: ...
