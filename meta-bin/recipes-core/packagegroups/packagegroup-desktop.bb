SUMMARY = "Minimal desktop packagegroup for prototype"
LICENSE = "CLOSED"

inherit packagegroup

RDEPENDS_${PN} = "lightdm xorg xinit xfce4 network-manager"