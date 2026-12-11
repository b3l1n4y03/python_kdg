import asyncio
import json
import aiocoap
import random

THINGSBOARD_HOST = "HOST"
ACCESS_TOKEN = "TOKEN"

def get_sensor_data():
    data = {
        "bodemvochtigheid": random.uniform(0, 100),
        "lichtomgeving": random.uniform(100, 1000),
        "temperature": random.uniform(20, 30),
        "vochtigheid": random.uniform(20, 90)
    }
    return data

async def send_telemetry(data):
    protocol = await aiocoap.Context.create_client_context()

    payload = json.dumps(data).encode('utf-8')
    
    request = aiocoap.Message(code=aiocoap.POST, payload=payload)
    request.set_request_uri(f'coap://{THINGSBOARD_HOST}:5683/api/v1/{ACCESS_TOKEN}/telemetry')

    try:
        response = await protocol.request(request).response
        print(f"Response Code: {response.code}")
    except Exception as e:
        print(f"Failed to send telemetry data: {e}")

async def main():
    sensor_data = get_sensor_data()
    print(sensor_data)
    
    await send_telemetry(sensor_data)

if __name__ == "__main__":
    asyncio.run(main())
