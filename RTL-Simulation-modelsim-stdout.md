Output micro-BESM simulation on Altera Modelsim.
See [RTL-Simulation] for details.
```
$ cd micro-besm/tests/cpu/modelsim
$ make
[ -d word ] || /opt/Altera/16.0/modelsim_ase/linuxaloem/vlib work
/opt/Altera/16.0/modelsim_ase/linuxaloem/vlog -sv -nologo ../../../rtl/cpu.sv ../../../rtl/datapath.sv ../../../rtl/extbus.sv ../../../rtl/am2901.sv ../../../rtl/am2902.sv ../../../rtl/am2904.sv ../../../rtl/am2910.sv ../../../rtl/k1802bb1.sv ../../../rtl/decoder.sv ../../../rtl/arbiter.sv ../../../rtl/shifter.sv ../../../rtl/clz.sv ../../../rtl/i8253.sv ../../../rtl/tmemory.sv ../../../rtl/tracer.sv ../test_cpu.sv
Start time: 21:57:53 on Nov 20,2016
vlog -sv -nologo ../../../rtl/cpu.sv ../../../rtl/datapath.sv ../../../rtl/extbus.sv ../../../rtl/am2901.sv ../../../rtl/am2902.sv ../../../rtl/am2904.sv ../../../rtl/am2910.sv ../../../rtl/k1802bb1.sv ../../../rtl/decoder.sv ../../../rtl/arbiter.sv ../../../rtl/shifter.sv ../../../rtl/clz.sv ../../../rtl/i8253.sv ../../../rtl/tmemory.sv ../../../rtl/tracer.sv ../test_cpu.sv
-- Compiling module cpu
-- Compiling module datapath
-- Compiling module extbus
-- Compiling module am2901
-- Compiling module am2902
-- Compiling module am2904
-- Compiling module am2910
-- Compiling module k1802bb1
-- Compiling module decoder
-- Compiling module arbiter
-- Compiling module shifter
-- Compiling module clz
-- Compiling module i8253
-- Compiling module i8253_counter
-- Compiling module i8253_read
-- Compiling module tmemory
-- Compiling module tracer
-- Compiling module testbench

Top level modules:
	testbench
End time: 21:57:53 on Nov 20,2016, Elapsed time: 0:00:00
Errors: 0, Warnings: 0
$ make run
/opt/Altera/16.0/modelsim_ase/linuxaloem/vsim -c -l run.log -do 'run 1ms;quit' testbench +hex=../test.hex +limit=40000		 +trace=1
Reading pref.tcl

# 10.4d

# vsim -c -l run.log -do "run 1ms;quit" testbench "+hex=../test.hex" "+limit=40000" "+trace=1"
# Start time: 21:57:54 on Nov 20,2016
# Loading sv_std.std
# Loading work.testbench
# Loading work.cpu
# Loading work.am2910
# Loading work.i8253
# Loading work.i8253_counter
# Loading work.i8253_read
# Loading work.datapath
# Loading work.am2901
# Loading work.am2902
# Loading work.am2904
# Loading work.shifter
# Loading work.clz
# Loading work.extbus
# Loading work.k1802bb1
# Loading work.arbiter
# Loading work.decoder
# Loading work.tracer
# Loading work.tmemory
# run 1ms
#
# --------------------------------
# Load 2 words from ../test.hex.
# Generate trace file output.trace
# (33028) Unknown state: cpu.opcode=xxxxxxxxxxxxxxxxxxxxxxxxxxxx
#
# ----- Fatal Error! -----
# ** Note: $finish    : ../../../rtl/tracer.sv(141)
#    Time: 33029 ns  Iteration: 1  Instance: /testbench/tr
# End time: 21:57:55 on Nov 20,2016, Elapsed time: 0:00:01
# Errors: 0, Warnings: 0
```
