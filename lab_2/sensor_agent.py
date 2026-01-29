import random
import asyncio
import logging
from datetime import datetime

from spade.agent import Agent
from spade.behaviour import PeriodicBehaviour


logging.basicConfig(
    filename="lab_2/sensor_agent.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
)


class DisasterEnvironment:
    def __init__(self):
        self.disaster_types = ["Fire", "Flood", "Earthquake", "Storm", "Landslide", "Virus Outbreak"]
        self.severity_levels = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]

    def sense_environment(self):
        return {
            "disaster": random.choice(self.disaster_types),
            "severity": random.choices(
                self.severity_levels,
                weights=[40, 30, 20, 10],
                k=1
            )[0],
            "timestamp": datetime.now().isoformat()
        }



class SensorAgent(Agent):

    class SenseBehaviour(PeriodicBehaviour):
        async def run(self):
            percept = self.agent.environment.sense_environment()

            log_entry = (
                f"Disaster Detected | "
                f"Type: {percept['disaster']} | "
                f"Severity: {percept['severity']}"
            )

            print(log_entry)
            logging.info(log_entry)

    async def setup(self):
        print(f"[SensorAgent] {self.jid} started")
        self.environment = DisasterEnvironment()
        self.add_behaviour(self.SenseBehaviour(period=5))


async def main():
    jid = "ebaidoo049@xmpp.jp"
    password = "123456789"

    agent = SensorAgent(jid, password)
    await agent.start()

    try:
        while agent.is_alive():
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        await agent.stop()
        print("SensorAgent stopped")


if __name__ == "__main__":
    asyncio.run(main())
