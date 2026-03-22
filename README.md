# Streamlink GUI Recorder

A PyQt6 application to record livestreams using [Streamlink](https://streamlink.github.io/). Recordings are automatically converted to MP4 using [FFmpeg](https://ffmpeg.org/).

## System requirements

- Python 3.8 or newer
- Streamlink 7.4.0 available in your `PATH`
- FFmpeg available in your `PATH`
- PyQt6 6.9.1 (installed via `pip`)

Ubuntu/Debian users can install the required system packages with:

```sh
apt-get update
apt-get install ffmpeg libegl1 libegl-mesa0
```

## Installation

```sh
git clone <repo-url>
cd Novo-Come-o
pip install -r requirements.txt
```

## Development setup

Create a Python virtual environment before installing the dependencies:

```sh
python -m venv .venv
source .venv/bin/activate  # On Windows use .venv\Scripts\activate
pip install -r requirements.txt
```

With the environment activated you can run the test suite:

```sh
pytest
```

Automated tests are located in the `tests/` directory and are executed
with `pytest`.

## Python package versions

The application was developed and tested with the following library versions:

| Package    | Version |
|------------|---------|
| PyQt6      | 6.9.1   |
| streamlink | 7.4.0   |
| pytest     | 8.4.1   |
| pytest-qt  | 4.4.0   |

## Running

Launch the GUI with:

```sh
python streamlink_gui_recorder.py
```

On Windows you may use `executar.bat`.

## Basic usage

1. **Manual recording** – add a label and live URL in the first tab and click **Gravar**. Use **Encerrar** to stop and convert the file.
2. **Channel monitoring** – add channels in the second tab. Active channels start recording automatically when they go live.
3. **Telegram tab** – fill in your bot token and chat ID to receive start/finish notifications.

Recordings are stored in the `GRAVACOES MANUAIS` and `MONITORAMENTO` folders defined in the configuration.

## Configuration file

Settings are stored in a local `config.json` file which is ignored by git. A
minimal example:

```json
{
  "output_dir_manual": "E:\\STREAMLINK\\GRAVACOES MANUAIS",
  "output_dir_monitor": "E:\\STREAMLINK\\MONITORAMENTO",
  "monitored": [],
  "telegram_token": "<YOUR_TOKEN>",
  "telegram_chat_id": "<YOUR_CHAT_ID>"
}
```

You can edit this file directly or save changes through the GUI. Alternatively,
Telegram credentials may be provided via the environment variables
`TELEGRAM_TOKEN` and `TELEGRAM_CHAT_ID`.

## External tools

The recorder relies on Streamlink for downloads and FFmpeg for conversion. Ensure both commands work from the terminal:

```sh
streamlink --version
ffmpeg -version
```


## License

This project is licensed under the [MIT License](LICENSE).
