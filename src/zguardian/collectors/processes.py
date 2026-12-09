"""Read-only process inventory using psutil."""

from __future__ import annotations

import psutil

from zguardian.collectors.base import CollectionResult, Collector
from zguardian.collectors.models import ProcessRecord


class ProcessCollector(Collector[ProcessRecord]):
    """Collect basic process metadata without arguments, users, or environment."""

    name = "processes"

    def collect(self) -> CollectionResult[ProcessRecord]:
        records: list[ProcessRecord] = []
        errors: list[str] = []

        try:
            processes = psutil.process_iter(
                attrs=["pid", "ppid", "name", "status", "create_time"]
            )
            for process in processes:
                try:
                    info = process.info
                    records.append(
                        ProcessRecord(
                            pid=int(info["pid"]),
                            name=info.get("name"),
                            parent_pid=info.get("ppid"),
                            status=info.get("status"),
                            started_at=info.get("create_time"),
                        )
                    )
                except psutil.Error as exc:
                    errors.append(
                        f"process {getattr(process, 'pid', 'unknown')}: "
                        f"{type(exc).__name__}"
                    )
        except psutil.Error as exc:
            errors.append(f"process enumeration: {type(exc).__name__}")

        return CollectionResult(items=tuple(records), errors=tuple(errors))
