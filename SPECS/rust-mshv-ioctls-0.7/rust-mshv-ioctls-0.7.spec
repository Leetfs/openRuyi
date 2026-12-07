# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name mshv-ioctls
%global full_version 0.7.1
%global pkgname mshv-ioctls-0.7

Name:           rust-mshv-ioctls-0.7
Version:        0.7.1
Release:        %autorelease
Summary:        Rust crate "mshv-ioctls"
License:        Apache-2.0 OR BSD-3-Clause
URL:            https://github.com/rust-vmm/mshv
#!RemoteAsset:  sha256:c30d1b5b76a709e30b46248f52bbb44dde04a659d6d58255c7f06c88d528d210
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(libc-0.2/default) >= 0.2.39
Requires:       crate(mshv-bindings-0.7/default) >= 0.7.1
Requires:       crate(mshv-bindings-0.7/fam-wrappers) >= 0.7.1
Requires:       crate(thiserror-2/default) >= 2.0.0
Requires:       crate(vmm-sys-util-0.12/default) >= 0.12.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "mshv-ioctls"

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
