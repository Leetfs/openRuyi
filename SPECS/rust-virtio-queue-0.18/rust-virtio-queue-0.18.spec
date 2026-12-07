# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name virtio-queue
%global full_version 0.18.0
%global pkgname virtio-queue-0.18

Name:           rust-virtio-queue-0.18
Version:        0.18.0
Release:        %autorelease
Summary:        Rust crate "virtio-queue"
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/rust-vmm/vm-virtio
#!RemoteAsset:  sha256:f631bfd09362a9b17f0cfd5ca3b0a1b179d153fa276f9ce86919d560891e61d6
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(libc-0.2/default) >= 0.2.161
Requires:       crate(log-0.4/default) >= 0.4.17
Requires:       crate(virtio-bindings-0.2/default) >= 0.2.6
Requires:       crate(vm-memory-0.18/backend-mmap) >= 0.18.0
Requires:       crate(vm-memory-0.18/default) >= 0.18.0
Requires:       crate(vmm-sys-util-0.15/default) >= 0.15.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/test-utils) = %{version}

%description
Source code for takopackized Rust crate "virtio-queue"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
