class Config:
    def __init__(self, activity_sec: int, cooldown_sec: int):
        self.activity = activity_sec
        self.cooldown = cooldown_sec

    def __str__(self):
        return "{}:{}".format(self.activity, self.cooldown)

    def for_display(self):
        a = int(self.activity / 60)
        c = int(self.cooldown / 60)
        return (a * 100) + c


class Display:
    @classmethod
    def sec2minsec(cls, sec):
        """ given a number of seconds, convert to minutes and seconds """
        m = int(sec / 60)
        s = (sec - (m * 60)) % 60
        return (m * 100) + s

    def show_num(self, num):
        """ show integer.  no colon """
        assert len(str(num)) == 4
        print(num)

    def show_clock(self, min_sec):
        pass
        


if __name__ == "__main__":
    config = Config(180, 60)
    display = Display()
    display.show_num(config.for_display())
