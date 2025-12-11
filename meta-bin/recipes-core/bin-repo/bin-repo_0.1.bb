SUMMARY = "Include an example bin repository into the image"
LICENSE = "CLOSED"

SRC_URI = "file://repo"

S = "${WORKDIR}"

do_install() {
    install -d ${D}/opt/binrepo
    cp -r ${WORKDIR}/repo/* ${D}/opt/binrepo/
}

FILES_${PN} = "/opt/binrepo"
