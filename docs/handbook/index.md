# T2 System Development Environment

## Creating custom Linux solutions

## (Compiled from r386:388M)

### René Rebe

Copyright © 2003, 2024 René Rebe

This work is licensed under the Open
Publication License, v1.0, including license option B:
Distribution of the work or derivative of the work in any standard
(paper) book form for commercial purposes is prohibited unless
prior permission is obtained from the copyright holder. The latest
version of the Open Publication License is presently available at
<http://www.opencontent.org/openpub/>.

(TBA)

---

**Table of Contents**

[Preface](t2.preface.md)
:   [Foreword](t2.preface.intro.md)

    [Audience](t2.preface.audience.md)

    [How to Read this Book](t2.preface.howread.md)

    [Conventions Used in This Book](t2.preface.conventions.md)
    :   [Typographic Conventions](t2.preface.conventions.md#t2.preface.conventions.typo)

        [Icons](t2.preface.conventions.md#t2.preface.conventions.icons)

    [Organization of This Book](t2.preface.organization.md)

    [This Book is Free](t2.preface.free.md)

    [Acknowledgments](t2.preface.acks.md)
    :   [From René Rebe](t2.preface.acks.md#t2.preface.acks.rene)

[1. Introduction](t2.intro.md)
:   [Different as SDE](t2.intro.different.sde.md)

    [Different as Distribution](t2.intro.different.distribution.md)

    [Community](t2.intro.community.md)

[2. Basic Concepts](t2.basics.md)
:   [T2 Architecture](t2.basics.architecture.md)

    [Stable branches versus trunk](t2.basics.stable.versus.trunk.md)

[3. Hardware and Kernel Support](t2.support.md)
:   [Linux](t2.support.linux.md)

    [uClinux](t2.support.uclinux.md)

    [Minix](t2.support.minix.md)

    [Other Operating Systems](t2.support.others.md)

[4. Building T2](t2.build.md)
:   [Downloading the T2 Source Code](t2.build.download.md)

    [Using the Scripts](t2.build.scripts.md)

    [Updating the T2 Source Tree](t2.build.updating.md)
    :   [Switching to Another Tree or Version](t2.build.updating.md#t2.build.switch)

    [Building the Target](t2.build.target.md)
    :   [Preparing the Build System](t2.build.target.md#t2.build.target.prepare)

        [Configuring the T2 Build](t2.build.target.md#t2.build.config)

        [Downloading the Package Sources](t2.build.target.md#t2.build.download2)

        [Mirrors](t2.build.target.md#t2.download.mirrors)
        :   [Missing Files?](t2.build.target.md#t2.download.missing-files)

            [Fixing URLs](t2.build.target.md#t2.download.urlfix)

            [Checksum](t2.build.target.md#t2.download.checksum)

        [Download Tips](t2.build.target.md#t2.download.tips)
        :   [Unknown Files](t2.build.target.md#t2.download.unknown)

        [The Actual Compilation Phase](t2.build.target.md#t2.build.compilation)

        [Build Errors](t2.build.target.md#t2.build.errors)

        [Cleanup](t2.build.target.md#t2.build.cleanup)

        [Build Summary](t2.build.target.md#t2.build.summary)

    [Creating an ISO Image (for CD-ROM Installation)](t2.build.iso.md)

    [Building More Than One Target](t2.build.target.multiple.md)

    [Building a Single Package](t2.build.package.single.md)

    [Troubleshooting](t2.build.troubleshooting.md)
    :   [chroot: cannot run command `bin/bash'](t2.build.troubleshooting.md#t2.build.troubleshooting.chroot)

        [Found shared files with other packages:](t2.build.troubleshooting.md#t2.build.troubleshooting.shared-files)

        [Command Not Found](t2.build.troubleshooting.md#t2.build.troubleshooting.command-not-found)

        [mount: you must specify the filesystem type](t2.build.troubleshooting.md#t2.build.troubleshooting.bind-mount)

        [Free Disk Space](t2.build.troubleshooting.md#t2.build.troubleshooting.free-space)

        [Building On a non-T2 Systems](t2.build.troubleshooting.md#t2.build.troubleshooting.non-t2)

        [Bootfloppy Images](t2.build.troubleshooting.md#t2.build.troubleshooting.floppy)

        [Building a Required Package Manually](t2.build.troubleshooting.md#t2.build.package.manual)

        [Fixing Broken Packages](t2.build.troubleshooting.md#t2.build.package.fix)

    [Tips](t2.build.tips.md)
    :   [Build a Standard Edition First](t2.build.tips.md#t2.build.standard-first)

        [Watch Progress](t2.build.tips.md#t2.build.watch)

        [Cluster Build - the Build Speedup](t2.build.tips.md#t2.build.cluster)

        [Set the 'nice' Level](t2.build.tips.md#t2.build.nice-level)

[5. Inside T2](t2.inside.md)
:   [A Package](t2.package.md)

    [Description File (.desc)](t2.package.desc.md)
    :   [The File's Copyright](t2.package.desc.md#t2.package.desc.copyright)

        [The End-Uer Information](t2.package.desc.md#t2.package.desc.info)

        [Who is Responsible?](t2.package.desc.md#t2.package.desc.responsible)

        [The Version, State and Other Build Details](t2.package.desc.md#t2.package.desc.version)

        [Other Tunable Details](t2.package.desc.md#t2.package.desc.other)

        [Where Does the Package Source Come From?](t2.package.desc.md#t2.package.desc.download)

    [Configuration File (.conf)](t2.package.conf.md)

    [Patch Files (.patch)](t2.package.patch.md)

    [Cache File (.cache)](t2.package.cache.md)

    [Package Creation in Practice](t2.package.creation.md)

    [Preparing](t2.package.desc.preparing.md)

    [Custom Code](t2.package.code.md)

    [Testing](t2.package.testing.md)

    [Getting New Packages Into T2](t2.package.diff.md)

    [Compiler Optimisations](t2.optimizations.md)

    [The Automated Package Build](t2.build-auto.md)
    :   [Build Stages](t2.build-auto.md#t2.build-stages)

        [Build Priority](t2.build-auto.md#t2.build-priority)

        [Supported Build Styles](t2.build-auto.md#t2.build-styles)

    [Working with Variables](t2.variable.work-with.md)
    :   [Functions for Variable Modifications](t2.variable.work-with.md#t2.variable.functions)

    [Build System Hooks](t2.hooks.md)
    :   [Available Hooks](t2.hooks.md#t2.hooks.list)

        [Working with Hooks](t2.hooks.md#t2.hooks.work-with)

        [Filling Hooks](t2.hooks.md#t2.hooks.filling)

        [Evaluating Hooks](t2.hooks.md#t2.hooks.eval)

    [Command Wrapper](t2.wrapper.md)
    :   [Available Wrappers](t2.wrapper.md#t2.wrapper.list)

        [Wrapper Configuration](t2.wrapper.md#t2.wrapper.config)

        [Environment Variables](t2.wrapper.md#t2.variable.environment)

    [Hacking with Bash](t2.bash.hacking.md)

    [Bash Version](t2.bash.version.md)

    [General](t2.bash.general.md)

    [Introduction](t2.bash.intro.md)

    [How to Watch the Value of a Variable While Running a Script](t2.bash.watch.md)

    [How to Interrupt Scripts Based on Conditions](t2.bash.breakpoint.md)

    [Exceptions](t2.bash.exceptions.md)

    [How to Skip Part of a Script While Testing](t2.bash.skip.md)

    [Convenient Variables](t2.bash.variables.md)

[6. T2 Target Development](t2.target.md)
:   [A New Target From Scratch](t2.target.from-scratch.md)

    [Per Package Modifications](t2.target.modifications.md)

    [Root Filesystem Overlay](t2.target.overlay.md)

[7. Installation](t2.install.md)
:   [Optical Media (CD-ROM, DVD)](t2.install.optical.md)

    [Network](t2.install.network.md)

    [Floppy](t2.install.floppy.md)
    :   [Standard Boot/Root Floppies](t2.install.floppy.md#t2.install.floppy.standard)

        [Create Boot/Root Floppies](t2.install.floppy.md#t2.install.floppy.boot-root)

        [Create a Single Boot/Root Floppy](t2.install.floppy.md#t2.install.floppy.create)

    [Hard Disk](t2.install.hd.md)

    [Classic, Textual Install](t2.install.classic.md)
    :   [Preparing for an Installation](t2.install.classic.md#t2.instsall.classic.prepare)

        [CD-ROM Booting on x86](t2.install.classic.md#t2.install.classic.x86)

        [CD-ROM Booting on PowerPC](t2.install.classic.md#t2.install.classic.ppc)

        [CD-ROM Booting on SPARC](t2.install.classic.md#t2.install.classic.sparc)

        [Bootable Floppies](t2.install.classic.md#t2.install.floppy.bootable)

        [Boot (First Stage)](t2.install.classic.md#t2.install.stage1)

        [Installation (Second Stage)](t2.install.classic.md#t2.install.stage2)

        [Partitioning the Hard-Drives](t2.install.classic.md#t2.install.classic.partition)

        [Installation Source](t2.install.classic.md#t2.install.classic.source)

        [Post Installation](t2.install.classic.md#t2.install.classic.post-install)

    [Troubleshooting](t2.install.trouble.md)
    :   [Shared Libraries Error](t2.install.trouble.md#t2.install.trouble.so)

        [LILO](t2.install.trouble.md#t2.install.trouble.lilo)

        [Out of Disk Space](t2.install.trouble.md#t2.install.trouble.out-of-space)

        [X Fontconfig Does Not Start](t2.install.trouble.md#t2.install.trouble.fontconfig)

        [X Has No Window Manager](t2.install.trouble.md#t2.install.trouble.window-manager)

    [Exceptional Installation Methods (for Expert Use)](t2.install.exceptional.md)
    :   [Extracting the Boot-Disks to a Hard-Disk](t2.install.exceptional.md#t2.install.extracting)

        [Direct Installation](t2.install.exceptional.md#t2.install.direct)

        [1:1 Copy Using DD](t2.install.exceptional.md#t2.install.1:1.dd)

        [1:1 Copy Using Tar](t2.install.exceptional.md#t2.install.1:1.tar)

        [1:1 Copy Using Rsync](t2.install.exceptional.md#t2.install.1:1.rsync)

        [Making it bootable](t2.install.exceptional.md#t2.install.bootable)

    [Package management](t2.package.management.md)
    :   [Package meta-data](t2.package.management.md#t2.package.management.meta-data)

        [Installing or Updating a Package From Source](t2.package.management.md#t2.package.management.source)

        [Installing or Updating a Binary Package](t2.package.management.md#t2.package.management.mine)

        [Removing a Package](t2.package.management.md#t2.package.management.remove)

        [Consistency Checking of an Installed Package](t2.package.management.md#t2.package.management.check)

[8. Configuration](t2.config.md)
:   [Boot Loader](t2.config.boot.md)

    [LILO](t2.config.boot.lilo.md)
    :   [Clean Install](t2.config.boot.lilo.md#t2.config.boot.lilo.install)

        [Configuration Example for Manual Installation](t2.config.boot.lilo.md#t2.config.boot.lilo.examples)

    [GRUB](t2.config.boot.grub.md)
    :   [Clean Install](t2.config.boot.grub.md#t2.config.boot.grub.install)

        [Configuration Example for Manual Installation](t2.config.boot.grub.md#t2.config.boot.grub.examples)

        [Creating a GRUB Floppy Disk](t2.config.boot.grub.md#t2.config.boot.grub.floppy)

        [Installing GRUB from a floppy disk](t2.config.boot.grub.md#t2.config.boot.grub.floppy.install)

    [Yaboot](t2.config.boot.yaboot.md)
    :   [Configuration Example for Manual Installation](t2.config.boot.yaboot.md#t2.config.boot.yaboot.examples)

    [SILO](t2.config.boot.silo.md)
    :   [Clean Install](t2.config.boot.silo.md#t2.config.boot.silo.install)

        [Configuration Example for Manual Installation](t2.config.boot.silo.md#t2.config.boot.silo.examples)

    [ABoot](t2.config.boot.aboot.md)
    :   [Configuration Example for Manual Installation](t2.config.boot.aboot.md#t2.config.boot.aboot.examples)

    [I have no root and I want to scream](t2.config.no-root.md)

    [Linux Kernel](t2.config.kernel.md)
    :   [Configuration](t2.config.kernel.md#t2.config.kernel.config)

    [Managing Filesystems and Files](t2.config.fs.md)
    :   [Filesystems](t2.config.fs.md#t2.config.fs.mount)

        [Permissions, Users and Groups](t2.config.fs.md#t2.config.perm)

        [Why Should a User Bother?](t2.config.fs.md#t2.config.perm.bother)

    [U/dev](t2.config.udev.md)
    :   [Configuration](t2.config.udev.md#t2.config.udev.rules)

        [Permission Configuration](t2.config.udev.md#t2.config.udev.perm)

    [Hotplug Hardware Configuration](t2.config.hotplug.md)
    :   [Configuration Files](t2.config.hotplug.md#t2.config.hotplug.config)

    [Initrd](t2.config.initrd.md)
    :   [Configuration and Regeneration](t2.config.initrd.md#t2.config.initrd.config)

    [Network Configuration](t2.config.netconf.md)
    :   [Configuration File](t2.config.netconf.md#t2.config.netconf.file)

        [Keywords Recognized by the Basic Module](t2.config.netconf.md#t2.config.netconf.basic)

        [Keywords Recognized by the DHCP Module](t2.config.netconf.md#t2.config.netconf.dhcp)

        [Keywords Recognized by the DNS Module](t2.config.netconf.md#t2.config.netconf.dns)

        [Keywords Recognized by the Iproute2 Module](t2.config.netconf.md#t2.config.netconf.iproute)

        [Keywords Recognized by the bridge-utils Module](t2.config.netconf.md#t2.config.netconf.bridge)

        [Keywords Recognized by the Wireless-tools Module](t2.config.netconf.md#t2.config.netconf.wireless)

        [Keywords Recognized by the Iptables Module](t2.config.netconf.md#t2.conf.netconf.iptables)

        [Keywords Recognized by the PPP Module](t2.config.netconf.md#t2.config.netconf.ppp)

        [Profiles](t2.config.netconf.md#t2.config.netconf.profiles)

        [Configuration Examples](t2.config.netconf.md#t2.config.netconf.examples)
        :   [Defining Wwo Interfaces and Enabling Forwarding](t2.config.netconf.md#t2.config.netconf.examples.basic)

            [DHCP and Basic Firewalling](t2.config.netconf.md#t2.config.netconf.examples.firewall)

            [Introducing Profiles](t2.config.netconf.md#t2.config.netconf.examples.profiles)

            [DSL or Cable PPPoE Setups](t2.config.netconf.md#t2.config.netconf.examples.pppoe)

        [Command-line Tools](t2.config.netconf.md#t2.config.netconf.cmdline)

        [Tricking With Pseudo Interfaces](t2.config.netconf.md#t2.config.netconf.tricks)

        [Compatibility](t2.config.netconf.md#t2.config.netconf.compat)

    [NFS (Network File System)](t2.config.nfs.md)
    :   [Mounting a NFS Export](t2.config.nfs.md#t2.config.nfs.mounting)

        [CD-Writing](t2.config.nfs.md#t2.config.cd-writing)
        :   [Which Driver to Use?](t2.config.nfs.md#t2.config.cd-writing.driver)

        [How to Burn a Waw ISO 9660 Image?](t2.config.nfs.md#t2.config.cd-writing.iso9660)

    [CFEngine - a Configuration Engine](t2.cfengine.md)
    :   [Install](t2.cfengine.md#t2.config.cfengine.install)

        [Run](t2.cfengine.md#t2.config.cfengine.run)

        [Cron](t2.cfengine.md#t2.config.cfengine.cron)

[A. Partitioning Examples](t2.partition.md)
:   [DOS Type Partition Table](t2.partition.dos.md)

    [Apple Partition Map](t2.partition.apple.md)
    :   [Example Session With mac-fdisk](t2.partition.apple.md#t2.partition.apple.mac-fdisk)

[B. Serial Console](t2.serial.console.md)
:   [Inittab](t2.serial.console.inittab.md)

    [Lilo](t2.serial.lilo.md)

    [Grub](t2.serial.grub.md)

    [Aboot, Silo and Yaboot](t2.serial.console.others.md)

    [Connect](t2.serial.console.connect.md)

[C. Copyright](t2.copyright.md)

[Index](t2.index.md)

**List of Figures**

2.1. [T2 basic overview](t2.basics.architecture.md#t2.basic.overview)

4.1. [T2 config screenshot](t2.build.target.md#t2.build.config.screenshow)

**List of Tables**

1.1. [T2 SDE, OpenEmbedded (Yocto) and Gentoo compared](t2.intro.different.distribution.md#t2.intro.different.distribution.tbl-1)

5.1. [T2 .desc Tags](t2.package.desc.md#t2.desc.tags.tbl-1)
