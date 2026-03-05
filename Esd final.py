from machine import Pin, time_pulse_us
import time

# Ultrasonic sensor pins
trigger = Pin(5, Pin.OUT)
echo = Pin(18, Pin.IN)

# LED pin
led = Pin(13, Pin.OUT)

# Threshold distance (in centimeters)
threshold_distance = 20  # Distance under which the LED will be triggered

# Function to measure distance using HC-SR04
def measure_distance():
    # Send a 10us pulse to trigger the sensor
    trigger.off()
    time.sleep_us(2)
    trigger.on()
    time.sleep_us(10)
    trigger.off()
    # Measure the time for the echo to return
    try:
        duration = time_pulse_us(echo, 1, 30000)  # timeout after 30ms
        distance = (duration / 2) * 0.0343  # Convert time to distance in cm
        return distance if distance >= 2 else None  # Ignore very small readings
    except OSError:  # Handle cases where no pulse is received
        return None

# Main loop
while True:
    distance = measure_distance()  # Measure the distance
    if distance is not None:
        print(f"Distance: {distance:.2f} cm")
        # Trigger LED if object is too close
        if distance < threshold_distance:
            led.on()
        else:
            led.off()
    else:
        print("Out of range or no object detected")
    time.sleep(0.1)  # Short delay between measurements

