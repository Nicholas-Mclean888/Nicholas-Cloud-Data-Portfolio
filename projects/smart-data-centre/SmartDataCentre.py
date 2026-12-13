"""Windows-based Smart Data Centre CPS sensor simulator (Python 3.11+)."""
import json
import os
import random
import threading
import time
import msvcrt
from datetime import UTC, datetime

import paho.mqtt.client as mqtt

BROKER = os.getenv("MQTT_BROKER", "broker.hivemq.com")
PORT = int(os.getenv("MQTT_PORT", "1883"))
TOPIC = os.getenv("MQTT_TOPIC", "smartdatacentre/sensors/data")
RACKS = [f"rack_{i:02d}" for i in range(1, 6)]
DEMO_DURATION = 10
PUBLISH_INTERVAL = 3


def generate_readings():
    """Generate baseline readings, then inject random anomalies and faults."""
    t = round(random.uniform(18, 27), 2)
    h = round(random.uniform(40, 60), 2)
    p = round(random.uniform(2, 15), 2)
    v = round(random.uniform(0.1, 2.0), 2)
    s = random.randint(0, 10)
    a = round(random.uniform(0.5, 5.0), 2)
    rack = random.choice(RACKS)
    # Probabilities are per generated reading, not per rack or per hour.
    if random.randint(1, 1000) == 1:
        t = round(random.uniform(40, 60), 2)
    if random.randint(1, 24) == 1:
        p = round(random.uniform(15, 20), 2)
    if random.randint(1, 10000000) == 1:
        a = round(random.uniform(0.1, 0.4), 2)
    if random.randint(1, 32) == 1:
        v = round(random.uniform(6, 10), 2)
    if random.randint(1, 1000000) == 1:
        s = random.randint(60, 100)
    if random.randint(1, 40) == 1:
        h = round(random.uniform(5, 19) if random.randint(0, 1) == 0 else random.uniform(71, 90), 2)
    # Missing and out-of-range sensor values.
    if random.randint(1, 15) == 1:
        s = None
    if random.randint(1, 10) == 1:
        v = None
    if random.randint(1, 60) == 1:
        t = round(random.uniform(-10, -1), 2)
    if random.randint(1, 35) == 1:
        h = round(random.uniform(101, 110), 2)
    if random.randint(1, 40) == 1:
        p = round(random.uniform(25, 30), 2)
    # Combined critical-event conditions.
    if random.randint(1, 1000) == 1:
        t = round(random.uniform(46, 60), 2)
        v = round(random.uniform(7, 10), 2)
    if random.randint(1, 6000) == 1:
        s = random.randint(60, 100)
        t = round(random.uniform(45, 70), 2)
    if random.randint(1, 1200) == 1:
        t = round(random.uniform(41, 55), 2)
        a = round(random.uniform(0.1, 0.4), 2)
    return dict(rack_id=rack, temperature=t, humidity=h, power_kw=p,
                vibration=v, smoke_level=s, airflow=a)


def demo_readings(rack, event):
    data = dict(rack_id=rack, temperature=24.0, humidity=50.0,
                power_kw=10.0, vibration=1.5, smoke_level=5, airflow=3.0)
    data.update({
        "EQUIPMENT_FAILURE": dict(temperature=52.0, vibration=9.0),
        "FIRE_RISK": dict(temperature=60.0, smoke_level=85),
        "COOLING_FAILURE": dict(temperature=48.0, airflow=0.2),
    }[event])
    return data


def main():
    connected = threading.Event()

    def on_connect(client, userdata, flags, reason_code, properties):
        if reason_code == 0:
            connected.set()
            print("Connected to MQTT broker.")
        else:
            connected.clear()
            print(f"MQTT connection rejected: {reason_code}")

    def on_disconnect(client, userdata, flags, reason_code, properties):
        connected.clear()
        print(f"MQTT disconnected: {reason_code}")

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.reconnect_delay_set(min_delay=1, max_delay=30)
    selected_rack = RACKS[0]
    demo_event = None
    remaining = 0
    events = {"e": "EQUIPMENT_FAILURE", "f": "FIRE_RISK", "c": "COOLING_FAILURE"}
    print("SMART DATA CENTRE - SENSOR SIMULATOR")
    print(f"Broker: {BROKER}:{PORT} | Topic: {TOPIC}")
    print("Unencrypted MQTT: simulated data only.")
    print("1-5: Select rack | E: Equipment | F: Fire | C: Cooling")
    print("N: Normal simulation | Ctrl+C: Stop")
    print(f"Default rack: {selected_rack} | Mode: NORMAL")
    try:
        client.connect_async(BROKER, PORT, 60)
        client.loop_start()
        while True:
            if msvcrt.kbhit():
                key = msvcrt.getwch().lower()
                if key in ("1", "2", "3", "4", "5"):
                    selected_rack = f"rack_0{key}"
                    print(f"Selected rack: {selected_rack}")
                elif key in events:
                    demo_event, remaining = events[key], DEMO_DURATION
                elif key == "n":
                    demo_event, remaining = None, 0
                    print("Normal simulation resumed.")
            if not connected.wait(timeout=1):
                print("Waiting for MQTT connection...")
                time.sleep(2)
                continue
            data = generate_readings()
            if demo_event:
                data = demo_readings(selected_rack, demo_event)
                print(f"DEMO: {demo_event} | {selected_rack} | Remaining: {remaining}")
            data["timestamp"] = datetime.now(UTC).isoformat()
            # Preserve original QoS 0: local send confirmation, not broker acknowledgement.
            info = client.publish(TOPIC, json.dumps(data), qos=0)
            sent = False
            if info.rc == mqtt.MQTT_ERR_SUCCESS:
                try:
                    info.wait_for_publish(timeout=2)
                    sent = info.is_published()
                except (RuntimeError, ValueError) as exc:
                    print(f"MQTT publish error: {exc}")
            if sent:
                print("Sent (QoS 0):")
                print(json.dumps(data, indent=4))
                if demo_event:
                    remaining -= 1
                    if remaining == 0:
                        demo_event = None
                        print("Demonstration complete.")
            else:
                print(f"Publication not confirmed locally (result: {info.rc}).")
            print("-" * 50)
            time.sleep(PUBLISH_INTERVAL)
    except KeyboardInterrupt:
        print("\nSimulation stopped.")
    finally:
        client.disconnect()
        client.loop_stop()


if __name__ == "__main__":
    main()
