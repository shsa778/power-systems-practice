# read file
with open("../matpower/data/case14.m", "r") as f:
    lines = f.readlines()

print(lines[:50])

#############
#   BUSES   #
#############
# isolate bus table
bus_start = None
bus_end = None

for i, line in enumerate(lines):
    if "mpc.bus = [" in line:
        bus_start = i
    if bus_start and "]" in line:
        bus_end = i
        break

print(bus_start, bus_end)

# extract raw table
bus_data = lines[bus_start+1:bus_end]

clean_rows = []
for row in bus_data:
    row = row.strip()
    if row and not row.startswith("%"):
        clean_rows.append(row)

print(clean_rows[:5])

# convert to pandas
import pandas as pd

data = [list(map(float, row.split())) for row in clean_rows]

columns = [
    "bus_i","type","Pd","Qd","Gs","Bs","area",
    "Vm","Va","baseKV","zone","Vmax","Vmin"
]

bus_df = pd.DataFrame(data, columns=columns)

print(bus_df.head())


#############
#    GEN    #
#############
gen_start = None
gen_end = None

for i, line in enumerate(lines):
    if "mpc.gen = [" in line:
        gen_start = i
    if gen_start and "]" in line:
        gen_end = i
        break

print(gen_start, gen_end)

# extract raw table
gen_data = lines[gen_start+1:gen_end]

clean_gen_rows = []
for row in gen_data:
    row = row.strip()
    if row and not row.startswith("%"):
        clean_gen_rows.append(row)

print(clean_rows[:5])

# convert to pandas
gen_data = [list(map(float, row.split())) for row in clean_gen_rows]

columns = ['bus','Pg','Qg',	'Qmax',	'Qmin',	'Vg',
    'mBase','status','Pmax','Pmin', 'Pc1',	'Pc2'	
    'Qc1min',	'Qc1max', 'Qc2min',	'Qc2max','ramp_agc',
    'ramp_10','ramp_30','ramp_q','apf'
]

gen_df = pd.DataFrame(gen_data, columns=columns)

print(gen_df.head())