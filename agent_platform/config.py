from dataclasses import dataclass


@dataclass
class PlatformConfig:
    environment: str = "dev"
    model_name: str = "mock-model"
    max_steps: int = 5
    enable_logging: bool = True


config = PlatformConfig()

print(config.environment)
print(config.model_name)
print(config.max_steps)
print(config.enable_logging)