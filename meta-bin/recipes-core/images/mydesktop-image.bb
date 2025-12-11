DESCRIPTION = "Prototype desktop image with 'bin' package manager"
LICENSE = "CLOSED"

inherit core-image

IMAGE_INSTALL += "bin packagegroup-core-ssh-dropbear packagegroup-desktop bin-repo"

# Small desktop additions; in a real image add X/wayland/desktop packages
EXTRA_IMAGE_FEATURES += "splash network-manager"

IMAGE_FSTYPES += "iso"

# Install a small installer helper into the image
ROOTFS_POSTPROCESS_COMMAND += "add_installer;"

add_installer() {
    install -d ${IMAGE_ROOTFS}/usr/local/bin
    install -m 0755 ${THISDIR}/files/installer.sh ${IMAGE_ROOTFS}/usr/local/bin/installer.sh
}

