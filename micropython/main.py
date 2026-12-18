"""
GymTimer - control a 4 digit timer based on input from a 3 button footpedal
"""

import gc
from time import localtime, sleep_ms
from machine import Pin, Timer

from display import Display, RED, GREEN, BLUE

LEFT_BUTTON_PIN = 16
RIGHT_BUTTON_PIN = 17
MIDDLE_BUTTON_PIN = 18


def logtime():
    """get a formatted time to include in log entries"""
    return "{:02d}/{:02d}/{:02d} {:02d}:{:02d}:{:02d}\t".format(*localtime())


def twenty_minute_timer():
    """Action for left button"""
    print(f"# {logtime()}\tStarting two minute counter")
    start_timer(60 * 20)


def add_five_minutes():
    """Action for right button"""
    print(f"# {logtime()}\tStarting one minute counter")
    global value
    value = value + (5 * 60)


def pause_timer():
    """Action for left button"""
    global pause
    pause = not pause
    if not pause:
        print(f"# {logtime()}\Timer unpaused")
    else:
        print(f"# {logtime()}\tTimer paused")


def handler(p):
    """irq handler to set the "clicked" attribute on all the buttons"""
    global buttons
    for button in buttons:
        if p == button.pin:
            button.clicked = True


class Button:
    """Class for buttons on footpedal

    Button is defined with a gpio pin to watch and an action to take."""

    def __init__(self, gpio, action):
        self.clicked = False
        self.id = gpio
        self.gpio = gpio
        self.pin = Pin(self.gpio, Pin.IN, Pin.PULL_UP)
        self.pin.irq(trigger=Pin.IRQ_FALLING, handler=handler, hard=True)
        self.action = action

    def check_for_action(self):
        """call the action func if the button was pressed"""
        if self.clicked and self.pin.value() == 0:
            self.action()
            # print('\tfree: {} allocated: {}'.format(gc.mem_free(), gc.mem_alloc()))


buttons = [
    Button(LEFT_BUTTON_PIN, add_five_minutes),
    Button(MIDDLE_BUTTON_PIN, twenty_minute_timer),
    Button(RIGHT_BUTTON_PIN, pause_timer),
]

display = Display(270, 28, 8)

value = 0
colon = True
pause = False


def update_display(t):
    """This gets called _twice each second_ (to allow us to pulse the colon).
    So if you want to do something once each second, put it in the
    if not colon block
    Note the not colon block will not be reached if the timer is paused.
    If you need your code to execute even while the timer is paused, you'll
    have to add a not colon block before the if pause.
    """
    global value, colon, pause

    if pause:
        return

    if not colon:  # only adjust the value every other invocation
        value = value - 1
        value = 0 if value < 0 else value % 10000
    colon = not colon
    color = BLUE
    if value < (3 * 60):
        color = RED
    if value == 0:
        color = GREEN

    display.show(value, colon, color)  # "clock" converts seconds to MM:SS)


def start_timer(seconds):
    """get the start value displayed quickly"""
    global value  # make sure to update the global
    value = seconds
    pause = False
    display.show(value, True)


timer = Timer()  # global, single timer
timer.init(period=500, mode=Timer.PERIODIC, callback=update_display)

while True:
    for button in buttons:
        button.clicked = False

    while not buttons[0].clicked and not buttons[1].clicked and not buttons[2].clicked:
        pass

    sleep_ms(20)  # debounce, in addition to HW debounce RC circuit
    for button in buttons:
        button.check_for_action()
