import platform
import statistics
import sys
import time
from pathlib import Path


def trial(skip):
    sys.path[:0] = [str(Path(__file__).resolve().parents[1] / p) for p in ["src", "tests"]]
    from fakes import FakeDriveClient, folder_link
    from gdrive_turbo_copy.copier import Copier
    from gdrive_turbo_copy.models import CopyConfig, VerifyMode

    c = FakeDriveClient()
    src = c.add_folder("Source")
    dst = c.add_folder("Destination")
    for i in range(20):
        folder = c.add_folder(f"folder-{i}", src)
        for j in range(10):
            last = c.add_file(f"{j}.txt", folder, size=4, md5="demo", mime="text/plain")

    def run(fast):
        return Copier(
            c,
            CopyConfig(
                source_link=folder_link(src),
                dest_link=folder_link(dst),
                workers=1,
                verify_mode=VerifyMode.CHECKSUM,
                skip_completed_folders=fast,
            ),
        ).run()

    c.copy_fail_ids = {last}
    assert run(True).copied_count == 199
    c.copy_fail_ids.clear()
    c.list_children_calls.clear()
    start = time.perf_counter()
    result = run(skip)
    elapsed = (time.perf_counter() - start) * 1000
    assert result.completed and result.copied_count == 1 and not result.has_failures
    return elapsed, len(c.list_children_calls), result.skipped_complete_folders


if __name__ == "__main__":
    print(platform.system(), platform.python_version())
    rows = {False: [], True: []}
    for i in range(9):
        for flag in (bool(i % 2), not bool(i % 2)):
            rows[flag].append(trial(flag))
    for flag, samples in rows.items():
        print(flag, [round(statistics.median(v), 2) for v in zip(*samples, strict=True)])
