import json

# Basic HID key mapping for letters (a-z)
# HID usage IDs for letters: 'a' = 4, 'b' = 5, ..., 'z' = 29
hid_map = {chr(i + 97): i + 4 for i in range(26)}

# Correct mapping for numbers (USB HID):
# '1' -> 30, '2' -> 31, ..., '9' -> 38, '0' -> 39
digits_map = {str(i): 29 + i for i in range(1, 10)}
digits_map['0'] = 39
hid_map.update(digits_map)

# Add space
hid_map[" "] = 44

# Add base punctuation (unshifted)
hid_map.update({
    "-": 45,
    "=": 46,
    "[": 47,
    "]": 48,
    "\\": 49,
    ";": 51,
    "'": 52,
    "`": 53,
    ",": 54,
    ".": 55,
    "/": 56,
})

# Special shifted symbols mapping (character -> base key HID)
shift_map = {
    "_": 45,  # shift + '-'
    "!": 30,  # shift + '1'
    "@": 31,
    "#": 32,
    "$": 33,
    "%": 34,
    "^": 35,
    "&": 36,
    "*": 37,
    "(": 38,
    ")": 39,
    "+": 46,  # shift + '='
    "{": 47,  # shift + '['
    "}": 48,  # shift + ']'
    "|": 49,  # shift + '\\'
    ":": 51,  # shift + ';'
    "\"": 52,  # shift + '"'
    "~": 53,  # shift + '`'
    "<": 54,  # shift + ','
    ">": 55,  # shift + '.'
    "?": 56,  # shift + '/'
}

SHIFT_KEY = 225  # HID code for Left Shift


def text_to_macro(text, delay):
    actions = []
    index = 0

    for char in text:
        needs_shift = False

        if char in shift_map:
            needs_shift = True
            keycode = shift_map[char]
        elif char.isalpha() and char.isupper():
            needs_shift = True
            keycode = hid_map[char.lower()]
        elif char in hid_map:
            keycode = hid_map[char]
        else:
            raise ValueError(f"Character '{char}' not supported in HID map.")

        if needs_shift:
            # Press Shift (type 1)
            actions.append({
                "action": 0,
                "type": 1,
                "delay": delay,
                "key": SHIFT_KEY,
                "index": index
            })
            index += 1

        # Press key (type 0)
        actions.append({
            "action": 0,
            "type": 0,
            "delay": delay,
            "key": keycode,
            "index": index
        })
        index += 1

        # Release key
        actions.append({
            "action": 1,
            "type": 0,
            "delay": delay,
            "key": keycode,
            "index": index
        })
        index += 1

        if needs_shift:
            # Release Shift (type 1)
            actions.append({
                "action": 1,
                "type": 1,
                "delay": 0,
                "key": SHIFT_KEY,
                "index": index
            })
            index += 1

    return actions


if __name__ == "__main__":
    text = input("Enter text to convert into macro: ")
    delay = int(input("Enter delay in ms between actions: "))

    macro = text_to_macro(text, delay)
    print(json.dumps(macro, indent=4))
