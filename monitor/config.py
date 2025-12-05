"""Загрузка конфигурации приложения из TOML-файла."""
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict

try:
    import tomllib  # Python 3.11+
except ModuleNotFoundError:  # pragma: no cover
    import tomli as tomllib


DEFAULT_CONFIG_PATH = Path(__file__).resolve().parent.parent / "config.toml"


@dataclass
class ModbusSettings:
    host: str = "192.168.0.114"
    port: int = 504
    timeout: float = 3.0
    poll_interval_ms: int = 250
    dispatch_interval_ms: int = 120


@dataclass
class AppConfig:
    modbus: ModbusSettings = field(default_factory=ModbusSettings)


def _merge(source: Dict[str, Any], target: Any) -> Any:
    for key, value in source.items():
        if hasattr(target, key):
            attr = getattr(target, key)
            if isinstance(attr, ModbusSettings) and isinstance(value, dict):
                _merge(value, attr)
            elif isinstance(attr, (int, float, str)):
                setattr(target, key, attr.__class__(value))
    return target


def load_config(path: Path = DEFAULT_CONFIG_PATH) -> AppConfig:
    config = AppConfig()
    if path.exists():
        raw = tomllib.loads(path.read_text(encoding="utf-8"))
        modbus_data = raw.get("modbus", {})
        if isinstance(modbus_data, dict):
            _merge({"modbus": modbus_data}, config)
    return config


def get_config() -> AppConfig:
    return load_config()
