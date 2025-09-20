import paho.mqtt.client as mqtt


# Callback when connection is established
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT Broker!")
    else:
        print(f"Failed to connect, return code {rc}")


# Create client instance
client = mqtt.Client()
client.on_connect = on_connect

# Connect to broker
client.connect("localhost", 1883, 60)

# Start the loop
client.loop_forever()
