"""
Classes for buttons on footpedal
"""

from machine import Pin

class Buttons:
    """ Represents a collection of buttons.
        Each button is a gpio pin and an action
    """

    def __init__(self, button_defs):
        self.buttons = []
        for button_def in button_defs:
            gpio, action = button_def
            self.buttons.append(Button(gpio, ))

    def handler(self, p):
        """ irq handler to set the "clicked" attribute on all the buttons """
        for button in self.buttons:
            if p == button.pin:
                button.clicked = True

    def some_button_clicked(self):
        return self.buttons[0].clicked or self.buttons[1].clicked or self.buttons[2].clicked



class Button:
    """ Class for buttons on footpedal
        Button is defined with a gpio pin to watch and an action to take. """

    def __init__(self, gpio, handler, action):
        self.clicked = False
        self.id = gpio
        self.gpio = gpio
        self.pin = Pin(self.gpio, Pin.IN, Pin.PULL_UP)
        self.pin.irq (trigger = Pin.IRQ_FALLING, handler = handler, hard=True)
        self.action = action

    def check_for_action(self):
        """ call the action func if the button was pressed """
        if self.clicked and self.pin.value() == 0:
            self.action()
            # print('\tfree: {} allocated: {}'.format(gc.mem_free(), gc.mem_alloc()))
