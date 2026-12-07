# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Ruoqing He <heruoqing@iscas.ac.cn>
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global micro_http_commit 7975fe0e59000e8c41cb1d58fbd39ffa102e5b27

Name:           cloud-hypervisor
Version:        55.0
Release:        %autorelease
Summary:        Cloud Hypervisor is a Virtual Machine Monitor (VMM) that runs on top of KVM
License:        Apache-2.0 OR BSD-3-Clause
URL:            https://github.com/cloud-hypervisor/cloud-hypervisor
#!RemoteAsset:  sha256:8fa9d34b127c3cad84732a2d13c9117a6abdf4f7bdc9bd7a800efd9a418d6a22
Source0:        https://github.com/cloud-hypervisor/cloud-hypervisor/archive/v%{version}/%{name}-%{version}.tar.gz
#!RemoteAsset:  sha256:4daf05d0fff9f21c976db907a4cea4c4a4adda3f933d3a6a1840013c40c1eeb4
Source1:        https://github.com/firecracker-microvm/micro-http/archive/%{micro_http_commit}/micro-http-%{micro_http_commit}.tar.gz
BuildSystem:    rust

# Redirect micro_http to the packaged local source for reproducible offline builds.
Patch2000:      2000-fix-git-dep.patch

BuildRequires:  rust-rpm-macros
BuildRequires:  rust
BuildRequires:  gcc
BuildRequires:  glibc-devel
BuildRequires:  binutils
BuildRequires:  pkgconfig(openssl)
BuildRequires:  crate(acpi-tables-0.2/default) >= 0.2.1
BuildRequires:  crate(anyhow-1) >= 1.0.102
BuildRequires:  crate(anyhow-1/std) >= 1.0.102
BuildRequires:  crate(arc-swap-1/default) >= 1.9.1
BuildRequires:  crate(async-channel-2/default) >= 2.5.0
BuildRequires:  crate(base64-0.23) >= 0.23.0
BuildRequires:  crate(base64-0.23/alloc) >= 0.23.0
BuildRequires:  crate(bitfield-struct-0.13/default) >= 0.13.0
BuildRequires:  crate(bitflags-2/default) >= 2.11.1
BuildRequires:  crate(blocking-1/default) >= 1.6.2
BuildRequires:  crate(cfg-if-1/default) >= 1.0.4
BuildRequires:  crate(clap-4) >= 4.6.1
BuildRequires:  crate(clap-4/color) >= 4.6.1
BuildRequires:  crate(clap-4/derive) >= 4.6.1
BuildRequires:  crate(clap-4/error-context) >= 4.6.1
BuildRequires:  crate(clap-4/help) >= 4.6.1
BuildRequires:  crate(clap-4/std) >= 4.6.1
BuildRequires:  crate(clap-4/string) >= 4.6.1
BuildRequires:  crate(clap-4/suggestions) >= 4.6.1
BuildRequires:  crate(clap-4/usage) >= 4.6.1
BuildRequires:  crate(clap-4/wrap-help) >= 4.6.1
BuildRequires:  crate(concat-idents-1/default) >= 1.1.5
BuildRequires:  crate(crc-any-3) >= 3.0.0
BuildRequires:  crate(crc-any-3/std) >= 3.0.0
BuildRequires:  crate(dhat-0.3/default) >= 0.3.3
BuildRequires:  crate(dirs-7/default) >= 7.0.0
BuildRequires:  crate(env-logger-0.11) >= 0.11.10
BuildRequires:  crate(env-logger-0.11/auto-color) >= 0.11.10
BuildRequires:  crate(env-logger-0.11/humantime) >= 0.11.10
BuildRequires:  crate(epoll-4/default) >= 4.4.0
BuildRequires:  crate(fdt-0.1/default) >= 0.1.5
BuildRequires:  crate(flate2-1) >= 1.1.0
BuildRequires:  crate(flate2-1/rust-backend) >= 1.1.0
BuildRequires:  crate(futures-lite-2/default) >= 2.6.1
BuildRequires:  crate(gdbstub-0.7) >= 0.7.10
BuildRequires:  crate(gdbstub-0.7/std) >= 0.7.10
BuildRequires:  crate(gdbstub-arch-0.3/default) >= 0.3.3
BuildRequires:  crate(getrandom-0.4/default) >= 0.4.3
BuildRequires:  crate(getrandom-0.4/std) >= 0.4.3
BuildRequires:  crate(hex-0.4) >= 0.4.3
BuildRequires:  crate(hex-0.4/std) >= 0.4.3
BuildRequires:  crate(iced-x86-1) >= 1.21.0
BuildRequires:  crate(iced-x86-1/decoder) >= 1.21.0
BuildRequires:  crate(iced-x86-1/instr-info) >= 1.21.0
BuildRequires:  crate(iced-x86-1/no-d3now) >= 1.21.0
BuildRequires:  crate(iced-x86-1/no-evex) >= 1.21.0
BuildRequires:  crate(iced-x86-1/no-vex) >= 1.21.0
BuildRequires:  crate(iced-x86-1/no-xop) >= 1.21.0
BuildRequires:  crate(iced-x86-1/op-code-info) >= 1.21.0
BuildRequires:  crate(iced-x86-1/std) >= 1.21.0
BuildRequires:  crate(igvm-0.5/default) >= 0.5.0
BuildRequires:  crate(igvm-defs-0.5/default) >= 0.5.0
BuildRequires:  crate(io-uring-0.7/default) >= 0.7.12
BuildRequires:  crate(iommufd-bindings-0.2/default) >= 0.2.0
BuildRequires:  crate(iommufd-ioctls-0.4/default) >= 0.4.0
BuildRequires:  crate(jiff-0.2) >= 0.2.0
BuildRequires:  crate(jiff-0.2/std) >= 0.2.0
BuildRequires:  crate(jiff-0.2/tz-system) >= 0.2.0
BuildRequires:  crate(jiff-0.2/tzdb-zoneinfo) >= 0.2.0
BuildRequires:  crate(kvm-bindings-0.14/default) >= 0.14.2
BuildRequires:  crate(kvm-bindings-0.14/serde) >= 0.14.2
BuildRequires:  crate(kvm-ioctls-0.25/default) >= 0.25.1
BuildRequires:  crate(landlock-0.4/default) >= 0.4.5
BuildRequires:  crate(libc-0.2/default) >= 0.2.186
BuildRequires:  crate(linux-loader-0.14) >= 0.14.0
BuildRequires:  crate(linux-loader-0.14/bzimage) >= 0.14.0
BuildRequires:  crate(linux-loader-0.14/elf) >= 0.14.0
BuildRequires:  crate(linux-loader-0.14/pe) >= 0.14.0
BuildRequires:  crate(log-0.4/default) >= 0.4.30
BuildRequires:  crate(log-0.4/std) >= 0.4.30
BuildRequires:  crate(mshv-bindings-0.7/default) >= 0.7.1
BuildRequires:  crate(mshv-bindings-0.7/fam-wrappers) >= 0.7.1
BuildRequires:  crate(mshv-bindings-0.7/with-serde) >= 0.7.1
BuildRequires:  crate(mshv-ioctls-0.7/default) >= 0.7.1
BuildRequires:  crate(pnet-0.35) >= 0.35.0
BuildRequires:  crate(pnet-datalink-0.35/default) >= 0.35.0
BuildRequires:  crate(proptest-1) >= 1.0.0
BuildRequires:  crate(proptest-1/std) >= 1.0.0
BuildRequires:  crate(rand-0.10/default) >= 0.10.1
BuildRequires:  crate(range-map-vec-0.2/default) >= 0.2.0
BuildRequires:  crate(regex-1/default) >= 1.13.1
BuildRequires:  crate(rustls-0.23) >= 0.23.46
BuildRequires:  crate(rustls-0.23/logging) >= 0.23.46
BuildRequires:  crate(rustls-0.23/ring) >= 0.23.46
BuildRequires:  crate(rustls-0.23/std) >= 0.23.46
BuildRequires:  crate(seccompiler-0.5/default) >= 0.5.0
BuildRequires:  crate(serde-1) >= 1.0.228
BuildRequires:  crate(serde-1/derive) >= 1.0.228
BuildRequires:  crate(serde-1/rc) >= 1.0.228
BuildRequires:  crate(serde-1/std) >= 1.0.228
BuildRequires:  crate(serde-json-1/default) >= 1.0.150
BuildRequires:  crate(serde-with-3) >= 3.19.0
BuildRequires:  crate(serde-with-3/macros) >= 3.19.0
BuildRequires:  crate(sha2-0.11) >= 0.11.0
BuildRequires:  crate(signal-hook-0.4) >= 0.4.4
BuildRequires:  crate(signal-hook-0.4/iterator) >= 0.4.4
BuildRequires:  crate(smallvec-1/default) >= 1.15.1
BuildRequires:  crate(socket2-0.6/all) >= 0.6.5
BuildRequires:  crate(socket2-0.6/default) >= 0.6.5
BuildRequires:  crate(ssh2-0.9/default) >= 0.9.5
BuildRequires:  crate(ssh2-0.9/vendored-openssl) >= 0.9.5
BuildRequires:  crate(tempfile-3/default) >= 3.0.0
BuildRequires:  crate(thiserror-2/default) >= 2.0.18
BuildRequires:  crate(uuid-1) >= 1.23.2
BuildRequires:  crate(uuid-1/v4) >= 1.23.2
BuildRequires:  crate(vfio-bindings-0.7) >= 0.7.0
BuildRequires:  crate(vfio-bindings-0.7/fam-wrappers) >= 0.7.0
BuildRequires:  crate(vfio-ioctls-0.10) >= 0.10.0
BuildRequires:  crate(vfio-ioctls-0.10/kvm) >= 0.10.0
BuildRequires:  crate(vfio-ioctls-0.10/mshv) >= 0.10.0
BuildRequires:  crate(vfio-ioctls-0.10/vfio-cdev) >= 0.10.0
BuildRequires:  crate(vfio-user-0.1) >= 0.1.7
BuildRequires:  crate(vhost-0.18) >= 0.18.1
BuildRequires:  crate(vhost-0.18/postcopy-frontend) >= 0.18.1
BuildRequires:  crate(vhost-0.18/vhost-kern) >= 0.18.1
BuildRequires:  crate(vhost-0.18/vhost-user-backend) >= 0.18.1
BuildRequires:  crate(vhost-0.18/vhost-user-frontend) >= 0.18.1
BuildRequires:  crate(vhost-0.18/vhost-vdpa) >= 0.18.1
BuildRequires:  crate(vhost-user-backend-0.24) >= 0.24.1
BuildRequires:  crate(vhost-user-backend-0.24/postcopy) >= 0.24.1
BuildRequires:  crate(virtio-bindings-0.2/default) >= 0.2.6
BuildRequires:  crate(virtio-queue-0.18/default) >= 0.18.0
BuildRequires:  crate(virtio-queue-0.18/test-utils) >= 0.18.0
BuildRequires:  crate(vm-fdt-0.3) >= 0.3.0
BuildRequires:  crate(vm-fdt-0.3/std) >= 0.3.0
BuildRequires:  crate(vm-memory-0.18) >= 0.18.0
BuildRequires:  crate(vm-memory-0.18/backend-atomic) >= 0.18.0
BuildRequires:  crate(vm-memory-0.18/backend-bitmap) >= 0.18.0
BuildRequires:  crate(vm-memory-0.18/backend-mmap) >= 0.18.0
BuildRequires:  crate(vm-memory-0.18/rawfd) >= 0.18.0
BuildRequires:  crate(vmm-sys-util-0.15/default) >= 0.15.0
BuildRequires:  crate(wait-timeout-0.2/default) >= 0.2.1
BuildRequires:  crate(zbus-5) >= 5.15.0
BuildRequires:  crate(zbus-5/async-io) >= 5.15.0
BuildRequires:  crate(zbus-5/blocking-api) >= 5.15.0
BuildRequires:  crate(zerocopy-0.8) >= 0.8.50
BuildRequires:  crate(zerocopy-0.8/alloc) >= 0.8.50
BuildRequires:  crate(zerocopy-0.8/derive) >= 0.8.50
BuildRequires:  crate(zstd-0.14) >= 0.14.0

Requires:       bash
Requires:       glibc
Requires:       libcap

%ifarch x86_64
%define cargo_pkg_feature_opts --no-default-features --features "mshv,kvm" -p cloud-hypervisor
%endif

%ifarch riscv64
%define cargo_pkg_feature_opts --no-default-features --features "kvm" -p cloud-hypervisor
%endif

%description
Cloud Hypervisor is an open source Virtual Machine Monitor (VMM) that runs on
top of KVM. The project focuses on exclusively running modern, cloud workloads,
on top of a limited set of hardware architectures and platforms. Cloud
workloads refers to those that are usually run by customers inside a cloud
provider. For our purposes this means modern Linux* distributions with most I/O
handled by paravirtualised devices (i.e. virtio), no requirement for legacy
devices and recent CPUs and KVM.

%prep -a
# Extract micro-http git dependency to deps/
mkdir -p deps
tar -xf %{SOURCE1} -C deps/
# git+ archives extract to directory named after repo (no version suffix)
if [ -d deps/micro-http ]; then
  : # already exists
elif [ -d deps/micro-http-* ]; then
  mv deps/micro-http-* deps/micro-http
fi

# Create .cargo-checksum.json for git dependency
echo '{"files":{},"package":null}' > deps/micro-http/.cargo-checksum.json

%rust_setup_registry

%build
rm -rf Cargo.lock
export OPENSSL_NO_VENDOR=1

%buildsystem_rust_build -- %{cargo_pkg_feature_opts}
%buildsystem_rust_build -- --package vhost_user_net
%buildsystem_rust_build -- --package vhost_user_block

%install
install -d %{buildroot}%{_bindir}
install -D -m755  ./target/release/cloud-hypervisor %{buildroot}%{_bindir}
install -D -m755  ./target/release/ch-remote %{buildroot}%{_bindir}
install -d %{buildroot}%{_libdir}
install -d %{buildroot}%{_libdir}/cloud-hypervisor
install -D -m755 target/release/vhost_user_block %{buildroot}%{_libdir}/cloud-hypervisor
install -D -m755 target/release/vhost_user_net %{buildroot}%{_libdir}/cloud-hypervisor

%check
# Upstream VMM tests require a supported hypervisor such as KVM/MSHV,
# which is not available in the OBS build environment.

%files
%license LICENSES/Apache-2.0.txt
%license LICENSES/BSD-3-Clause.txt
%license LICENSES/CC-BY-4.0.txt
%{_bindir}/ch-remote
%caps(cap_net_admin=ep) %{_bindir}/cloud-hypervisor
%dir %{_libdir}/cloud-hypervisor
%{_libdir}/cloud-hypervisor/vhost_user_block
%caps(cap_net_admin=ep) %{_libdir}/cloud-hypervisor/vhost_user_net

%changelog
%autochangelog
