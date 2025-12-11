SUMMARY = "Prototype 'bin' package manager"
LICENSE = "CLOSED"

SRC_URI = "file://bin file://LICENSE"

S = "${WORKDIR}"

do_install() {
    install -d ${D}${bindir}
    install -m 0755 ${WORKDIR}/bin ${D}${bindir}/bin
}

FILES_${PN} = "${bindir}/bin"
