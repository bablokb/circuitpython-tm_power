# ----------------------------------------------------------------------------
# Simple testprogram for the tm_power library.
#
# Author: Bernhard Bablok
# License: GPL3
#
# Website: https://github.com/bablokb/circuitpython-tm_power
# ----------------------------------------------------------------------------

INTERVAL = 15

import time

import adafruit_requests
from tm_power import TmPlug

# Get hostname and wifi details from a secrets.py file
try:
  from secrets import secrets
except ImportError:
  print("WiFi secrets are kept in secrets.py, please add them there!")
  raise

# --- connect-helper   -------------------------------------------------------

def connect():
  """ try to connect """
  for _ in range(3):
    try:
      print("connecting to AP...")
      wifi.radio.connect(secrets["ssid"], secrets["password"])
      print("... connected")
      break
    except Exception as e:
      print("Failed:\n", e)
      time.sleep(1)
      continue

# --- main program   ----------------------------------------------------------

try:
  import wifi
  import socketpool
  connect()
  pool = socketpool.SocketPool(wifi.radio)
except:
  # CPython
  import socket as pool

req_factory = adafruit_requests.Session(pool)
plug = TmPlug(secrets['hostname'],req_factory)

while True:
  print("reading data...")
  data = plug.get_data()
  print(f"{data=}")
  time.sleep(INTERVAL)
