
from pyuvm import *
from tb.driver import FIFODriver
from tb.monitor import FIFOMonitor
from tb.scoreboard import FIFOScoreboard

class FIFOEnv(uvm_env):
    def build_phase(self):
        self.sequencer = uvm_sequencer.create("sequencer", self)
        self.driver = FIFODriver.create("driver", self)
        self.monitor = FIFOMonitor.create("monitor", self)
        self.scoreboard = FIFOScoreboard.create("scoreboard", self)

    def connect_phase(self):
        self.driver.seq_item_port.connect(self.sequencer.seq_item_export)
        self.monitor.ap.connect(self.scoreboard.analysis_export)
