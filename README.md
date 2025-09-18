# RK Keyboard Macro JSON Generator

This Python script generates JSON macros for RK keyboards. It was tested with the **RK L75 keyboard** and is intended for use with the [RK Gaming WebHID Configurator](https://drive.rkgaming.com/).

## Features

* Converts arbitrary text into valid JSON macro objects.
* Supports:

  * Lowercase and uppercase letters (Shift handled automatically).
  * Digits (0–9).
  * Space and common punctuation.
  * Shift-modified characters such as `! @ # $ % ^ & * ( ) _ + { } | : \" ~ < > ?`.
* Allows configurable delay (in milliseconds) between press/release actions.

## How It Works

Each character is translated into an array of **press** and **release** actions in JSON format, matching the WebHID configurator’s expected structure:

```json
{
  "action": 0,    // 0 = Press, 1 = Release
  "type": 0,      // 0 = Normal key, 1 = Modifier (Shift)
  "delay": 30,    // Delay in ms
  "key": 32,      // HID key code
  "index": 0      // Action order
}
```

Shifted characters (e.g., `_`, `A`, `!`) automatically include Shift press/release events with `"type": 1`.

## Usage

1. Ensure you have Python 3 installed.
2. Save the script (`macro_json_generator.py`).
3. Run it in a terminal:

   ```bash
   python macro_json_generator.py
   ```
4. Enter your desired text and delay when prompted.
5. Copy the generated JSON output and paste it into the RK WebHID Configurator.

## Example

Input:

```
Text: Hello_123!
Delay: 30
```

Output (truncated):

```json
[
  {"action":0,"type":1,"delay":30,"key":225,"index":0},
  {"action":0,"type":0,"delay":30,"key":11,"index":1},
  {"action":1,"type":0,"delay":30,"key":11,"index":2},
  {"action":1,"type":1,"delay":0,"key":225,"index":3},
  ...
]
```

## Notes

* Designed for **US QWERTY layout**. Other layouts may produce different results.
* Currently supports common ASCII symbols. Extended characters are not included.
* Tested with RK L75, but should work with other RK keyboards using the WebHID tool.

## License

This project is released under the MIT License.
