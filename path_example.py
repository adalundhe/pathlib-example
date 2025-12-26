import pathlib
import json
from dataclasses import dataclass, fields
from typing import Any


@dataclass
class S3Config:
    profile_name: str = "default"
    regions: str = "us-east-1"
    max_keys: int = 10000
    delimiter: str = ""
    request_payer: str | None = None
    source_bucket: str | None = None
    source_base_prefix: str | None = None
    dest_bucket: str | None = None
    dest_base_prefix: str | None = None

    @classmethod
    def from_json(cls, profile: str = "default", file_name: str = "aws_config.json"):
        config_path = (
            pathlib.Path(__file__)
            .joinpath(
                profile,
                file_name,
            )
            .absolute()
            .resolve()
        )

        if not config_path.exists():
            raise FileNotFoundError(f"Configuration file nowt found: {file_name}")

        with open(config_path, "r") as config_file:
            data: dict[str, Any] = json.load(config_file)

        if profile not in data:
            raise ValueError(f"Profile - {profile} - not found in configuration file")

        return cls(
            **{
                field.name: data.get(field.name)
                for field in fields(cls)
                if data.get(field.name) is not None
            }
        )
