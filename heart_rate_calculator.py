
def calculate_heart_rate(beats, seconds):
    if beats <= 0 or seconds <= 0:
        raise ValueError("Values must be positive.")

    return (beats / seconds) * 60


print("HEART RATE CALCULATOR")

try:
    beats = int(input("Enter number of beats: "))
    seconds = float(input("Enter duration in seconds: "))

    bpm = calculate_heart_rate(beats, seconds)

    print(f"Heart rate: {bpm:.1f} BPM")

except ValueError as error:
    print("Invalid input:", error)
