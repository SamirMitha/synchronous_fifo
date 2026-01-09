
SIM ?= verilator
TOPLEVEL_LANG ?= verilog

VERILOG_SOURCES += $(PWD)/fifo.v
TOPLEVEL = fifo
MODULE = tb.tests

# Enable Waveform generation
EXTRA_ARGS += --trace --trace-structs

include $(shell cocotb-config --makefiles)/Makefile.sim

.PHONY: test_all
test_all:
	$(MAKE) sim MODULE=tb.test_fifo
	mv dump.vcd sim_build/FIFOTest.vcd
	$(MAKE) sim MODULE=tb.test_fill
	mv dump.vcd sim_build/FillEmptyTest.vcd
	$(MAKE) sim MODULE=tb.test_throughput
	mv dump.vcd sim_build/FullThroughputTest.vcd
