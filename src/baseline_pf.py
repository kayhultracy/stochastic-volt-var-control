import pandapower as pp
import pandapower.networks as pn

net = pn.case33bw()
pp.runpp(net)

vm = net.res_bus.vm_pu
print(f"Buses: {len(net.bus)} | Lines: {len(net.line)}")
print(f"Min voltage: {vm.min():.4f} pu (bus {vm.idxmin()})")
print(f"Max voltage: {vm.max():.4f} pu (bus {vm.idxmax()})")
print(f"Total losses: {net.res_line.pl_mw.sum():.4f} MW")
