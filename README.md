Query Data from Tasmota Smart Power Plugs
=========================================

This repository provides a basic library to query power data from
smart power plugs with Tasmota firmware. This is not a Python
wrapper for the complete Tasmota-API, it only provides a very
minimal subset of functionality.


Installation
------------

Just copy `tm_power.py` to your device. No other libraries are necessary.


Usage
-----

An UI-based application that uses this library as a submodule is
available in my repository
<https://github.com/bablokb/cp-tm_power-display>.

Simple test applications are available in the folder `examples/`. You
basically create a plug object:

    import adafruit_requests
    import socketpool
    import wifi
    
    from tm_power import TmPlug
    
    wifi.radio.connect('my_ssid','my_passwd')
    pool = socketpool.SocketPool(wifi.radio)
    req_factory = adafruit_requests.Session(pool)
    plug = TmPlug(ip,req_factory)

and then query the data with:

    while True:
      data = plug.get_data()
      process_data(data)
