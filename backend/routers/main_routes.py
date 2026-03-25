import requests
import os
import logging
import configparser

config = configparser.ConfigParser()
config.read("config.ini")

url = config["api"]["url"]
client_secret = config["api"]["client_secret"]
client_id = config["api"]["client_id"]
timeout = int(config["api"]["timeout"])


def load(path):
    try:
        response = requests.get(
            url,
            timeout=timeout,
            headers={"Authorization": f"Bearer = {client_secret}",
                     "Client-Id": client_id},
        )

        return response.json()
    except Exception as e:
        logging.error(f"Error loading data: {e}")
        return {"error": "Failed to load data"}
