import pandapower as pp
import pandapower.networks as pn

net = pn.case33bw()
pp.runpp(net, numba=False)

vm = net.res_bus.vm_pu
print(f"Buses: {len(net.bus)} | Lines: {len(net.line)}")
print(f"Min voltage: {vm.min():.4f} pu (bus {vm.idxmin()})")
print(f"Max voltage: {vm.max():.4f} pu (bus {vm.idxmax()})")
print(f"Total losses: {net.res_line.pl_mw.sum():.4f} MW")

net.res_bus[["vm_pu", "va_degree"]].to_csv("results/baseline_bus.csv")
net.res_line[["pl_mw", "ql_mvar", "loading_percent"]].to_csv("results/baseline_line.csv")
