# ----------------------------------------------------------------------------
# CircuitPython Library for a Tasmota Smart Plug.
#
# Author: Bernhard Bablok
# License: GPL3
#
# Website: https://github.com/bablokb/circuitpython-tm_power
# ----------------------------------------------------------------------------

""" class TmPlug - public visible interface class """

import time

class TmPlug:
  """ interface class for Tasmota driven smart plugs """

  TIMEOUT = 2

  # --- constructor   --------------------------------------------------------

  def __init__(self,host,req_factory,debug=False):
    """ constructor
    host: ip or hostname of smart plug
    req_factory: object adafruit_requests.Session
    """

    # settings
    self._url   = f"http://{host}/cm?cmnd=status%2010"
    self._debug = debug
    self._req   = req_factory
    self._data  = None

  # --- print debug message   ------------------------------------------------

  def debug(self,msg):
    """ print debug message """
    if self._debug:
      print(msg)

  # --- update data from from the plug   -------------------------------------

  def update(self):
    """ update data """

    # Query plugs. The expected result is:
    #   {
    #     "StatusSNS": {
    #       "Time": "2026-01-10T13:34:33",
    #       "ENERGY": {
    #         "TotalStartTime": "2026-01-10T13:22:27",
    #         "Total": 0.001,
    #         "Yesterday": 0,
    #         "Today": 0.001,
    #         "Power": 41,
    #         "ApparentPower": 41,
    #         "ReactivePower": 0,
    #         "Factor": 1,
    #         "Voltage": 233,
    #         "Current": 0.175
    #       }
    #     }
    #   }

    response = None
    try:
      response = self._req.get(self._url, timeout=TmPlug.TIMEOUT)
      data = response.json()
      self._data              = data["StatusSNS"]["ENERGY"]
      self._data["timestamp"] = data["StatusSNS"]["Time"].replace('T',' ')
      if getattr(response,"socket",None):
        response.socket.close()
      response.close()
    except Exception as ex:
      self.debug(f"failed to query data from {self._url} with exception: {ex}")
      if response:
        if getattr(response,"socket",None):
          response.socket.close()
        response.close()
      raise

  # --- return data   --------------------------------------------------------

  def get_data(self, update=True):
    """ return data """
    if update:
      self.update()
    return self._data

  # --- provide some core properties   ---------------------------------------

  @property
  def power(self) -> float:
    """ current power """
    if not self._data:
      self.update()
    return self._data["Power"]

  @property
  def voltage(self) -> float:
    """ current voltage """
    if not self._data:
      self.update()
    return self._data["Voltage"]

  @property
  def current(self) -> float:
    """ current voltage """
    if not self._data:
      self.update()
    return self._data["Current"]

  @property
  def total_energy(self) -> float:
    """ total energy (since setting start-time) """
    if not self._data:
      self.update()
    return self._data["Total"]

  @property
  def today_energy(self) -> float:
    """ today's energy """
    if not self._data:
      self.update()
    return self._data["Today"]


  @property
  def yesterday_energy(self) -> float:
    """ yesterday's energy """
    if not self._data:
      self.update()
    return self._data["Yesterday"]

