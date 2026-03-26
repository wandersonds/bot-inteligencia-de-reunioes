import sounddevice as sd

device_info = sd.query_devices(11)
print(device_info)
