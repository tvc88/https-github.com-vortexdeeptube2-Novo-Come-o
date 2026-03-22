import subprocess
import time
from datetime import datetime
from pathlib import Path
import utils

EXEC_CONV = True


class Recorder:
    def __init__(self, config):
        self.config = config
        self.recording = False
        self.process = None
        self.current_file = None

    def _build_command(self, url, quality, output_file):
        return [
            "streamlink",
            "--retry-streams", "5",
            "-o", str(output_file),
            url,
            quality
        ]

    def _start_streamlink(self, url, quality, output_file):
        cmd = self._build_command(url, quality, output_file)

        process = subprocess.Popen(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            text=True
        )

        time.sleep(3)

        if process.poll() is not None:
            error_msg = process.stderr.read()
            raise RuntimeError(f"Streamlink falhou ao iniciar:\n{error_msg}")

        return process

    def start_manual(self, url):
        if self.recording:
            return

        output_dir = Path(self.config.output_dir_manual)
        output_dir.mkdir(parents=True, exist_ok=True)

        filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S.ts")
        output_file = output_dir / filename

        self.process = self._start_streamlink(url, self.config.qualidade, output_file)

        self.recording = True
        self.current_file = output_file

    def stop_manual(self):
        if not self.recording:
            return

        self.process.terminate()
        self.process.wait()

        self.recording = False

        if self.current_file and self.current_file.exists():
            utils.convert_to_mp4(self.current_file)

    def start_auto(self, url, name):
        output_dir = Path(self.config.output_dir_monitor)
        output_dir.mkdir(parents=True, exist_ok=True)

        filename = f"{name}_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.ts"
        output_file = output_dir / filename

        process = self._start_streamlink(url, self.config.qualidade, output_file)

        return process, output_file
