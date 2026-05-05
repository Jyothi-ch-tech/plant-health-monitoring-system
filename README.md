# 🌱 Simple Smart Plant Monitoring System (Raspberry Pi)

## 📌 Overview

This project is a **basic IIoT plant monitoring system** using Raspberry Pi.
It monitors temperature, humidity, and soil moisture, and automatically controls a water pump.

---

## 🚀 Features

* Temperature & Humidity monitoring (DHT11)
* Soil moisture detection
* Automatic water pump control
* MQTT-based cloud communication

---

## 🛠️ Components

* Raspberry Pi
* DHT11 Sensor
* Soil Moisture Sensor (Digital)
* Relay Module
* Water Pump

---

## ⚙️ Setup

```bash
pip install Adafruit_DHT paho-mqtt RPi.GPIO
python main.py
```

---

## 🔁 Working

* Reads temperature & humidity
* Checks soil condition (wet/dry)
* If soil is dry → pump ON
* If soil is wet → pump OFF
* Sends data to MQTT cloud

---

## 📊 Output Example

```
{
  "temperature": 27,
  "humidity": 60,
  "soil": "Dry",
  "pump": "ON"
}
```

## 🎯 Conclusion

A simple and efficient IIoT system for automatic plant care.

---
