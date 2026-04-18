from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.packet import ethernet, arp, ipv4
import time

log = core.getLogger()

class HostDiscovery(object):
    def __init__(self):
        core.openflow.addListeners(self)

        self.hosts = {}          # MAC -> info
        self.mac_to_port = {}    # switch -> MAC -> port

    def _handle_ConnectionUp(self, event):
        log.info("Switch %s connected", event.dpid)
        self.mac_to_port[event.dpid] = {}

    def _handle_PacketIn(self, event):
        packet = event.parsed
        if not packet.parsed:
            return

        src = str(packet.src)
        dst = str(packet.dst)
        dpid = event.dpid
        port = event.port

        ip_addr = None

        # -------- IP DETECTION --------
        if packet.type == ethernet.ARP_TYPE:
            ip_addr = packet.payload.protosrc
        elif packet.type == ethernet.IP_TYPE:
            ip_addr = packet.payload.srcip

        # -------- HOST DISCOVERY --------
        if src not in self.hosts:
            self.hosts[src] = {
                "ip": ip_addr,
                "switch": dpid,
                "port": port,
                "time": time.time()
            }
            log.info("NEW HOST → MAC=%s IP=%s Switch=%s Port=%s",
                     src, ip_addr, dpid, port)

        else:
            self.hosts[src]["ip"] = ip_addr
            self.hosts[src]["switch"] = dpid
            self.hosts[src]["port"] = port

        # -------- LEARNING SWITCH --------
        self.mac_to_port[dpid][src] = port

        if dst in self.mac_to_port[dpid]:
            out_port = self.mac_to_port[dpid][dst]
        else:
            out_port = of.OFPP_FLOOD

        # -------- FLOW RULE --------
        if out_port != of.OFPP_FLOOD:
            msg = of.ofp_flow_mod()
            msg.match.dl_src = packet.src
            msg.match.dl_dst = packet.dst
            msg.actions.append(of.ofp_action_output(port=out_port))
            event.connection.send(msg)

        # -------- SEND PACKET --------
        msg = of.ofp_packet_out()
        msg.data = event.ofp
        msg.actions.append(of.ofp_action_output(port=out_port))
        msg.in_port = port
        event.connection.send(msg)


def launch():
    core.registerNew(HostDiscovery)
