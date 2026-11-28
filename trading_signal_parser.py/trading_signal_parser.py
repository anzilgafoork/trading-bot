import re

# Sample Telegram trading signal
message = """
XAUUSD BUY

Entry: 3980.50
SL: 3975.00
TP1: 3985.00
TP2: 3990.00
TP3: 3995.00
"""

def extract_signal(text):

    patterns = {
        "Instrument": r"\b(XAUUSD)\b",
        "Direction": r"\b(BUY|SELL)\b",
        "Entry": r"Entry\s*:\s*(\d+(?:\.\d+)?)",
        "Stop Loss": r"SL\s*:\s*(\d+(?:\.\d+)?)",
        "TP1": r"TP1\s*:\s*(\d+(?:\.\d+)?)",
        "TP2": r"TP2\s*:\s*(\d+(?:\.\d+)?)",
        "TP3": r"TP3\s*:\s*(\d+(?:\.\d+)?)"
    }

    signal = {}

    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)

        if not match:
            raise ValueError(f"Missing or invalid field: {key}")

        signal[key] = match.group(1).upper() if key in [
            "Instrument", "Direction"
        ] else float(match.group(1))

    return signal


def main():

    print("=" * 42)
    print("   PYTHON TRADING SIGNAL PROCESSOR")
    print("=" * 42)

    try:
        signal = extract_signal(message)

        print("\nSIGNAL DETAILS")

        for key, value in signal.items():
            print(f"{key:<15}: {value}")

        choice = input("\nSelect Take Profit (2/3): ")

        if choice not in ["2", "3"]:
            print("ERROR: Invalid TP selection")
            return

        selected_tp = signal[f"TP{choice}"]

        print("\n" + "=" * 42)
        print("       PROCESSING RESULT")
        print("=" * 42)

        print(f"Selected Target : {selected_tp}")
        print("Signal Status   : Successfully Parsed")
        print("Validation      : Passed")
        print("Execution Mode  : DEMO ONLY")
        print("Live Trading    : DISABLED")

        print("=" * 42)

    except ValueError as error:
        print("\nSIGNAL REJECTED:", error)


if __name__ == "__main__":
    main()