# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name vhost-user-backend
%global full_version 0.24.1
%global pkgname vhost-user-backend-0.24

Name:           rust-vhost-user-backend-0.24
Version:        0.24.1
Release:        %autorelease
Summary:        Rust crate "vhost-user-backend"
License:        Apache-2.0
URL:            https://github.com/rust-vmm/vhost
#!RemoteAsset:  sha256:f990acd1cc109fe2d1b7fdb14e85a0015da07a27fa7b3832241382acfb3e1633
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(libc-0.2/default) >= 0.2.173
Requires:       crate(log-0.4/default) >= 0.4.17
Requires:       crate(vhost-0.18/default) >= 0.18.1
Requires:       crate(vhost-0.18/vhost-user-backend) >= 0.18.1
Requires:       crate(virtio-bindings-0.2/default) >= 0.2.7
Requires:       crate(virtio-queue-0.18/default) >= 0.18.0
Requires:       crate(vm-memory-0.18/backend-atomic) >= 0.18.0
Requires:       crate(vm-memory-0.18/backend-bitmap) >= 0.18.0
Requires:       crate(vm-memory-0.18/backend-mmap) >= 0.18.0
Requires:       crate(vm-memory-0.18/default) >= 0.18.0
Requires:       crate(vmm-sys-util-0.15/default) >= 0.15.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "vhost-user-backend"

%package     -n %{name}+postcopy
Summary:        Framework to build vhost-user backend service daemon - feature "postcopy"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(vhost-0.18/postcopy) >= 0.18.1
Requires:       crate(vhost-0.18/vhost-user-backend) >= 0.18.1
Provides:       crate(%{pkgname}/postcopy) = %{version}

%description -n %{name}+postcopy
This metapackage enables feature "postcopy" for the Rust vhost-user-backend crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+xen
Summary:        Framework to build vhost-user backend service daemon - feature "xen"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(vhost-0.18/vhost-user-backend) >= 0.18.1
Requires:       crate(vhost-0.18/xen) >= 0.18.1
Requires:       crate(vm-memory-0.18/backend-atomic) >= 0.18.0
Requires:       crate(vm-memory-0.18/backend-bitmap) >= 0.18.0
Requires:       crate(vm-memory-0.18/backend-mmap) >= 0.18.0
Requires:       crate(vm-memory-0.18/xen) >= 0.18.0
Provides:       crate(%{pkgname}/xen) = %{version}

%description -n %{name}+xen
This metapackage enables feature "xen" for the Rust vhost-user-backend crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
